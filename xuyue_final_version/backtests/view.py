"""Save post-research PnL plots from the selected backtest settings."""

import math
import os

from .config import PROJECT_ROOT
from .metrics import cumulative_curve


def draw_panels(pnl, turnover, segments, masks, target, title, *, pnl_mode):
    os.environ.setdefault("MPLCONFIGDIR", str(PROJECT_ROOT / "outputs" / ".matplotlib"))
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure

    figure = Figure(figsize=(10, 4), dpi=120, layout="constrained")
    FigureCanvasAgg(figure)
    pnl_ax, turnover_ax = figure.subplots(2, 1, sharex=True, gridspec_kw={"height_ratios": [3, 1]})
    curve = cumulative_curve(pnl.fillna(0), mode=pnl_mode)
    pnl_ax.plot(curve.index, curve, color="#0b796f", linewidth=1.4)
    turnover_ax.plot(turnover.index, turnover, color="#597281", linewidth=0.65)
    for name, color in (("oos", "#c6e2e8"), ("holdout", "#ecdabe")):
        if name in masks.masks:
            dates = masks.masks[name].index[masks.masks[name]]
            if len(dates):
                for axis in (pnl_ax, turnover_ax):
                    axis.axvspan(dates[0], dates[-1], alpha=0.45, color=color, linewidth=0)
    labels = []
    for name in ("is", "oos", "holdout"):
        score = (segments.get(name) or {}).get("sharpe")
        if score is not None and math.isfinite(score):
            labels.append(f"{name.upper()} Sharpe {score:.2f}")
    pnl_ax.set_title(title + ("  |  " + "  ·  ".join(labels) if labels else ""), loc="left", fontsize=10)
    pnl_ax.set_ylabel("Cumulative PnL")
    turnover_ax.set_ylabel("Turnover")
    for axis in (pnl_ax, turnover_ax):
        axis.spines[["right", "top"]].set_visible(False)
        axis.grid(axis="y", color="#dee7ea", linewidth=0.55)
    figure.savefig(target)
