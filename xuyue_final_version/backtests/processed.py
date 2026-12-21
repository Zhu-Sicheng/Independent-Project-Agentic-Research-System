"""Read the point-in-time S&P 500 panel with Agent 1 field names."""
from pathlib import Path

import pandas as pd

from .config import PROJECT_ROOT
from .panel import PanelStore, load_panel

PANEL = PROJECT_ROOT / "processed" / "panel"
COLUMNS = {"Adj_Open": "open", "Adj_High": "high", "Adj_Low": "low",
           "Adj_Close": "close", "Adj_Volume": "volume", "Adj_MktCap": "cap"}


def research_panel(bundle, dataset_id, membership, mode, *, display=False):
    dataset = bundle.source_datasets[dataset_id]
    equity = Path(dataset["name"]).parent.name == "OHLCVolumeMktCap"
    if mode == "csv" or not equity or Path(bundle.eda_config.data_root).resolve() != (PROJECT_ROOT / "data").resolve():
        return load_panel(bundle, dataset_id, membership_file=membership, display=display)

    metadata = bundle.candidate_fields(dataset_id)
    # A single panel serves every EDA sample size, including legacy "selected" configs.
    fields = {}
    for raw, name in COLUMNS.items():
        frame = pd.read_parquet(PANEL / f"{name}.parquet")
        if not display:
            frame = frame.loc[:bundle.research_end].copy()
        if frame.empty or not frame.index.is_monotonic_increasing or not frame.index.is_unique:
            raise ValueError(f"无可用的有序行情日期或存在重复日期：{name}")
        if fields:
            first = fields["open"]
            if not frame.index.equals(first.index) or not frame.columns.equals(first.columns):
                raise ValueError("Parquet 行情日期或证券不一致。")
        fields[name] = fields[raw] = frame
    close = fields["close"]
    provenance = {"dataset": dataset["name"], "portfolio": "cross_sectional",
                  "universe": "factorlab S&P 500 PIT", "panel_mode": "full",
                  "selected_files": len(close.columns), "discovered_files": dataset["discovered_file_count"],
                  "start": str(close.index[0].date()), "end": str(close.index[-1].date())}
    return PanelStore(fields, metadata, close.notna(), dataset_id=dataset_id, provenance=provenance)
