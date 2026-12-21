"""Agent 4a -- in-sample factor evaluation.

Runs the approved expression through the in-sample grid search, the in-sample
stability battery and hands the compact evidence to the reviewer. It cannot see
any out-of-sample date (``panel_is`` is the cut panel).
"""

from __future__ import annotations

from dataclasses import asdict
from typing import Iterable

from backtests.config import BacktestSettings
from backtests.expressions import FactorSpec
from backtests.coverage import coverage_report
from backtests.stability import stability_summary
from research.common import PROJECT_ROOT, ExpressionConfig
from research.expressions import ExpressionCompiler
from research.operators import OperatorRegistry

from .isolation import IS_PROTOCOL


def _grid_settings(grid_summary: dict, pnl_mode: str = "additive", settings: dict | None = None):
    import math

    best = grid_summary.get("best") or {}
    cap = best.get("cap_filter")
    try:
        cap = None if cap is None else float(cap)
    except (TypeError, ValueError):
        cap = None
    if cap is not None and not math.isfinite(cap):
        cap = None  # the grid stores the "no cap filter" cell as NaN in a DataFrame
    return BacktestSettings(**(settings or {})).replace(
        decay=int(best.get("decay") or 0),
        transform=str(best.get("transform") or "none"),
        cap_filter=cap,
        pnl_mode=pnl_mode,
    )


def hypothesis_from_idea(idea: dict) -> dict:
    direction = idea.get("expected_return_direction", "positive")
    return {
        "name": idea.get("title") or idea.get("idea_id", "idea"),
        "mechanism": idea.get("mechanism", ""),
        "signal_concept": idea.get("signal_concept", ""),
        "family": idea.get("family", ""),
        "expected_sign": "positive" if direction == "positive" else "negative",
        "forecast_horizon_days": idea.get("forecast_horizon_days"),
        "source": "xy_agent2",
    }


def evaluate_is_candidates(
    panel_is,
    candidates: Iterable[dict],
    ideas: dict,
    seen: set,
    run_id: str,
    round_index: int,
    grid,
    critic,
    max_rounds: int = 1,
    verbose: bool = True,
    *,
    compiler: ExpressionCompiler | None = None,
    allow_research_candidates: bool = True,
    emit=None,
    debater=None,
) -> list[dict]:
    """Evaluate new Agent-3 expressions with IS data only.

    Returns records with the in-sample grid evidence, the stability battery on
    the IS panel and the reviewer decision. Nothing here can see an
    out-of-sample date.
    """
    if grid.panel is not panel_is or grid.split_masks.has_oos:
        raise ValueError("The grid and reviewer must receive the same isolated IS panel")
    if compiler is None:
        compiler = ExpressionCompiler(OperatorRegistry(PROJECT_ROOT / "ts_operators.md"), ExpressionConfig())
    records: list[dict] = []
    for candidate in candidates:
        status = str(candidate.get("status", ""))
        if not (
            candidate.get("ready_for_agent4_factor_evaluation")
            or (allow_research_candidates and status.startswith(("research_validated", "critic_revision")))
        ):
            continue
        idea = ideas.get(candidate.get("idea_id", ""), {})
        hypothesis = candidate.get("hypothesis") or hypothesis_from_idea(idea)
        record = {
            "round": round_index,
            "expression_id": candidate.get("expression_id"),
            "idea_id": candidate.get("idea_id"),
            "parent_expression_id": candidate.get("parent_expression_id"),
            "dataset_id": panel_is.dataset_id,
            "family": idea.get("family") or candidate.get("family", "unknown"),
            "portfolio": panel_is.portfolio,
            "required_fields": idea.get("required_fields") or candidate.get("fields"),
            "field_blockers": candidate.get("field_blockers") or {},
            "hypothesis": hypothesis.get("name"),
            "forecast_horizon_days": hypothesis.get("forecast_horizon_days"),
            "expression_raw": candidate.get("expression"),
            "status": "rejected_before_backtest",
        }
        try:
            expression = candidate["expression"]
            spec = FactorSpec(expression, compiler, panel_is.metadata, record["required_fields"])
            compiled = spec.compile()
            if record["required_fields"] and compiled.info.fields != set(record["required_fields"]):
                raise ValueError("The formula must use all required hypothesis fields")
            record["preview_lag"] = candidate.get("execution_lag", compiler.config.execution_lag)
            record["panel"] = panel_is.provenance
            identity = (panel_is.dataset_id, compiled.metadata["canonical"], grid.base.delay)
            if identity in seen:
                if emit:
                    emit("duplicate_candidate", expression_id=record["expression_id"], expression=expression)
                continue
            record["expression"] = expression
            record["canonical"] = compiled.metadata["canonical"]
            if verbose:
                print(f"  [IS] grid: {expression}", flush=True)
            if emit:
                emit("backtest_started", expression_id=record["expression_id"], expression=expression, dataset=panel_is.provenance.get("dataset"))
            if debater:
                record["debate"] = debater(hypothesis, spec)
            grid_result = grid.run_spec(spec)
            summary = grid_result.summary()
            record["selected_expression"] = spec.with_windows(tuple(grid_result.best_row.get("windows") or ()))
            record["sample_start"] = panel_is.dates[0].date().isoformat()
            seen.add(identity)
            record["is"] = {
                "coverage": coverage_report(grid_result.best.activity, grid_result.best.settings),
                "grid_warnings": int(grid_result.table["coverage_warning"].sum()),
                "grid_invalid": int((~grid_result.table["coverage_valid"]).sum()),
                "n_evals": grid_result.n_evals,
                "metrics": grid_result.best.metrics,
                "config": summary.get("best"),
                "settings": asdict(grid_result.best.settings),
            }
        except Exception as exc:  # pragma: no cover - defensive
            record["error"] = f"{type(exc).__name__}: {exc}"
            records.append(record)
            if emit:
                emit("backtest_failed", record=record)
            continue

        stability = None
        try:
            stability = stability_summary(panel_is, spec, grid_result)
            record["stability_is"] = stability
        except Exception as exc:  # pragma: no cover - defensive
            record["stability_error"] = f"{type(exc).__name__}: {exc}"

        review = critic.review(
            hypothesis,
            spec,
            grid_result,
            [],
            panel_is,
            max_rounds=max_rounds,
            stability=stability,
            extra={"evaluation_protocol": IS_PROTOCOL, "round": round_index, "debate": record.get("debate"),
                   "coverage": record["is"]["coverage"]},
        )
        record["decision"] = review.get("decision")
        record["reasoning"] = review.get("reasoning", "")
        record["review_source"] = review.get("source")
        record["suggested_changes"] = review.get("suggested_changes", [])
        revised = review.get("revised")
        if isinstance(revised, dict) and revised.get("expression"):
            record["revised_expression"] = str(revised["expression"])
            record["revised_explanation"] = revised.get("explanation", "")
        record["status"] = "evaluated"
        if verbose:
            print(f"    {record['decision']}: {str(record['reasoning'])[:120]}", flush=True)
        records.append(record)
        if emit:
            emit("backtest_evaluated", record=record)
    return records
