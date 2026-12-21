"""Turn task objectives, agent outputs and research memory into the next brief."""

import json
import math
from collections import Counter

from agent1.core import clean_json
from agent5 import round_improved
from research.common import MAX_IDEAS, string_list, text
from research.loop import tool

MANAGER_PROMPT = """你是量价因子研究的管理者。根据研究目的、数据契约、当前批次与历史记录，判断是否还有可证伪、可实现的改进。只使用给定的样本内开发期证据，尊重数据集、字段可得性、成本及稳定性。不请求、推断或引用 OOS 或 Holdout，不把样本内 Sharpe 当作发现 alpha。区分实现失败、缺数据和经济机制证据不足。收到 refinement_targets 时，仅考虑其中的父因子，给出针对覆盖、稳定性或成本的可检验改动。缺少可执行改进或轮次耗尽时停止。使用 decide_next_round 工具提交中文结论。"""

DECISION_TOOL = tool("decide_next_round", "Record the decision, evidence and instructions for Agent 2.", {
    "action": {"type": "string", "enum": ["continue", "stop"]},
    "reason": {"type": "string"},
    "batch_summary": {"type": "string"},
    "next_objectives": {"type": "array", "items": {"type": "string"}},
    "target_families": {"type": "array", "items": {"type": "string"}},
})
DECISION_ATTEMPTS = 8


def round_evidence(ideas, expressions, records, written):
    outcomes = []
    best = {}
    for record in records:
        metrics = (record.get("is") or {}).get("metrics") or {}
        score = metrics.get("sharpe")
        dataset = record["dataset_id"]
        if (record.get("decision") != "invalid_backtest" and isinstance(score, (int, float))
                and math.isfinite(score) and metrics.get("active_days", 0) >= 60):
            best[dataset] = max(score, best.get(dataset, -math.inf))
        outcomes.append({
            "dataset_id": dataset, "family": record["family"], "portfolio": record.get("portfolio"),
            "expression": record.get("expression"), "status": record["status"], "decision": record.get("decision"),
            "error": record.get("error"), "reason": record.get("reasoning"), "flags": (record.get("stability_is") or {}).get("flags", []),
            "metrics": {key: metrics.get(key) for key in ("sharpe", "ann_return", "max_drawdown", "turnover",
                                                        "rank_ic", "active_days", "held_return_coverage")},
            "field_blockers": record.get("field_blockers"),
            "suggested_changes": record.get("suggested_changes"), "revised_expression": record.get("revised_expression"),
        })
    return clean_json({
        "ideas": [{key: idea[key] for key in ("idea_id", "dataset_id", "family", "title", "mechanism", "forecast_horizon_days",
                                            "required_fields", "field_blockers", "failure_modes")} for idea in ideas["ideas"]],
        "idea_status": ideas["status"], "idea_rejections": len(ideas.get("rejections", [])),
        "expressions": len(expressions["expressions"]), "expression_status": expressions["status"],
        "validated_candidates": [{key: item.get(key) for key in ("expression", "family", "dataset_id", "status",
                                                                 "execution_lag", "field_blockers")}
                                 | {"coverage": item["numerical_validation"].get("coverage")}
                                 for item in expressions["expressions"]],
        "deferred": expressions.get("idea_dispositions", []), "outcomes": outcomes,
        "best_sharpe_by_dataset": best, "feedback_written": written,
    })


class ResearchManager:
    def __init__(self, objective, max_rounds, *, client=None):
        self.objective, self.max_rounds, self.client = objective, max_rounds, client
        self.explored = set()
        self.best = {}
        self.stale_rounds = 0

    def decide(self, round_index, evidence, eda, available, memory, *, emit=None, refinement_targets=None,
               budget_stop=None):
        explored_now = {(idea["dataset_id"], idea["family"]) for idea in evidence["ideas"]}
        new_pairs = explored_now - self.explored
        self.explored.update(explored_now)
        scores = evidence["best_sharpe_by_dataset"]
        improved = any(round_improved(score, self.best.get(key, -math.inf), tolerance=0.025)
                       for key, score in scores.items())
        for key, score in scores.items():
            self.best[key] = max(self.best.get(key, -math.inf), score)
        self.stale_rounds = 0 if new_pairs or improved else self.stale_rounds + 1
        gaps = sorted(set(available) - self.explored)
        explored = [{"dataset_id": dataset, "family": family} for dataset, family in sorted(self.explored)]
        outcomes = evidence["outcomes"]
        decisions = Counter(item["decision"] or item["status"] for item in outcomes)
        evaluated = sum(item["status"] == "evaluated" for item in outcomes)
        summary = (
            f"本轮提出 {len(evidence['ideas'])} 个假设和 {evidence['expressions']} 条表达式，"
            f"完成 {evaluated} 次样本内评估并写入 {evidence['feedback_written']} 条反馈。"
            f"累计覆盖 {len(explored)} 个数据集与机制组合。"
        )
        if decisions:
            summary += (f"接受 {decisions['accept']} 条，待优化 {decisions['optimize']} 条，"
                        f"放弃 {decisions['abandon']} 条，回测无效 {decisions['invalid_backtest']} 条。")
        targets = list(dict.fromkeys(family for _, family in gaps))[:8]
        objectives = ["优先验证尚未覆盖的数据集与机制组合。", "引用样本内反馈，把覆盖、稳定性或字段限制写成可检验的失效条件。"]
        refining = refinement_targets is not None
        if refining:
            targets = list(dict.fromkeys(item["family"] for item in refinement_targets))
            objectives = ["打回 Agent 2/3，逐项回应评审意见，说明改动并与父因子比较样本内净 Sharpe 和换手率。"]
        stop = None
        if budget_stop:
            stop = budget_stop
        elif round_index >= self.max_rounds:
            stop = "达到本次允许的轮次上限。"
        elif self.stale_rounds >= 2:
            stop = "连续两轮没有增加已探索机制，也没有改善同数据集的样本内结果。"
        elif refining and not refinement_targets:
            stop = "当前样本内结果没有达到继续改进的门槛。"
        elif not refining and not self.client and not gaps:
            stop = "当前数据和离线模板可支持的机制组合已覆盖。"
        if stop:
            decision = {"action": "stop", "reason": stop, "batch_summary": summary,
                        "next_objectives": [], "target_families": [], "source": "policy"}
        else:
            reason = f"将 {len(refinement_targets)} 个待优化因子打回 Agent 2/3 重研。" if refining else f"还有 {len(gaps)} 个有数据支持的机制组合待检验。"
            decision = {"action": "continue", "reason": reason,
                        "batch_summary": summary, "next_objectives": objectives, "target_families": targets, "source": "local_rules"}
            if self.client:
                batch = evidence
                if len(outcomes) > 20 or len(evidence["ideas"]) > 6:
                    batch = {**evidence, "ideas": [{key: item[key] for key in ("dataset_id", "family", "title")}
                                                   for item in evidence["ideas"]],
                             "validated_candidates": evidence["validated_candidates"][:8],
                             "outcomes": outcomes[:12], "deferred": evidence["deferred"][:8],
                             "summary": summary}
                context = {"objective": self.objective, "round": round_index, "remaining_rounds": self.max_rounds - round_index,
                           "agent1": eda, "batch": batch, "explored": explored, "known_open_pairs": [
                               {"dataset_id": dataset, "family": family} for dataset, family in gaps],
                           "best_is_sharpe_by_dataset": self.best, "knowledge_snapshot": memory}
                if refining:
                    keys = ("dataset_id", "family", "title", "expression", "required_fields", "metrics", "flags", "suggested_changes")
                    context["refinement_targets"] = [{key: item[key] for key in keys if key in item} for item in refinement_targets]
                model_decision = self._model_decision(context, emit)
                if model_decision is not None:
                    decision = model_decision
                else:
                    decision.update(reason="模型的轮次决定未通过校验。依据样本内证据继续。" + reason,
                                    source="local_rules_after_invalid_model")
        if refining:
            selected = set(decision["target_families"]) & set(targets)
            parents = [item for item in refinement_targets if not selected or item["family"] in selected]
            decision["refinement_targets"] = parents if decision["action"] == "continue" else []
            decision["target_families"] = list(dict.fromkeys(item["family"] for item in decision["refinement_targets"]))
        return {**decision, "round": round_index, "explored": explored, "best_is_sharpe_by_dataset": dict(self.best),
                "round_best_is_sharpe": scores, "evaluated": evaluated, "improved": improved, "new_pairs": len(new_pairs)}

    def _model_decision(self, context, emit):
        messages = [{"role": "system", "content": MANAGER_PROMPT},
                    {"role": "user", "content": json.dumps(clean_json(context), ensure_ascii=False, separators=(",", ":"))}]
        for turn in range(1, DECISION_ATTEMPTS + 1):
            raw = self.client.complete(messages, [DECISION_TOOL])["message"]
            message = {"role": "assistant", "content": raw.get("content"), "tool_calls": raw.get("tool_calls") or []}
            if emit:
                emit("model_response", turn=turn, message=message)
            try:
                call, = message["tool_calls"]
                function = call["function"]
                if function["name"] != "decide_next_round" or len(function["arguments"]) > 16000:
                    raise ValueError("Provide one bounded decide_next_round call")
                decision = json.loads(function["arguments"])
                if decision["action"] not in {"continue", "stop"}:
                    raise ValueError("Invalid action")
                continuing = decision["action"] == "continue"
                return {"action": decision["action"], "reason": text(decision["reason"], "reason", 1500),
                        "batch_summary": text(decision["batch_summary"], "batch_summary", 2000),
                        "next_objectives": string_list(decision["next_objectives"], "next_objectives", int(continuing), 8) if continuing else [],
                        "target_families": string_list(decision["target_families"], "target_families", 0, MAX_IDEAS) if continuing else [],
                        "source": "llm"}
            except (AttributeError, KeyError, TypeError, ValueError):
                messages[2:] = [{"role": "user", "content": "请用一次 decide_next_round 提交合法参数。继续时至少给出一条具体研究指令。"}]
        return None
