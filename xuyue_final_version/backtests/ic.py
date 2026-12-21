"""Forward-return diagnostics for a frozen factor and execution delay."""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import metrics as M
from .split import signal_window_mask

DEFAULT_IC_HORIZONS = (1, 2, 3, 5, 10, 20)


def forward_return_labels(daily_returns, delay, horizon):
    """At signal row t, compound return rows t+delay through t+delay+horizon-1."""
    if delay < 1 or horizon < 1:
        raise ValueError("IC requires a positive execution delay and return horizon")
    returns = daily_returns.where(np.isfinite(daily_returns) & (daily_returns >= -1))
    if horizon == 1:
        return returns.shift(-delay)
    complete_loss = returns.eq(-1)
    log_returns = np.log1p(returns.mask(complete_loss, 0.0))
    compound = np.expm1(log_returns.rolling(horizon, min_periods=horizon).sum())
    compound = compound.mask(compound.notna() & complete_loss.rolling(horizon).sum().gt(0), -1.0)
    compound = compound.where(np.isfinite(compound))
    return compound.shift(-(delay + horizon - 1))


def ic_decay(factor, daily_returns, masks, *, delay, min_names, single_asset=False, forecast_horizon=None):
    """Evaluate the same as-of signal at multiple realized return horizons."""
    horizons = list(DEFAULT_IC_HORIZONS)
    if type(forecast_horizon) is int and 1 <= forecast_horizon <= 252 and forecast_horizon not in horizons:
        horizons.append(forecast_horizon)
    horizons.sort()
    segments = {name: [] for name, mask in masks.masks.items() if name != "full" and mask.any()}
    for horizon in horizons:
        fwd = forward_return_labels(daily_returns, delay, horizon)
        end_offset = delay + horizon - 1
        if not single_asset:
            rank = M.xs_spearman(factor, fwd, min_names=min_names)
            linear = M.xs_pearson(factor, fwd, min_names=min_names)
        for name in segments:
            mask = signal_window_mask(masks.masks[name], end_offset)
            if single_asset:
                aligned = pd.DataFrame({"signal": factor.loc[mask].iloc[:, 0], "forward": fwd.loc[mask].iloc[:, 0]}).dropna()
                metrics = {"pearson_ic": M.pearson(aligned["signal"], aligned["forward"])["pearson"],
                           "rank_ic": M.pearson(aligned["signal"].rank(), aligned["forward"].rank())["pearson"],
                           "n_days": len(aligned)}
            else:
                metrics = M.ic_statistics(rank.loc[mask], "rank_ic") | M.ic_statistics(linear.loc[mask], "pearson_ic")
            segments[name].append({"horizon": horizon, **metrics})
    return {"method": "time_series" if single_asset else "cross_sectional",
            "entry_lag": delay - 1, "forecast_horizon": forecast_horizon, "segments": segments}
