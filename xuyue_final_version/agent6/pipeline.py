"""Run the six research roles with an isolated IS feedback loop."""

import math
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from agent1.agent import EDAAgent
from agent1.core import Config, discover, dump_json, read_json
from agent1.llm import ModelConnectionError
from agent1.reporting import publish
from agent1.runtime import RunContext, create_run_dir
from agent2.agent import IDEA_PROPERTIES, IdeaAgent
from agent3.agent import ExpressionAgent
from agent4 import display_evaluation, display_labels, evaluate_is_candidates
from agent4.debate import challenge
from agent4.reviewer import ResearchReviewer
from agent5 import write_feedback
from agent5.experiments import field_evidence, index_round, publish_results
from backtests.config import BacktestSettings, GridConfig, SampleSplit
from backtests.grid import GridSearch
from backtests.processed import research_panel
from research.common import EDABundle, MAX_IDEAS, PROJECT_ROOT, ExpressionConfig, IdeaConfig, bounded_int, now_utc, text
from research.gateway import build_client, local_environment
from research.library import FactorLibrary, project_rank
from research.loop import EXHAUSTED_BUDGETS, ModelBudget
from research.priors import role_fields

from .manager import ResearchManager, round_evidence
from .run_state import LiveRun

OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "pipeline"
MEMORY_DB = PROJECT_ROOT / "research_database" / "research.sqlite3"
MEMBERSHIP = "MASTER_UNIVERSE_sp500_membership_extended_asOf20260930_v2.csv"


@dataclass(frozen=True)
class PipelineOptions:
    objective: str = "探索有经济解释、扣除交易成本后仍有样本内稳定性的量价因子，覆盖趋势、反转、波动和成交活跃度。"
    mode: str = "offline"
    max_rounds: int = 3
    max_symbols: int = 48
    ideas_per_round: int = MAX_IDEAS
    grid_evals: int = 16
    panel_mode: str = "full"
    min_names: int = 20
    max_flat_days: int = 60
    min_active_pct: int = 80
    delay: int = 1
    research_end: str = "2020-12-31"
    holdout_start: str | None = "2025-01-01"
    cost_bps: float = 0.0
    allow_research_candidates: bool = True
    api_max_attempts: int = 6
    api_retry_wait_seconds: float = 15.0

    @classmethod
    def from_dict(cls, values):
        if not isinstance(values, dict) or set(values) - cls.__dataclass_fields__.keys():
            raise ValueError("运行配置包含未知字段。")
        if values.get("panel_mode") == "selected":
            values = {**values, "panel_mode": "full"}
        options = cls(**values)
        text(options.objective, "objective", 4000)
        if options.mode not in ("offline", "llm"):
            raise ValueError("模式必须为 offline 或 llm。")
        for name, lo, hi in (("max_rounds", 1, 8), ("max_symbols", 0, 5000), ("ideas_per_round", 1, MAX_IDEAS),
                             ("grid_evals", 1, 96)):
            bounded_int(getattr(options, name), name, lo, hi)
        bounded_int(options.delay, "delay", 1, 2)
        bounded_int(options.min_names, "min_names", 2, 5000)
        bounded_int(options.max_flat_days, "max_flat_days", 0, 10000)
        bounded_int(options.min_active_pct, "min_active_pct", 0, 100)
        if options.panel_mode not in ("full", "csv"):
            raise ValueError("未知的行情面板模式。")

        if (isinstance(options.cost_bps, bool) or not isinstance(options.cost_bps, (int, float))
                or not math.isfinite(options.cost_bps) or not 0 <= options.cost_bps <= 100):
            raise ValueError("交易成本必须在 0 至 100 bps 之间。")
        if not isinstance(options.allow_research_candidates, bool):
            raise ValueError("待确认字段选项必须为布尔值。")
        attempts = options.api_max_attempts
        if isinstance(attempts, bool) or not isinstance(attempts, int) or attempts < 1:
            raise ValueError("API 最大尝试次数必须为大于或等于 1 的整数。")
        wait = options.api_retry_wait_seconds
        if isinstance(wait, bool) or not isinstance(wait, (int, float)) or not math.isfinite(wait) or wait < 0:
            raise ValueError("API 重试间隔必须为大于或等于 0 的有限秒数。")
        try:
            end = date.fromisoformat(options.research_end)
            holdout = date.fromisoformat(options.holdout_start) if options.holdout_start is not None else None
        except (TypeError, ValueError):
            raise ValueError("日期须采用 YYYY-MM-DD 格式。") from None
        if end.isoformat() != options.research_end or (holdout and holdout.isoformat() != options.holdout_start):
            raise ValueError("日期须采用 YYYY-MM-DD 格式。")
        if holdout is not None and holdout <= end:
            raise ValueError("保留集开始日必须晚于样本内截止日。")
        return options


def stage_settings(stage):
    return read_json(PROJECT_ROOT / "configs" / f"agent{stage}.example.json")


def run_eda(run, options, settings, client, data_root):
    run.start_stage(1, "发现行情与参考数据，执行基础 EDA")
    config = Config.from_dict({**settings, "data_root": str(data_root), "output_root": str(run.root / "agent1"),
                               "mode": options.mode, "research_end": options.research_end,
                               "max_files_per_dataset": options.max_symbols, "plots": False})
    manifest = discover(config)
    run.event(1, "data_discovered", datasets=[{"name": item["name"], "kind": item["kind"],
                                               "selected_files": len(item["selected_files"]),
                                               "total_files": item["discovered_file_count"]}
                                              for item in manifest["datasets"]])
    context = RunContext(config, manifest, create_run_dir(config), emit=run.emitter(1))
    try:
        EDAAgent(context, client).run()
    except ModelConnectionError as error:
        context.failures.append({"stage": "model", "error": run.redact(str(error))})
        context.llm_status = "connection_failed"
    except Exception as error:
        context.failures.append({"error": run.redact(str(error))})
        context.llm_status = "error"
    result = publish(context, allow_verified_data=True)
    run.save(agent1=context.run_dir.name)
    summary = {"run_id": context.run_dir.name, "status": result["status"],
               "llm_status": result["llm_status"], "verified_data_only": result["verified_data_only"],
               "findings": [finding for finding in result["computed_findings"] if finding["dataset_id"] in context.research_datasets][:24],
               "interpretations": result["model_interpretations"]}
    run.event(1, "stage_finished", **summary)
    if result["status"] != "completed":
        message = context.failures[-1].get("error") if context.failures else context.llm_status
        raise RuntimeError(f"Agent 1 未完成 EDA（{result['status']}）。{message or ''}")
    return EDABundle(context.run_dir), summary


def market_datasets(bundle):
    return [identity for identity, dataset in bundle.datasets.items()
            if dataset["kind"] == "market_ohlcv" and dataset["date_column"] and dataset["entity_column"]
            and role_fields(bundle.candidate_fields(identity))["close"]]


def grid_for(panel, options):
    single = panel.portfolio == "single_asset"
    settings = BacktestSettings(delay=options.delay, cost_bps=options.cost_bps, neutralize=not single,
                                min_names=1 if single else options.min_names,
                                max_flat_days=options.max_flat_days, min_active_pct=options.min_active_pct,
                                compute_subuniverse=not single and panel.has("cap"), compute_ic=not single)
    grid = GridConfig(transforms=("none",) if single else GridConfig.transforms,
                      cap_filters=GridConfig.cap_filters if not single and panel.has("cap") else (None,),
                      max_evals=options.grid_evals)
    return GridSearch(panel, config=grid, base=settings)


def evaluate_round(run, options, bundle, ideas, candidates, compiler, seen, panels, membership, client=None):
    results = []
    for candidate in candidates:
        dataset = candidate["dataset_id"]
        if not options.allow_research_candidates and not candidate.get("ready_for_agent4_factor_evaluation"):
            result = {key: candidate.get(key) for key in ("expression_id", "idea_id", "dataset_id", "expression", "family", "field_blockers")}
            result.update(status="blocked_metadata", round=run.state["round"], error="字段契约尚未批准正式评估。")
            run.event(4, "backtest_failed", record=result)
            results.append(result)
            continue
        if dataset not in panels:
            panel = research_panel(bundle, dataset, membership, options.panel_mode)
            panels[dataset] = panel, grid_for(panel, options)
            run.event(4, "panel_loaded", dataset_id=dataset, **panel.provenance,
                      securities=len(panel.tickers), days=len(panel.dates))
        panel, grid = panels[dataset]
        def debate(hypothesis, spec):
            cards = field_evidence(run, bundle, dataset, spec.allowed_fields)
            return challenge(client, hypothesis, spec, cards)

        records = evaluate_is_candidates(
            panel, [candidate], ideas, seen, run.id, run.state["round"], grid, ResearchReviewer(),
            max_rounds=options.max_rounds, verbose=False, compiler=compiler, debater=debate,
            allow_research_candidates=options.allow_research_candidates,
            emit=lambda event, **payload: run.event(4, event, **payload),
        )
        results.extend(records)
    return results


def render_results(run, options, bundle, records, ideas, compiler, membership):
    by_dataset = {}
    for record in records:
        if record["status"] == "evaluated":
            by_dataset.setdefault(record["dataset_id"], []).append(record)
    if not by_dataset:
        return []
    run.start_stage(4, "使用冻结配置生成样本外与保留集展示")
    labels = display_labels(ideas, records)
    split = SampleSplit(train_end=options.research_end, holdout_start=options.holdout_start)
    warnings = []
    for dataset, subset in by_dataset.items():
        try:
            panel = research_panel(bundle, dataset, membership, options.panel_mode, display=True)
            display_evaluation(panel, subset, run.id, run.root, split=split, verbose=False, labels=labels, compiler=compiler)
        except (ValueError, OSError, KeyError) as error:
            warnings.append(str(error))
            for record in subset:
                record["display_error"] = str(error)
        run.event(4, "display_ready", dataset_id=dataset, plots=sum("display" in item for item in subset),
                  warnings=list(dict.fromkeys(item["display_error"] for item in subset if "display_error" in item)))
    run.event(4, "stage_finished", displays=sum("display" in item for item in records), warnings=warnings)
    return warnings


def refinement_targets(records, ideas, limit, *, offline=False):
    parents = {}
    repairable = (row for row in records
                  if row.get("decision") == "optimize" and row["status"] == "evaluated"
                  and row["is"]["metrics"].get("held_return_coverage", 0) >= 0.8
                  and row["is"]["metrics"].get("active_days", 0) >= 60
                  and math.isfinite(row["is"]["metrics"]["sharpe"]))
    for record in sorted(repairable, key=project_rank, reverse=True):
        key = record["dataset_id"], record["family"]
        idea = ideas.get(record.get("idea_id"))
        if key in parents or not idea:
            continue
        metrics = record["is"]["metrics"]
        parent = {"dataset_id": key[0], "family": key[1], "expression_id": record["expression_id"],
                  "expression": record.get("selected_expression") or record["expression"],
                  "title": idea["title"][:240], "mechanism": idea["mechanism"][:600],
                  "signal_concept": idea["signal_concept"][:600], "required_fields": idea["required_fields"],
                  "forecast_horizon_days": idea["forecast_horizon_days"],
                  "settings": record["is"]["config"],
                  "metrics": {name: metrics.get(name) for name in ("sharpe", "rank_ic", "turnover", "max_drawdown")},
                  "flags": (record.get("stability_is") or {}).get("flags", []),
                  "review": record.get("reasoning"), "suggested_changes": record.get("suggested_changes", [])}
        if offline:
            parent["idea"] = {name: idea[name] for name in IDEA_PROPERTIES}
        parents[key] = parent
        if len(parents) >= limit:
            break
    return list(parents.values())


def run_pipeline(options: PipelineOptions, *, run=None, output_root=OUTPUT_ROOT, memory_db=MEMORY_DB,
                 data_root=PROJECT_ROOT / "data", membership=MEMBERSHIP, clients=None):
    """Run EDA once, run Agents 2–6 per round, then generate display-only results."""
    run = run or LiveRun(Path(output_root), options)
    try:
        _run_pipeline(run, options, Path(memory_db), Path(data_root), membership, clients)
    except Exception as error:
        message = run.redact(f"{type(error).__name__}: {error}")
        run.event(run.state["stage"], "run_error", error=message)
        run.save(error=message)
        run.finish("partial" if run.state["agent1"] or run.state["rounds"] else "failed", message)
    return run


def finish_specialist(run, stage, result, count, **details):
    status = result["llm_status"]
    if status in EXHAUSTED_BUDGETS:
        label, _ = EXHAUSTED_BUDGETS[status]
        reason = f"Agent {stage} 达到{label}上限，本轮没有通过校验的新产物。"
        run.event(stage, "stage_finished", status="budget_reached", llm_status=status,
                  count=count, reason=reason, **details)
        return reason
    run.event(stage, "stage_finished", status=result["status"], llm_status=status,
              count=count, errors=result["errors"], **details)
    if result["status"] != "completed":
        raise RuntimeError(f"Agent {stage} 未完成。{' '.join(result['errors'] or [status])}")
    return None


def _run_pipeline(run, options, memory_db, data_root, membership, clients):
    run.save(status="running")
    stage_configs = {stage: stage_settings(stage) for stage in (1, 2, 3)}
    budgets = {}
    if options.mode == "llm":
        for stage in (2, 3):
            config = stage_configs[stage]
            budgets[stage] = ModelBudget(config["max_turns"], config["max_tool_calls"])
        retry_settings = {"max_retries": options.api_max_attempts - 1,
                          "retry_wait_seconds": options.api_retry_wait_seconds}
        for settings in stage_configs.values():
            settings["llm"] = {**settings.get("llm", {}), **retry_settings}
        if clients is None:
            env = local_environment()
            clients = {stage: build_client(stage, stage_configs.get(stage, {}).get("llm", retry_settings),
                                           env, emit=run.emitter(stage))
                       for stage in (1, 2, 3, 6)}
    clients = clients or {}
    run.secrets = tuple({client.api_key for client in clients.values() if getattr(client, "api_key", "")})
    bundle, eda = run_eda(run, options, stage_configs[1], clients.get(1), data_root)
    allowed = market_datasets(bundle)
    if not allowed:
        raise ValueError("没有可进入回测的行情数据集。")
    eda["dataset_contracts"] = [item for item in bundle.catalog() if item["dataset_id"] in allowed]
    brief = {"objective": options.objective, "allowed_datasets": allowed, "phase": "explore", "explored": [],
             "next_objectives": ["首轮尽量覆盖不同量价机制，借鉴知识库中的因子并说明构造差异。"]}
    manager = ResearchManager(options.objective, options.max_rounds, client=clients.get(6))
    all_records, all_ideas = [], {}
    panels, seen = {}, set()
    common = {"agent1_run": str(bundle.root), "memory_db": str(memory_db), "operator_file": str(PROJECT_ROOT / "ts_operators.md"),
              "mode": options.mode, "development_memory_only": True, "curated_memory": True}
    compiler = None
    for round_index in range(1, options.max_rounds + 1):
        run.save(round=round_index)
        run.start_stage(2, "发散探索量价机制" if round_index == 1 else "围绕父因子提出可检验的改进")
        round_root = run.root / f"round_{round_index:02}"
        limit = options.ideas_per_round if round_index == 1 else len(brief["refinement_targets"])
        ideation = IdeaAgent(IdeaConfig.from_dict({**stage_configs[2], **common, "output_root": str(round_root / "agent2"),
                                                   "min_ideas": 1, "max_ideas": limit}),
                             clients.get(2), brief=brief, emit=run.emitter(2))
        ideation.budget = budgets.get(2)
        ideas = ideation.run()
        reason = finish_specialist(run, 2, ideas, len(ideas["ideas"]))
        if reason:
            break
        all_ideas.update({idea["idea_id"]: idea for idea in ideas["ideas"]})

        run.start_stage(3, "构造表达式并检查字段、滞后与数值覆盖")
        construction = ExpressionAgent(ExpressionConfig.from_dict({
            **stage_configs[3], **common, "agent2_run": str(ideation.artifacts.root), "output_root": str(round_root / "agent3"),
            "max_expressions_per_idea": 3 if round_index == 1 else 2,
        }), clients.get(3), emit=run.emitter(3), brief={
            "phase": brief["phase"], "previous_expressions": [
                {"dataset_id": row["dataset_id"], "expression": row["expression"], "canonical": row.get("canonical"),
                 "source": {"raw_expression": row.get("selected_expression")}}
                for row in all_records if row.get("expression")
            ],
        })
        construction.budget = budgets.get(3)
        expressions = construction.run()
        reason = finish_specialist(run, 3, expressions, len(expressions["expressions"]),
                                   deferred=len(expressions["idea_dispositions"]))
        if reason:
            break
        compiler = construction.compiler

        run.start_stage(4, "在样本内评估新公式的网格和稳定性")
        candidates = expressions["expressions"]
        records = evaluate_round(run, options, bundle, all_ideas, candidates, construction.compiler,
                                 seen, panels, membership, clients.get(6))
        all_records.extend(records)
        dump_json(round_root / "evaluations_is.json", run.redact(records))
        dump_json(run.root / "evaluations.json", run.redact(all_records))
        evaluated = sum(record["status"] == "evaluated" for record in records)
        run.event(4, "stage_finished", evaluated=evaluated, skipped=len(candidates) - evaluated)

        run.start_stage(5, "写入样本内指标、稳定性和评审意见")
        index_round(run, records, bundle)
        written = write_feedback(memory_db, records, run.id, bundle.research_end, ideas=all_ideas,
                                 emit=lambda event, **payload: run.event(5, event, **payload))
        run.event(5, "stage_finished", written=written)

        run.start_stage(6, "结合研究目标和知识库决定是否继续")
        evidence = round_evidence(ideas, expressions, records, written)
        parents = refinement_targets(records, all_ideas, options.ideas_per_round, offline=options.mode == "offline")
        with FactorLibrary(memory_db) as library:
            snapshot = library.snapshot(bundle.research_end, now_utc())
            matches = snapshot.search(options.objective, limit=12)
        budget_stop = None
        for stage, budget in budgets.items():
            budget_stop = budget.closing_reason(stage)
            if budget_stop:
                break
        decision = run.redact(manager.decide(round_index, evidence, eda, [], matches, emit=run.emitter(6),
                                            refinement_targets=parents, budget_stop=budget_stop))
        round_record = {"round": round_index, "ideas": len(ideas["ideas"]), "expressions": len(expressions["expressions"]),
                        "evaluated": evaluated, "feedback": written,
                        "agent2_run": ideation.artifacts.run_id, "agent3_run": construction.artifacts.run_id,
                        "decision": decision}
        dump_json(round_root / "manager_decision.json", decision)
        run.save(rounds=[*run.state["rounds"], round_record])
        run.event(6, "manager_decision", **decision)
        run.event(6, "stage_finished", action=decision["action"])
        if decision["action"] == "stop":
            reason = decision["reason"]
            break
        # Only the manager's IS evidence and the frozen data contract feed the next round.
        parents = decision["refinement_targets"]
        brief = {"objective": options.objective, "allowed_datasets": sorted({item["dataset_id"] for item in parents}),
                 "phase": "refine", "refinement_targets": parents, "explored": decision["explored"],
                 "explored_fingerprints": sorted({idea["fingerprint"] for idea in all_ideas.values()}),
                 "prior_round": round_index, "batch_summary": decision["batch_summary"],
                 "evidence_ids_by_parent": {item["expression_id"]: bundle.field_evidence(
                     item["dataset_id"], item["required_fields"])[:12] for item in parents},
                 "next_objectives": decision["next_objectives"], "target_families": decision["target_families"]}

    panels.clear()
    if budgets:
        run.save(remaining_budgets={str(stage): vars(budget) for stage, budget in budgets.items()})
    warnings = render_results(run, options, bundle, all_records, all_ideas, compiler, membership)
    dump_json(run.root / "evaluations.json", run.redact(all_records))
    publish_results(run, run.redact(all_records), bundle)
    run.save(warnings=warnings)
    failures = [row for row in all_records if row.get("display_error")]
    if failures:
        run.finish("partial", f"{len(failures)} 条回测未完成分段展示，请查看实验记录。")
    else:
        count = sum(row["status"] == "evaluated" for row in all_records)
        run.finish("completed", reason + (f" 已汇总 {count} 条回测。" if count else " 本次暂无可展示的回测。"))
