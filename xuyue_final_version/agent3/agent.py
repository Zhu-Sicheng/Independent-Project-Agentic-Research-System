"""Expression specialist. Implements ideas without inventing data or backtest results."""

from __future__ import annotations

import collections
import difflib
import json
from pathlib import Path

import numpy as np
import pandas as pd

from agent1.core import dump_json, read_json, sha256_file
from agent1.llm import ChatClient
from research.common import Artifacts, EDABundle, ExpressionConfig, PROJECT_ROOT, digest, latest_run, string_list, text
from research.expressions import ExpressionCompiler
from research.loop import EXHAUSTED_BUDGETS, run_loop, tool
from research.library import FactorLibrary, normalized
from research.memory import ResearchMemory
from research.operators import OperatorRegistry
from research.priors import expression_templates
from research.validation import FactorValidator, export_preview, write_expression_job

MODEL_IDEA_FIELDS = ("idea_id", "title", "dataset_id", "family", "mechanism", "signal_concept",
                     "required_fields", "expected_return_direction", "forecast_horizon_days", "lookback_hint_days",
                     "evidence_ids", "required_operators", "missing_operators", "parent")
MODEL_FIELD_DETAILS = ("semantic_role", "unit", "factor_usage", "blocking_reasons",
                       "point_in_time_verified", "earliest_availability", "adjustment")
IDEAS_PER_BATCH = 6


class ExpressionAgent:
    def __init__(self, config: ExpressionConfig, client=None, *, emit=None, brief=None):
        self.config = config
        config.validate()
        self.client = client or (ChatClient(config.llm) if config.mode == "llm" else None)
        self.bundle = EDABundle(config.agent1_run)
        self.idea_root = latest_run("agent2") if config.agent2_run == "latest" else Path(config.agent2_run).resolve()
        self.upstream = read_json(self.idea_root / "ideas.json")
        if self.upstream.get("status") != "completed" or self.upstream.get("source_agent1_run_id") != self.bundle.run_id or self.upstream.get("research_end") != self.bundle.research_end:
            raise ValueError("Agent 2 must be completed and reference this exact Agent 1 run/cutoff")
        if read_json(self.idea_root / "input_snapshot.json")["sha256"] != self.bundle.fingerprints:
            raise ValueError("Agent 1 artifacts changed after hypothesis generation")
        self.ideas = {idea["idea_id"]: idea for idea in self.upstream["ideas"]}
        if len(self.ideas) != len(self.upstream["ideas"]) or not self.ideas:
            raise ValueError("Agent 2 ideas must be nonempty and uniquely identified")
        self.batch_idea_ids = tuple(self.ideas)
        self.registry = OperatorRegistry(config.operator_file)
        if self.upstream.get("operator_fingerprint") != self.registry.fingerprint:
            raise ValueError("Operator capabilities changed after Agent 2; regenerate hypotheses with current capabilities")
        self.compiler = ExpressionCompiler(self.registry, config)
        self.validator = FactorValidator(self.bundle, self.registry, config)
        self.artifacts = Artifacts("agent3", config, self.bundle, emit=emit)
        dump_json(self.artifacts.root / "ideas_input.json", self.upstream)
        dump_json(self.artifacts.root / "agent2_snapshot.json", {"agent2_run": str(self.idea_root), "ideas_sha256": sha256_file(self.idea_root / "ideas.json")})
        self.brief = brief or {}
        cutoff = config.knowledge_cutoff or self.artifacts.started_at
        self.memory = None if config.curated_memory else ResearchMemory(config.memory_db)
        if self.memory is None:
            with FactorLibrary(config.memory_db) as library:
                self.snapshot = library.snapshot(self.bundle.research_end, cutoff, config.memory_limit)
        else:
            self.snapshot = self.memory.snapshot(self.bundle.research_end, cutoff, config.memory_limit,
                                                 development_only=config.development_memory_only)
        self.previous = {}
        known = self.brief.get("previous_expressions", [])
        if config.curated_memory:
            known = [*known, *(item["payload"] for item in self.snapshot.records)]
        for item in known:
            self.previous.setdefault(item.get("dataset_id") or "", set()).update(
                normalized(expression) for expression in (item.get("expression"), item.get("canonical"),
                                                         item.get("source", {}).get("raw_expression")) if expression)
        dump_json(self.artifacts.root / "memory_snapshot.json", self.snapshot.as_dict())
        dump_json(self.artifacts.root / "operator_registry.json", self.registry.describe())
        self.candidates, self.attempts, self.dispositions, self.followups = [], [], {}, []
        self.accepted_panels = {}
        self.finished = False
        self.llm_status = "not_requested" if config.mode == "offline" else "pending"
        self.prompt = (PROJECT_ROOT / "prompts" / "agent3_system.md").read_text(encoding="utf-8")
        (self.artifacts.root / "agent_system_prompt.md").write_text(self.prompt, encoding="utf-8")
        self.artifacts.state("running")

    def idea(self, identity):
        if identity not in self.batch_idea_ids:
            raise ValueError("idea_id must belong to the active expression batch")
        return self.ideas[identity]

    def remember_failed_attempt(self, idea, attempt, outcome="implementation_error"):
        if self.memory is None:
            return
        self.memory.append(kind="attempt", run_id=self.artifacts.run_id, logical_id=attempt["attempt_id"],
            dataset_id=idea["dataset_id"], family=idea["family"], data_end=self.bundle.research_end, outcome=outcome,
            payload={**attempt, "interpretation": "Implementation/numerical evidence only; this does not refute the economic hypothesis."})

    def construct(self, arguments):
        required = {"idea_id", "expression", "construction_rationale", "alignment_explanation"}
        if set(arguments) != required:
            raise ValueError(f"Expression proposal requires exactly {sorted(required)}")
        idea = self.idea(arguments["idea_id"])
        if idea["idea_id"] in self.dispositions:
            raise ValueError("This idea was already explicitly deferred")
        used = sum(attempt["idea_id"] == idea["idea_id"] for attempt in self.attempts)
        accepted = [candidate for candidate in self.candidates if candidate["idea_id"] == idea["idea_id"]]
        if used >= self.config.max_attempts_per_idea or len(accepted) >= self.config.max_expressions_per_idea:
            raise ValueError("Per-idea attempt/expression budget exhausted")
        attempt = {"attempt_id": f"attempt_{len(self.attempts) + 1:03d}", "idea_id": idea["idea_id"],
                   "expression": str(arguments.get("expression", ""))[:1200]}
        self.attempts.append(attempt)
        try:
            rationale = text(arguments["construction_rationale"], "construction_rationale")
            alignment = text(arguments["alignment_explanation"], "alignment_explanation")
            compiled = self.compiler.compile(arguments["expression"], self.bundle.fields[idea["dataset_id"]], idea["required_fields"])
            if compiled.info.fields != set(idea["required_fields"]):
                raise ValueError("Every required hypothesis field must be used; do not silently simplify the mechanism")
            previous = self.previous.get(idea["dataset_id"], set()) | self.previous.get("", set())
            parent = idea.get("parent")
            if parent:
                previous.add(normalized(parent["expression"]))
            if previous & {normalized(arguments["expression"]), normalized(compiled.metadata["canonical"])}:
                raise ValueError("表达式与知识库或先前轮次完全相同，请提交有明确改动的公式。")
            identity = "expr_" + digest([idea["dataset_id"], compiled.metadata["structural_hash"]])[:20]
            if any(candidate["expression_id"] == identity for candidate in self.candidates):
                raise ValueError("An identical normalized expression already exists in this batch")
            blocked = {name: self.bundle.fields[idea["dataset_id"]][name]["blocking_reasons"] for name in compiled.info.fields
                       if self.bundle.fields[idea["dataset_id"]][name]["factor_usage"] != "eligible"}
            if blocked and not self.config.allow_unapproved_dry_run:
                raise ValueError("Field approvals block numerical computation under this configuration")
            validation, panel = self.validator.evaluate(compiled, idea["dataset_id"])
            history_matches = []
            for record in self.snapshot.records:
                payload = record["payload"]
                if record["kind"] == "expression" and record["dataset_id"] == idea["dataset_id"]:
                    canonical = payload.get("canonical", "")
                    similarity = difflib.SequenceMatcher(None, compiled.metadata["canonical"], canonical).ratio()
                    if similarity >= 0.8:
                        history_matches.append({"record_id": record["record_id"], "canonical": canonical, "textual_ast_similarity": similarity,
                            "same_registry": payload.get("registry_fingerprint") == self.registry.fingerprint,
                            "outcome": record["outcome"]})
            correlations = []
            duplicate_threshold = 1 - 1e-9 if parent else self.config.duplicate_correlation
            for previous_id, (previous_dataset, previous_idea, previous) in self.accepted_panels.items():
                if previous_dataset != idea["dataset_id"]:
                    continue
                common_dates = panel.index.intersection(previous.index)
                common_entities = panel.columns.intersection(previous.columns)
                left = panel.loc[common_dates, common_entities].to_numpy().ravel()
                right = previous.loc[common_dates, common_entities].to_numpy().ravel()
                mask = np.isfinite(left) & np.isfinite(right)
                if mask.sum() < self.config.min_validation_points or np.std(left[mask]) == 0 or np.std(right[mask]) == 0:
                    continue
                correlation = float(np.corrcoef(left[mask], right[mask])[0, 1])
                if abs(correlation) >= duplicate_threshold:
                    correlations.append({"expression_id": previous_id, "correlation": correlation, "paired_points": int(mask.sum()),
                                         "same_idea": previous_idea == idea["idea_id"]})
            if any(item["same_idea"] for item in correlations):
                validation["passed"] = False
                validation["failure_reasons"].append("near_duplicate_variant_within_idea")
            if not validation["passed"]:
                attempt.update(status="rejected_numerical", validation=validation, behavioral_duplicates=correlations)
                self.remember_failed_attempt(idea, attempt, "redundant" if correlations else "data_error")
                self.artifacts.log("expression_rejected", attempt=attempt)
                dump_json(self.artifacts.root / "attempts.in_progress.json", self.attempts)
                return {"accepted": False, **attempt}
            candidate = {"expression_id": identity, "idea_id": idea["idea_id"], "dataset_id": idea["dataset_id"], "family": idea["family"],
                "expression": arguments["expression"], **compiled.metadata, "construction_rationale": rationale, "alignment_explanation": alignment,
                "alignment_status": "offline_template_rule_matched" if self.config.mode == "offline" else "llm_explained_not_independently_proven",
                "orientation": "higher_factor_higher_hypothesized_future_return", "forecast_horizon_days": idea["forecast_horizon_days"],
                "research_end": self.bundle.research_end, "source_agent1_run_id": self.bundle.run_id,
                "numerical_validation": validation, "field_blockers": blocked,
                "status": "research_validated_requires_metadata" if blocked else "numerically_validated",
                "ready_for_agent4_factor_evaluation": not blocked, "portfolio_backtest_ready": False,
                "remaining_execution_requirements": ["Agent 4 must apply historical universe, actual trade timing, costs and evaluation split controls.",
                    "Numerical preview covers selected files/entities only; full-universe validation remains required."],
                "historical_matches": history_matches[:8], "behavioral_similarity_flags": correlations,
                "novelty_status": "historical_design_reused" if any(m["same_registry"] and m["canonical"] == compiled.metadata["canonical"] for m in history_matches) else "no_exact_match_in_bounded_memory",
                "prediction_status": "unmeasured_not_backtested"}
            if parent:
                candidate["parent_expression_id"] = parent["expression_id"]
            candidate["replay_script"] = write_expression_job(self.artifacts.root, self.bundle, self.registry, self.config, idea, candidate)
            preview_path = self.artifacts.root / "previews" / f"{identity}.csv"
            candidate["preview_rows_written"] = export_preview(panel, preview_path, self.config.preview_rows)
            candidate["preview_artifact"] = f"previews/{identity}.csv" if self.config.preview_rows else None
            dump_json(self.artifacts.root / "validation" / f"{identity}.json", validation)
            memory_id = None
            if self.memory is not None:
                memory_id = self.memory.append(kind="expression", run_id=self.artifacts.run_id, logical_id=identity,
                    dataset_id=idea["dataset_id"], family=idea["family"], data_end=self.bundle.research_end, payload=candidate)
            self.candidates.append(candidate)
            self.accepted_panels[identity] = (idea["dataset_id"], idea["idea_id"], panel)
            attempt.update(status="accepted", expression_id=identity)
            self.artifacts.log("expression_accepted", candidate=candidate, memory_record_id=memory_id)
            dump_json(self.artifacts.root / "expressions.in_progress.json", self.candidates)
            return {"accepted": True, "candidate": candidate}
        except Exception as error:
            attempt.update(status="rejected_static_or_execution", reason=f"{type(error).__name__}: {error}")
            self.remember_failed_attempt(idea, attempt)
            self.artifacts.log("expression_rejected", attempt=attempt)
            dump_json(self.artifacts.root / "attempts.in_progress.json", self.attempts)
            return {"accepted": False, **attempt}

    def defer(self, arguments):
        if set(arguments) != {"idea_id", "reason", "missing_requirements"}:
            raise ValueError("Defer requires idea_id, reason, missing_requirements")
        idea = self.idea(arguments["idea_id"])
        if any(candidate["idea_id"] == idea["idea_id"] for candidate in self.candidates):
            raise ValueError("An already constructed idea cannot be silently replaced by a defer record")
        disposition = {"idea_id": idea["idea_id"], "status": "deferred", "reason": text(arguments["reason"], "defer reason"),
                       "missing_requirements": string_list(arguments["missing_requirements"], "missing_requirements", 1, 12)}
        self.dispositions[idea["idea_id"]] = disposition
        self.artifacts.log("idea_deferred", **disposition)
        return disposition

    def dispatch(self, name, arguments):
        if name == "construct_expression":
            result = self.construct(arguments)
            if result["accepted"]:
                candidate = result["candidate"]
                return {"accepted": True, "candidate": {key: candidate[key] for key in ("expression_id", "idea_id", "expression", "status", "field_blockers", "novelty_status", "behavioral_similarity_flags")},
                    "validation": {key: candidate["numerical_validation"][key] for key in ("passed", "finite_count", "coverage", "first_finite_signal_date", "execution_lag")}}
            return {key: value for key, value in result.items() if key != "validation"} | ({"validation": {
                key: result["validation"][key] for key in ("passed", "failure_reasons", "finite_count", "coverage")}} if "validation" in result else {})
        if name == "defer_idea":
            return self.defer(arguments)
        if name == "finish_expressions":
            if set(arguments) != {"recommended_followups"}:
                raise ValueError("Expected recommended_followups")
            if self.unhandled_ideas():
                raise ValueError("Every idea needs >=1 accepted expression or an explicit defer reason")
            followups = string_list(arguments["recommended_followups"], "recommended_followups", 0, 20)
            self.followups = list(dict.fromkeys([*self.followups, *followups]))
            self.finished = True
            return {"accepted_expressions": sum(item["idea_id"] in self.batch_idea_ids for item in self.candidates),
                    "deferred_ideas": sum(identity in self.dispositions for identity in self.batch_idea_ids)}
        raise ValueError(f"Unknown Agent 3 tool: {name}")

    def tools(self):
        strict = bool(self.config.llm.get("strict_tools", False))
        return [tool("construct_expression", "Compile and numerically check one expression. Use every required field. High output must correspond to higher hypothesized future returns. Error results allow bounded repairs.", {
                "idea_id": {"type": "string"}, "expression": {"type": "string"}, "construction_rationale": {"type": "string"}, "alignment_explanation": {"type": "string"}}, strict),
            tool("defer_idea", "Explicitly explain an idea that cannot be implemented with available data/operators; never invent a formula just to satisfy a count.", {
                "idea_id": {"type": "string"}, "reason": {"type": "string"}, "missing_requirements": {"type": "array", "items": {"type": "string"}}}, strict),
            tool("finish_expressions", "Finish once every idea in the active batch has accepted expressions or an explicit defer record.", {
                "recommended_followups": {"type": "array", "items": {"type": "string"}}}, strict)]

    def offline(self):
        for idea in self.ideas.values():
            if idea.get("missing_operators"):
                self.defer({"idea_id": idea["idea_id"], "reason": "所需算子尚未有经过批准的实现。", "missing_requirements": idea["missing_operators"]})
                continue
            template_error = None
            try:
                parent = idea.get("parent")
                if parent:
                    formula = parent["expression"]
                    window = idea["lookback_hint_days"][0]
                    templates = [(f"{op}({formula}, {days})", "对父代信号作短期平滑，保持方向和输入字段。")
                                 for op, days in (("ts_ema", window), ("ts_mean", window + 2), ("ts_ema", window + 4))]
                else:
                    templates = expression_templates(idea)
                    if templates and self.brief.get("phase") == "explore":
                        formula = templates[0][0]
                        templates.append((f"ts_ema({formula}, 3)", "平滑该机制对应的信号，降低单日噪声。"))
            except ValueError as error:
                template_error = str(error)
                templates = []
            for expression, explanation in templates:
                if sum(candidate["idea_id"] == idea["idea_id"] for candidate in self.candidates) >= self.config.max_expressions_per_idea:
                    break
                self.construct({"idea_id": idea["idea_id"], "expression": expression, "construction_rationale": "显式离线模板，用于验证实现链路；不代表模型发现或收益检验。", "alignment_explanation": explanation})
            if not any(candidate["idea_id"] == idea["idea_id"] for candidate in self.candidates):
                reason = template_error or ("当前机制族没有可用的离线模板；可使用 LLM 模式提出受约束实现。" if not templates else "没有通过静态与数值检查的离线实现；查看 attempts.json，或使用 LLM 模式提出其他实现。")
                self.defer({"idea_id": idea["idea_id"], "reason": reason, "missing_requirements": ["a_valid_distinct_implementation"]})
        self.followups = ["解决字段元数据限制，完整验证股票池和执行时点，再交给 Agent 4。", "预览通过不代表有效因子；需要成本、开发/验证划分和独立测试。"]
        self.finished = True

    def model_context(self, task):
        ideas, fields, evidence, history = [], {}, {}, {}
        for idea_id in self.batch_idea_ids:
            idea = self.ideas[idea_id]
            dataset = idea["dataset_id"]
            contract = fields.setdefault(dataset, {})
            for name in idea["required_fields"]:
                field = self.bundle.fields[dataset][name]
                contract[name] = {key: field[key] for key in MODEL_FIELD_DETAILS if key in field}
            for identity in idea["evidence_ids"]:
                item = self.bundle.evidence[identity]
                evidence[identity] = {"category": item["category"], "column": item["metrics"].get("column"),
                                      "scope_note": item.get("scope_note")}
            references = [self.snapshot.observation(self.snapshot.by_id[identity]) for identity in idea.get("history_record_ids", [])
                          if identity in self.snapshot.by_id][:2]
            references.extend(self.snapshot.search(f"{idea['family']} {idea['title']}", dataset_id=dataset, limit=2))
            ref_ids = []
            for reference in references:
                identity = reference["record_id"]
                payload = reference["payload"]
                history[identity] = {key: reference[key] for key in ("kind", "dataset_id", "family", "outcome")} | {
                    key: payload[key] for key in ("title", "origin", "expression", "canonical", "status", "metrics", "scope")
                    if key in payload}
                if identity not in ref_ids:
                    ref_ids.append(identity)
            ideas.append({key: idea[key] for key in MODEL_IDEA_FIELDS if key in idea} | {"reference_ids": ref_ids})
        return {"task": task, "research_end": self.bundle.research_end, "ideas": ideas, "field_contracts": fields,
                "evidence_index": evidence, "historical_references": history, "operator_registry": self.registry.describe(),
                "budgets": {key: getattr(self.config, key) for key in ("max_expressions_per_idea", "max_attempts_per_idea",
                            "max_window", "execution_lag", "max_turns", "max_tool_calls")}}

    def unhandled_ideas(self):
        handled = {item["idea_id"] for item in self.candidates} | self.dispositions.keys()
        return sorted(set(self.batch_idea_ids) - handled)

    def finish_at_budget(self, exhausted_batches):
        last_status = exhausted_batches[-1][0]
        budget, finish_status = EXHAUSTED_BUDGETS[last_status]
        if not self.candidates:
            self.finished = False
            self.llm_status = last_status
            self.artifacts.errors.append(f"已达到{budget}上限，尚无通过验证的公式（{last_status}）。")
            return
        deferred = 0
        for status, pending in exhausted_batches:
            limit, _ = EXHAUSTED_BUDGETS[status]
            for identity in pending:
                self.defer({"idea_id": identity, "reason": f"达到{limit}上限前尚未取得通过验证的实现。",
                            "missing_requirements": ["validated_expression"]})
            deferred += len(pending)
        self.followups.append("在调用预算处收尾，可用已验证的表达式继续回测。")
        if deferred:
            self.followups.append("延后的假设可依据实现记录继续验证。")
        self.finished = True
        self.llm_status = finish_status
        self.artifacts.log("expression_budget_finalized", budget=budget, accepted=len(self.candidates), deferred=deferred)

    def run_model_batches(self, task):
        idea_ids = tuple(self.ideas)
        batches = [idea_ids[start:start + IDEAS_PER_BATCH] for start in range(0, len(idea_ids), IDEAS_PER_BATCH)]
        exhausted = []
        try:
            for number, batch in enumerate(batches, 1):
                self.batch_idea_ids = batch
                self.finished = False
                if len(batches) > 1:
                    self.artifacts.log("expression_batch_started", batch=number, total=len(batches), ideas=len(batch))
                self.llm_status = run_loop(self, self.client, self.prompt, self.model_context(task), self.tools(),
                                           context_target_bytes=64_000, progress=self.model_progress)
                if self.llm_status in EXHAUSTED_BUDGETS:
                    exhausted.append((self.llm_status, self.unhandled_ideas()))
        finally:
            self.batch_idea_ids = idea_ids
        if exhausted:
            self.finish_at_budget(exhausted)

    def run(self):
        try:
            if self.config.mode == "offline":
                self.offline()
            else:
                task = "为每个可实现假设构造一至多个不同的因子表达式，并根据工具错误修复。"
                if self.brief.get("phase") == "explore":
                    task = "首轮为各假设尽量提出不同的可行表达式，优先尝试不同构造，再考虑窗口变化。不要复用知识库中的原式。"
                elif self.brief.get("phase") == "refine":
                    task = "围绕每个 idea 的 parent.expression 试验有针对性的结构变化，保留父代机制并说明改动。"
                self.run_model_batches(task)
        except Exception as error:
            self.llm_status = "error" if self.config.mode == "llm" else self.llm_status
            self.artifacts.errors.append(f"{type(error).__name__}: {error}")
        try:
            return self.publish()
        finally:
            if self.memory is not None:
                self.memory.close()

    def model_progress(self):
        pending = self.unhandled_ideas()
        attempts = collections.Counter(item["idea_id"] for item in self.attempts if item["idea_id"] in self.batch_idea_ids)
        failures = {}
        for item in self.attempts:
            if item["idea_id"] in pending:
                failures[item["idea_id"]] = item.get("reason") or (item.get("validation") or {}).get("failure_reasons")
        return {"accepted": [{"idea_id": item["idea_id"], "expression": item["expression"]} for item in self.candidates
                             if item["idea_id"] in self.batch_idea_ids],
                "deferred_idea_ids": [identity for identity in self.batch_idea_ids if identity in self.dispositions],
                "unhandled_idea_ids": pending,
                "attempts_by_idea": dict(attempts), "latest_rejections": failures}

    def publish(self):
        status = "completed" if self.finished and not self.artifacts.errors else "partial" if self.candidates or self.dispositions else "failed"
        result = {"schema_version": "1.0", "agent": "agent3", "run_id": self.artifacts.run_id, "mode": self.config.mode,
            "status": status, "llm_status": self.llm_status, "research_end": self.bundle.research_end,
            "source_agent1_run_id": self.bundle.run_id, "source_agent2_run_id": self.upstream["run_id"],
            "registry_fingerprint": self.registry.fingerprint, "expressions": self.candidates, "idea_dispositions": list(self.dispositions.values()),
            "unhandled_idea_ids": self.unhandled_ideas(), "followups": self.followups, "errors": self.artifacts.errors}
        dump_json(self.artifacts.root / "expressions.json", result)
        dump_json(self.artifacts.root / "attempts.json", self.attempts)
        dump_json(self.artifacts.root / "next_agent_payload.json", {**result, "producer": "agent3", "consumer": "agent4",
            "ready_expressions": [candidate for candidate in self.candidates if candidate["ready_for_agent4_factor_evaluation"]],
            "research_only_previews": True, "constraints": self.bundle.contract["global_constraints"]})
        lines = [f"模式：{self.config.mode}；状态：{status}；观察截止日：{self.bundle.research_end}。", "",
            "角色：把假设实现为受约束的数学表达式，并检查时间、形状和数值可用性。数值试算不是回测；字段限制不会被自动解除。", "",
            f"接受表达式：{len(self.candidates)}；明确延后假设：{len(self.dispositions)}；正式因子评估就绪：{sum(candidate['ready_for_agent4_factor_evaluation'] for candidate in self.candidates)}。", ""]
        for candidate in self.candidates:
            validation = candidate["numerical_validation"]
            lines += [f"## {candidate['expression_id']} / {candidate['idea_id']}", "", f"`{candidate['expression']}`", "",
                f"- 对齐说明：{candidate['alignment_explanation']}", f"- 输入：{', '.join(candidate['fields'])}；预热：{candidate['warmup_rows_before_execution_lag']} 行；执行滞后：{candidate['execution_lag']} 行。",
                f"- 有效值：{validation['finite_count']}；覆盖率：{validation['coverage']:.2%}；状态：{candidate['status']}。",
                f"- 字段阻塞：{json.dumps(candidate['field_blockers'], ensure_ascii=False)}",
                f"- 历史/行为相似：{candidate['novelty_status']}；{json.dumps(candidate['behavioral_similarity_flags'], ensure_ascii=False)}",
                f"- 重跑脚本：{candidate['replay_script']}；预览：{candidate['preview_artifact']}。", ""]
        lines += ["## 延后与未完成", ""] + ["- " + json.dumps(item, ensure_ascii=False) for item in self.dispositions.values()]
        lines += ["- " + item for item in self.artifacts.errors] + ["", "## 下一步", ""] + ["- " + item for item in self.followups]
        self.artifacts.report("Agent 3 因子表达式与验证", lines)
        self.artifacts.state(status, accepted_expressions=len(self.candidates), deferred_ideas=len(self.dispositions), llm_status=self.llm_status)
        return result
