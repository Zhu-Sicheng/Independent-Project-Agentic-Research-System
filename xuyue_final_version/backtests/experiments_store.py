"""Paths for local, date-ordered backtest archives."""

import re
from datetime import date

from .config import PROJECT_ROOT

EXPERIMENTS = PROJECT_ROOT / "experiments"


def iter_experiment_dirs():
    return sorted(path for path in EXPERIMENTS.glob("*-mining-runs") if path.is_dir())


def date_of(run_id):
    match = re.match(r"(\d{4})-?(\d{2})-?(\d{2})", run_id)
    if match:
        try:
            return date(*(int(part) for part in match.groups())).strftime("%Y%m%d")
        except ValueError:
            pass
    return date.today().strftime("%Y%m%d")
