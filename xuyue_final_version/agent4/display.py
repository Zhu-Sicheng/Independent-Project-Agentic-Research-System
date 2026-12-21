"""Apply frozen IS settings for post-research display and plotting."""

from pathlib import Path
from types import SimpleNamespace

from backtests.config import PROJECT_ROOT, US_EQUITY_SPLIT
from backtests.engine import forward_returns, run_backtest, run_backtest_with_subuniverse
from backtests.expressions import FactorSpec
from backtests.ic import ic_decay
from backtests.coverage import coverage_report
from backtests.split import resolve_split, segment_metrics
from backtests.stability import stability_summary
from backtests.view import draw_panels
from research.common import ExpressionConfig
from research.expressions import ExpressionCompiler
from research.operators import OperatorRegistry

from .evaluation import _grid_settings


def display_evaluation(
    panel_full, records, run_id: str, output_root: Path, split=None, verbose=True,
    only_missing=True, labels=None, compute_stability=False, redraw=False,
    pnl_mode="additive", compiler=None,
):
    """Use the full panel only after the research loop has stopped."""
    masks = resolve_split(panel_full.dates, US_EQUITY_SPLIT if split is None else split)
    if compiler is None:
        compiler = ExpressionCompiler(OperatorRegistry(PROJECT_ROOT / "ts_operators.md"), ExpressionConfig())

    for record in records:
        if record.get("status") != "evaluated" or (only_missing and record.get("display") and not redraw):
            continue
        expression_id = record["expression_id"]
        info = (labels or {}).get(expression_id) or {}
        title = info.get("label") or "Factor"
        if info.get("slug"):
            title += " · " + info["slug"]
        try:
            is_result = record["is"]
            config = is_result["config"]
            settings = _grid_settings({"best": config}, pnl_mode, is_result.get("settings")).replace(keep_positions=False)
            spec = FactorSpec(record["expression"], compiler, panel_full.metadata, record.get("required_fields"))
            factor = spec.evaluate(panel_full, config.get("windows") or ())
            backtest = run_backtest_with_subuniverse if compute_stability else run_backtest
            result = backtest(factor, panel_full, settings)
            decay_report = ic_decay(result.factor, forward_returns(panel_full, settings.y), masks,
                                    delay=settings.delay, min_names=max(10, settings.min_names // 2),
                                    single_asset=panel_full.portfolio == "single_asset",
                                    forecast_horizon=record.get("forecast_horizon_days"))
            segments = segment_metrics(
                result.pnl, result.turnover, result.ic, result.factor, masks,
                ann=settings.ann, mode=settings.pnl_mode, pearson_ic=result.pearson_ic, delay=settings.delay,
            )
            segments["is"] = is_result["metrics"]
            segments["full"] = result.metrics
            target = output_root / "display" / expression_id / "pnl.png"
            target.parent.mkdir(parents=True, exist_ok=True)
            draw_panels(result.pnl, result.turnover, segments, masks, target, title, pnl_mode=settings.pnl_mode)
            coverage = {name: coverage_report(result.activity.loc[mask], settings)
                        for name, mask in masks.masks.items() if name != "full" and mask.any()}
            coverage["full"] = coverage_report(result.activity, settings)
            record["display"] = {
                "coverage": coverage,
                "segments": segments,
                "ic_decay": decay_report,
                "split": masks.meta,
                "figure": target.relative_to(output_root).as_posix(),
                "label": info.get("label"),
                "slug": info.get("slug"),
                "hypothesis": info.get("hypothesis"),
                "oos_sharpe": (segments.get("oos") or {}).get("sharpe"),
                "holdout_sharpe": (segments.get("holdout") or {}).get("sharpe"),
            }
            if record.get("decision") == "accept":
                pool = output_root / "pool"
                pool.mkdir(exist_ok=True)
                result.factor.to_parquet(pool / f"{expression_id}.parquet")
                result.pnl.rename("pnl").to_frame().to_parquet(pool / f"{expression_id}_pnl.parquet")
            if compute_stability:
                selected = SimpleNamespace(best=result, best_row=config, best_factor=factor)
                record["display"]["stability"] = stability_summary(panel_full, spec, selected)
            if verbose:
                print(f"  [display] {expression_id}: {target}", flush=True)
        except (OSError, ValueError, KeyError) as exc:
            record["display_error"] = f"{type(exc).__name__}: {exc}"
    return records
