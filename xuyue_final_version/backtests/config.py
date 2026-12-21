"""Configuration for the local daily backtest."""

from dataclasses import dataclass, replace
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class BacktestSettings:
    y: str = "close_to_close"
    delay: int = 1
    decay: int = 0
    transform: str = "none"
    cap_filter: float | None = None
    neutralize: bool = True
    cost_bps: float = 0.0
    min_names: int = 10
    ann: int = 252
    subuniverse: float | None = 0.3
    compute_subuniverse: bool = True
    compute_ic: bool = True
    keep_positions: bool = False
    pnl_mode: str = "additive"
    max_flat_days: int = 60
    min_active_pct: int = 80
    warmup: int = 0

    def replace(self, **changes):
        return replace(self, **changes)


@dataclass(frozen=True)
class GridConfig:
    decays: tuple = (0, 5, 20, 60)
    transforms: tuple = ("none", "rank", "sign")
    cap_filters: tuple = (None, 0.3)
    windows: tuple = (5, 20, 60, 120, 240)
    max_evals: int = 96
    objective: str = "sharpe"
    seed: int = 42


@dataclass(frozen=True)
class SampleSplit:
    train_start: str | None = None
    train_end: str | None = None
    test_start: str | None = None
    test_end: str | None = None
    holdout_start: str | None = None
    holdout_end: str | None = None
    train_frac: float | None = None

    def is_configured(self):
        return self.train_frac is not None or self.train_end is not None or self.test_start is not None

    def describe(self):
        if self.train_frac is not None:
            return f"IS fraction {self.train_frac:g}"
        if self.is_configured():
            return f"IS through {self.train_end} / validation from {self.test_start or 'next session'} / holdout from {self.holdout_start or 'unset'}"
        return "Single sample"


US_EQUITY_SPLIT = SampleSplit(train_end="2020-12-31", holdout_start="2025-01-01")
