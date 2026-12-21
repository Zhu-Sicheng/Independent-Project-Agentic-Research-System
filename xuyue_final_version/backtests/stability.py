"""Small, reproducible perturbation battery around the IS grid winner."""

import math

from .engine import run_backtest
from .metrics import pearson


def stability_summary(panel, spec, grid_result):
    baseline = grid_result.best
    settings = baseline.settings.replace(compute_ic=False, keep_positions=False)
    windows = tuple(grid_result.best_row.get("windows") or ())
    score = baseline.metrics["sharpe"]
    flags, variants = [], []

    def test(group, value, factor, variant):
        result = run_backtest(factor, panel, variant)
        variants.append({"group": group, "value": value, "sharpe": result.metrics["sharpe"],
                         "pnl_corr": pearson(baseline.pnl, result.pnl)["pearson"]})

    for index, window in enumerate(windows[:2]):
        alternative = list(windows)
        alternative[index] = min(spec.compiler.config.max_window, max(window + 1, round(window * 1.25)))
        if alternative[index] == window:
            continue
        try:
            adjusted = spec.evaluate(panel, alternative)
        except ValueError:
            continue
        test("window", alternative, adjusted, settings)
    for decay in (0, 5, 20):
        if decay != settings.decay:
            test("decay", decay, grid_result.best_factor, settings.replace(decay=decay))
    if panel.portfolio == "cross_sectional":
        transform = "rank" if settings.transform == "none" else "none"
        test("transform", transform, grid_result.best_factor, settings.replace(transform=transform))

    def span(group):
        scores = [item["sharpe"] for item in variants if item["group"] == group and math.isfinite(item["sharpe"])]
        if not scores or not math.isfinite(score):
            return None
        width = max([score, *scores]) - min([score, *scores])
        if width > 0.5:
            flags.append(f"{group}_sensitivity")
        return width

    spans = {f"{group}_sharpe_span": span(group) for group in ("window", "decay", "transform")}
    sub_score = (baseline.subuniverse.metrics or {}).get("sharpe") if baseline.subuniverse else None
    sub_delta = sub_score - score if sub_score is not None and math.isfinite(sub_score) and math.isfinite(score) else None
    if sub_delta is not None and sub_delta < -0.5:
        flags.append("subuniverse_sensitivity")
    correlations = [item["pnl_corr"] for item in variants if math.isfinite(item["pnl_corr"])]
    min_corr = min(correlations, default=None)
    if min_corr is not None and min_corr < 0.5:
        flags.append("low_variant_pnl_correlation")
    if baseline.metrics["held_return_coverage"] < 0.99:
        flags.append("missing_held_returns")
    return {"baseline_sharpe": score, "subuniverse_sharpe": sub_score, "subuniverse_delta": sub_delta,
            **spans, "min_pnl_corr": min_corr, "flags": flags, "variants": variants}
