"""Grid search over the post-processing knobs and the factor's own windows.

The search space the user asked for:

* decay in {0, 5, 20, 60} days
* cross-sectional transform in {none, rank, sign}
* cap filter in {none, drop the smallest 30% by cap rank}
* for expression factors: every literal time-series window may be re-drawn
  from {5, 20, 60, 120, 240}
* for script factors: declared ``param_grid`` values

Each point is a full backtest.  When an out-of-sample split is configured the
ranking uses the **in-sample** segment only; the untouched holdout is evaluated
afterwards and reported next to it (see :mod:`backtests.split`).
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field
from typing import Optional, Sequence

import numpy as np
import pandas as pd

from research.common import ExpressionConfig
from research.expressions import ExpressionCompiler
from research.operators import OperatorRegistry

from .config import PROJECT_ROOT, BacktestSettings, GridConfig, SampleSplit
from .panel import PanelStore
from .coverage import coverage_report
from .expressions import FactorSpec
from .engine import (
    BacktestResult,
    run_backtest,
    run_backtest_with_subuniverse,
    yearly_table,
)
from .split import SEGMENT_KEYS, SplitMasks, resolve_split, segment_metrics, signal_window_mask

IC_OBJECTIVES = {"ic", "ic_ir", "ic_positive_ratio"} | {
    name + suffix for name in ("rank_ic", "pearson_ic") for suffix in ("", "_std", "_days", "_ir", "_positive_ratio")
}


class GridError(ValueError):
    pass


def _round_metrics(metrics: Optional[dict], digits: int = 4) -> Optional[dict]:
    if not metrics:
        return None
    out = {}
    for key, value in metrics.items():
        try:
            value = float(value)
            out[key] = round(value, digits) if np.isfinite(value) else None
        except (TypeError, ValueError):
            out[key] = value
    return out


@dataclass
class GridResult:
    table: pd.DataFrame
    best: BacktestResult
    best_factor: pd.DataFrame
    best_row: dict
    objective: str
    n_evals: int
    failures: list[str] = field(default_factory=list)
    spec: Optional[FactorSpec] = None
    split_meta: dict = field(default_factory=dict)
    is_yearly: Optional[pd.DataFrame] = None
    oos_yearly: Optional[pd.DataFrame] = None
    holdout_yearly: Optional[pd.DataFrame] = None

    @property
    def has_oos(self) -> bool:
        return bool(self.split_meta.get("has_oos"))

    @property
    def has_holdout(self) -> bool:
        return bool(self.split_meta.get("has_holdout"))

    def top(self, n: int = 5) -> pd.DataFrame:
        cols = [
            c
            for c in (
                "decay",
                "transform",
                "cap_filter",
                "windows",
                "params",
                "sharpe",
                "ann_return",
                "turnover",
                "max_drawdown",
                "ic",
                "sharpe_is",
                "sharpe_oos",
                "sharpe_holdout",
                "sub_sharpe",
                "sub_ann_return",
            )
            if c in self.table.columns
        ]
        return self.table.head(n)[cols]

    def summary(self) -> dict:
        t = self.table
        if t.empty:
            return {"n_evals": 0}
        m = self.best.segments.get("is", self.best.metrics) if self.has_oos else self.best.metrics
        sharpe = t["sharpe_is"] if self.has_oos else t["sharpe"]
        pos = float((sharpe > 0).mean())
        good = float((sharpe > 0.5).mean())
        best = {
            "decay": self.best_row.get("decay"),
            "transform": self.best_row.get("transform"),
            "cap_filter": self.best_row.get("cap_filter"),
            "windows": list(self.best_row.get("windows") or []),
            "params": self.best_row.get("params") or {},
            "sharpe": round(float(m.get("sharpe", np.nan)), 3),
            "ann_return": round(float(m.get("ann_return", np.nan)), 4),
            "ann_vol": round(float(m.get("ann_vol", np.nan)), 4),
            "turnover": round(float(m.get("turnover", np.nan)), 3),
            "max_drawdown": round(float(m.get("max_drawdown", np.nan)), 4),
            "ic": round(float(m.get("ic", np.nan)), 4),
            "ic_ir": round(float(m.get("ic_ir", np.nan)), 3),
            "n_names": round(float(m.get("n_names", np.nan)), 1),
            "hit_rate": round(float(m.get("hit_rate", np.nan)), 3),
            "fitness": round(float(m.get("fitness", np.nan)), 3),
            "rank_ic": round(float(m.get("rank_ic", np.nan)), 4),
            "pearson_ic": round(float(m.get("pearson_ic", np.nan)), 4),
        }
        sub = self.best.subuniverse
        if sub is not None:
            sm = sub.segments.get("is", {}) if self.has_oos else sub.metrics
            best["sub_sharpe"] = round(float(sm.get("sharpe", np.nan)), 3)
            best["sub_ann_return"] = round(float(sm.get("ann_return", np.nan)), 4)
            best["sub_turnover"] = round(float(sm.get("turnover", np.nan)), 1)
            best["sub_rank_ic"] = round(float(sm.get("rank_ic", np.nan)), 4)
            out_sub = {
                "threshold": sub.threshold,
                "metrics": _round_metrics(sub.metrics),
                "segments": {
                    key: _round_metrics(value)
                    for key, value in (sub.segments or {}).items()
                },
            }
        else:
            out_sub = None
        out = {
            "objective": self.objective,
            "selection": "in-sample" if self.has_oos else "full-sample",
            "n_evals": int(self.n_evals),
            "best": best,
            "share_positive_sharpe": round(pos, 3),
            "share_sharpe_gt_0.5": round(good, 3),
            "yearly": self.best.yearly.reset_index().to_dict(orient="records"),
        }
        if out_sub is not None:
            out["subuniverse"] = out_sub
        if self.has_oos:
            segs = self.best.segments or {}
            out["split"] = {
                "description": self.split_meta.get("description"),
                "is_range": self.split_meta.get("is_range"),
                "oos_range": self.split_meta.get("oos_range"),
                "holdout_range": self.split_meta.get("holdout_range"),
                "n_is": self.split_meta.get("n_is"),
                "n_oos": self.split_meta.get("n_oos"),
                "n_holdout": self.split_meta.get("n_holdout"),
            }
            out["in_sample"] = _round_metrics(segs.get("is"))
            if (
                out.get("in_sample") is not None
                and self.is_yearly is not None
                and not self.is_yearly.empty
            ):
                out["in_sample"]["yearly"] = self.is_yearly.reset_index().to_dict(
                    orient="records"
                )
            out["out_of_sample"] = _round_metrics(segs.get("oos"))
            if (
                out.get("out_of_sample") is not None
                and self.oos_yearly is not None
                and not self.oos_yearly.empty
            ):
                out["out_of_sample"]["yearly"] = self.oos_yearly.reset_index().to_dict(
                    orient="records"
                )
        if self.has_holdout:
            segs = self.best.segments or {}
            out["holdout"] = _round_metrics(segs.get("holdout"))
            if (
                out.get("holdout") is not None
                and self.holdout_yearly is not None
                and not self.holdout_yearly.empty
            ):
                out["holdout"]["yearly"] = self.holdout_yearly.reset_index().to_dict(
                    orient="records"
                )
        return out


class GridSearch:
    def __init__(
        self,
        panel: PanelStore,
        config: Optional[GridConfig] = None,
        base: Optional[BacktestSettings] = None,
        split: Optional[SampleSplit] = None,
    ):
        self.panel = panel
        self.config = config or GridConfig()
        self.base = base or BacktestSettings()
        self.split_masks: SplitMasks = resolve_split(panel.dates, split)
        self.n_settings = (
            len(self.config.decays)
            * len(self.config.transforms)
            * len(self.config.cap_filters)
        )

    # ------------------------------------------------------------------ #
    # public API
    # ------------------------------------------------------------------ #
    def run_spec(self, spec: FactorSpec) -> GridResult:
        if spec.kind != "expression":
            raise GridError("Use a validated expression or a precomputed factor matrix")
        return self.run_expression(spec.expression, spec=spec)

    def run_expression(self, expression: str, spec: Optional[FactorSpec] = None) -> GridResult:
        if spec is None:
            compiler = ExpressionCompiler(OperatorRegistry(PROJECT_ROOT / "ts_operators.md"), ExpressionConfig())
            spec = FactorSpec(expression, compiler, self.panel.metadata)
        slots = spec.windows()
        combos = self._window_combos(slots)

        rows: list[dict] = []
        results: list[BacktestResult] = []
        factors: dict[int, pd.DataFrame] = {}
        failures: list[str] = []
        evals = 0

        # Reserve room for alternative windows even with a small evaluation budget.
        per_window = max(1, self.config.max_evals // len(combos))
        for cid, combo in enumerate(combos):
            if evals >= self.config.max_evals:
                break
            try:
                factor = spec.evaluate(self.panel, combo)
            except Exception as exc:
                failures.append(f"windows={combo}: {exc}")
                continue
            factors[cid] = factor
            limit = self.config.max_evals if cid == len(combos) - 1 else (cid + 1) * per_window
            warmup = spec.compile(spec.with_windows(combo)).info.warmup
            evals = self._sweep(factor, {"windows": combo, "params": None, "combo_id": cid},
                                rows, results, factors, failures, evals, limit=limit, warmup=warmup)

        return self._finish(rows, results, factors, failures, evals, spec)

    def run_matrix(self, matrix: pd.DataFrame, label: str = "matrix") -> GridResult:
        rows: list[dict] = []
        results: list[BacktestResult] = []
        factors = {0: matrix}
        failures: list[str] = []
        evals = self._sweep(
            matrix, {"windows": (), "params": None, "combo_id": 0}, rows, results, factors, failures, 0
        )
        return self._finish(rows, results, factors, failures, evals, None)

    # ------------------------------------------------------------------ #
    # internals
    # ------------------------------------------------------------------ #
    def _sweep(
        self,
        factor: pd.DataFrame,
        meta: dict,
        rows: list,
        results: list,
        factors: dict,
        failures: list,
        evals: int,
        limit: Optional[int] = None,
        warmup: int = 0,
    ) -> int:
        limit = self.config.max_evals if limit is None else limit
        settings_grid = list(itertools.product(self.config.decays, self.config.transforms, self.config.cap_filters))
        if 1 < limit - evals < len(settings_grid):
            indices = np.linspace(0, len(settings_grid) - 1, limit - evals, dtype=int)
            settings_grid = [settings_grid[i] for i in indices]
        for decay, transform, cap in settings_grid:
            if evals >= limit:
                break
            settings = self.base.replace(
                decay=int(decay),
                warmup=warmup,
                transform=str(transform),
                cap_filter=None if cap is None else float(cap),
                compute_ic=self.base.compute_ic and self.config.objective in IC_OBJECTIVES,
            )
            try:
                res = run_backtest(factor, self.panel, settings)
            except Exception as exc:
                failures.append(f"{settings}: {exc}")
                continue
            res.segments = segment_metrics(
                res.pnl,
                res.turnover,
                res.ic,
                factor,
                self.split_masks,
                ann=settings.ann,
                mode=settings.pnl_mode,
                pearson_ic=res.pearson_ic,
                delay=settings.delay,
            )
            # the full matrix is ~60 MB on a 6700 x 1200 panel; keep only the
            # best one (grid.best_factor) instead of one per evaluation
            res.factor = None
            is_days = res.activity.loc[self.split_masks.is_mask()]
            coverage = coverage_report(is_days, settings)
            row = {
                "coverage_valid": coverage["valid"],
                "coverage_warning": bool(coverage["warnings"]),
                "coverage_ratio": coverage.get("active_ratio", 0),
                "decay": int(decay),
                "transform": str(transform),
                "cap_filter": None if cap is None else float(cap),
                **meta,
                **res.metrics,
                **self._segment_columns(res.segments),
            }
            rows.append(row)
            results.append(res)
            evals += 1
        return evals

    def _sub_columns(self, sub) -> dict:
        m = sub.metrics or {}
        out = {
            "sub_threshold": sub.threshold,
            "sub_sharpe": m.get("sharpe"),
            "sub_ann_return": m.get("ann_return"),
            "sub_turnover": m.get("turnover"),
            "sub_max_drawdown": m.get("max_drawdown"),
            "sub_rank_ic": m.get("rank_ic"),
            "sub_pearson_ic": m.get("pearson_ic"),
            "sub_n_names": m.get("n_names"),
        }
        for seg, sm in (sub.segments or {}).items():
            if seg == "full":
                continue
            out[f"sub_sharpe_{seg}"] = sm.get("sharpe")
            out[f"sub_ann_return_{seg}"] = sm.get("ann_return")
        return out

    def _segment_columns(self, segments: Optional[dict]) -> dict:
        if not segments or not self.split_masks.has_oos:
            return {}
        out: dict = {}
        for segment in ("is", "oos", "holdout"):
            metrics = segments.get(segment)
            if not metrics:
                continue
            for key in dict.fromkeys((*SEGMENT_KEYS, self.config.objective)):
                value = metrics.get(key)
                if value is not None:
                    out[f"{key}_{segment}"] = value
        return out

    def _assign_segment_columns(self, table: pd.DataFrame, pos: int, segments: dict) -> None:
        for key, value in self._segment_columns(segments).items():
            table.loc[pos, key] = value

    def _finish(
        self,
        rows: list[dict],
        results: list[BacktestResult],
        factors: dict,
        failures: list[str],
        evals: int,
        spec: Optional[FactorSpec],
    ) -> GridResult:
        if not rows:
            raise GridError("grid search produced no successful backtest: " + "; ".join(failures[:5]))

        table = pd.DataFrame(rows)
        suffix = "_is" if self.split_masks.has_oos else ""
        objective = self.config.objective
        if f"{objective}{suffix}" not in table.columns:
            objective = "sharpe"

        # Both the objective and the turnover tie-break use the same research sample.
        score_col = f"{objective}{suffix}"
        sort_columns = ["_score", f"turnover{suffix}"]
        # If all settings fail, keep the broadest coverage for diagnostics only.
        if table["coverage_valid"].any():
            table["_score"] = table[score_col].fillna(-1e9).where(table["coverage_valid"], -np.inf)
        else:
            table["_score"] = table["coverage_ratio"]
        order = table.sort_values(sort_columns, ascending=[False, True])

        # IC is expensive; recompute it (and the segment metrics) only for the
        # configurations that are actually in the running
        top_positions = list(order.index[:10]) if self.base.compute_ic else []
        for pos in top_positions:
            cid = int(rows[pos]["combo_id"])
            factor = factors.get(cid)
            if factor is None or results[pos].settings.compute_ic:
                continue
            try:
                refreshed = run_backtest(
                    factor,
                    self.panel,
                    results[pos].settings.replace(compute_ic=True),
                )
            except Exception as exc:  # pragma: no cover - defensive
                failures.append(f"ic refresh failed: {exc}")
                continue
            refreshed.segments = segment_metrics(
                refreshed.pnl,
                refreshed.turnover,
                refreshed.ic,
                factor,
                self.split_masks,
                ann=refreshed.settings.ann,
                mode=refreshed.settings.pnl_mode,
                pearson_ic=refreshed.pearson_ic,
                delay=refreshed.settings.delay,
            )
            refreshed.factor = None
            results[pos] = refreshed
            for key in ("ic", "ic_ir", "ic_positive_ratio"):
                table.loc[pos, key] = refreshed.metrics.get(key, np.nan)
            self._assign_segment_columns(table, pos, refreshed.segments)

        order = table.sort_values(sort_columns, ascending=[False, True])
        best_idx = int(order.index[0])
        best_row = order.iloc[0].drop(labels=["_score"]).to_dict()
        best_settings = results[best_idx].settings
        best = run_backtest_with_subuniverse(
            factors[int(best_row["combo_id"])],
            self.panel,
            best_settings.replace(compute_ic=self.base.compute_ic),
        )
        best.segments = segment_metrics(
            best.pnl,
            best.turnover,
            best.ic,
            best.factor,
            self.split_masks,
            ann=best.settings.ann,
            mode=best.settings.pnl_mode,
            pearson_ic=best.pearson_ic,
            delay=best.settings.delay,
        )
        if best.subuniverse is not None:
            best.subuniverse.segments = segment_metrics(
                best.subuniverse.pnl,
                best.subuniverse.turnover,
                best.subuniverse.ic,
                best.subuniverse.factor,
                self.split_masks,
                ann=best.settings.ann,
                mode=best.settings.pnl_mode,
                pearson_ic=best.subuniverse.pearson_ic,
                delay=best.settings.delay,
            )
        is_yearly = None
        oos_yearly = None
        holdout_yearly = None
        if self.split_masks.has_oos:
            mask = self.split_masks.masks["is"]
            is_yearly = yearly_table(
                best.pnl.loc[mask],
                best.turnover.loc[mask],
                best.ic.loc[signal_window_mask(mask, best.settings.delay)],
                best.settings.ann,
                mode=best.settings.pnl_mode,
                delay=best.settings.delay,
            )
        if self.split_masks.has_oos:
            mask = self.split_masks.masks["oos"]
            oos_yearly = yearly_table(
                best.pnl.loc[mask],
                best.turnover.loc[mask],
                best.ic.loc[signal_window_mask(mask, best.settings.delay)],
                best.settings.ann,
                mode=best.settings.pnl_mode,
                delay=best.settings.delay,
            )
        if self.split_masks.has_holdout:
            mask = self.split_masks.masks["holdout"]
            holdout_yearly = yearly_table(
                best.pnl.loc[mask],
                best.turnover.loc[mask],
                best.ic.loc[signal_window_mask(mask, best.settings.delay)],
                best.settings.ann,
                mode=best.settings.pnl_mode,
                delay=best.settings.delay,
            )
        if best.subuniverse is not None:
            best_row.update(self._sub_columns(best.subuniverse))
        table = table.drop(columns=["_score"]).loc[order.index].reset_index(drop=True)
        best_factor = factors.get(int(best_row["combo_id"]), next(iter(factors.values())))

        return GridResult(
            table=table,
            best=best,
            best_factor=best_factor,
            best_row=best_row,
            objective=objective,
            n_evals=evals,
            failures=failures,
            spec=spec,
            split_meta=dict(self.split_masks.meta),
            is_yearly=is_yearly,
            oos_yearly=oos_yearly,
            holdout_yearly=holdout_yearly,
        )

    def _window_combos(self, slots: Sequence[int]) -> list[tuple]:
        k = len(slots)
        if k == 0:
            return [()]
        allowed = [int(w) for w in self.config.windows]
        base = tuple(int(w) for w in slots)
        max_win = max(1, int(self.config.max_evals) // min(8, max(1, self.n_settings)))

        if len(allowed) ** k <= max_win:
            return [base] + [combo for combo in itertools.product(allowed, repeat=k) if combo != base]

        rng = np.random.default_rng(self.config.seed)
        combos = [base]
        seen = {base}
        # coordinate sweep: move one window at a time, keep the rest at the base
        for i in range(k):
            for w in allowed:
                cand = list(base)
                cand[i] = w
                cand = tuple(cand)
                if cand not in seen:
                    seen.add(cand)
                    combos.append(cand)
        budget = max(0, max_win - len(combos))
        for _ in range(budget * 4):
            cand = tuple(int(value) for value in rng.choice(allowed, size=k))
            if cand not in seen:
                seen.add(cand)
                combos.append(cand)
            if len(combos) >= max_win:
                break
        return combos[:max_win]
