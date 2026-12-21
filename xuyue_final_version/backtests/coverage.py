"""Evaluate coverage on return dates after signal warm-up and execution lag."""
import numpy as np
import pandas as pd


def trading_days(valid_counts, held, missing_held, settings):
    counts = valid_counts.shift(settings.delay, fill_value=0)
    start = settings.warmup + max(settings.decay - 1, 0) + settings.delay
    return pd.DataFrame({
        "names": counts,
        "invested": held.any(axis=1),
        "missing": missing_held.any(axis=1),
        "held_count": held.sum(axis=1),
        "missing_count": missing_held.sum(axis=1),
    }, index=counts.index).iloc[start:]


def coverage_report(days, settings):
    warnings = []
    if days.empty:
        return {"valid": False, "warnings": ["预热及成交延迟后无可用交易日"], "days": 0}

    def stamp(index):
        return days.index[index].date().isoformat()

    thin = np.flatnonzero(days["names"].to_numpy() < settings.min_names)
    if thin.size:
        warnings.append(f"有效证券不足 {settings.min_names} 只，共 {thin.size} 天，首次 {stamp(thin[0])}，"
                        f"最低 {int(days['names'].min())} 只")

    # Missing returns on a position cannot be counted as days spent in cash.
    invested = days["invested"].to_numpy()
    edges = np.diff(np.r_[False, ~invested, False].astype(int))
    starts, ends = np.flatnonzero(edges == 1), np.flatnonzero(edges == -1)
    lengths = ends - starts
    longest = int(lengths.max(initial=0))
    if longest > settings.max_flat_days:
        pos = lengths.argmax()
        warnings.append(f"连续空仓 {longest} 天，超过 {settings.max_flat_days} 天上限"
                        f"（{stamp(starts[pos])} 至 {stamp(ends[pos] - 1)}）")
    active = int((invested & ~days["missing"].to_numpy()).sum())
    ratio = active / len(days)
    if ratio * 100 < settings.min_active_pct:
        warnings.append(f"有效交易日占比 {ratio:.1%}，低于 {settings.min_active_pct}%")
    if not active and not settings.min_active_pct:
        warnings.append("无有效交易日")
    positions = int(days["held_count"].sum())
    coverage = 1 - int(days["missing_count"].sum()) / positions if positions else 0
    if positions and coverage < 0.99:
        warnings.append(f"持仓收益覆盖率 {coverage:.2%}，低于 99%")
    # An isolated thin day warrants a warning, not rejection of an entire run.
    valid = (active > 0 and longest <= settings.max_flat_days
             and ratio * 100 >= settings.min_active_pct and coverage >= 0.99)
    return {"valid": valid, "warnings": warnings, "days": len(days), "thin_days": int(thin.size),
            "max_flat_days": longest, "active_days": active, "active_ratio": ratio,
            "held_return_coverage": coverage}
