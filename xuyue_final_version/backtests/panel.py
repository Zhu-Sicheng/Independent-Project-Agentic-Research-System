"""Load the profiled data into an aligned panel with a historical universe mask."""

from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd

from agent1.core import load_source, parse_dates, read_json, sha256_file, source_path
from research.priors import role_fields


class PanelStore:
    def __init__(self, fields, metadata, universe, *, dataset_id="", portfolio="cross_sectional", provenance=None):
        self.fields, self.metadata, self.universe = fields, metadata, universe
        self.dates, self.tickers = universe.index, universe.columns
        self.dataset_id, self.portfolio = dataset_id, portfolio
        self.provenance = provenance or {}
        self._derived = {}

    def has(self, name):
        if name in self.fields:
            return True
        dependency = {"returns": "close", "cap_rank": "cap"}.get(name)
        return dependency in self.fields

    __contains__ = has

    def field(self, name):
        if name in self.fields:
            return self.fields[name]
        if name not in self._derived:
            if name == "returns" and self.has(name):
                self._derived[name] = self.fields["close"].pct_change(fill_method=None).replace([np.inf, -np.inf], np.nan)
            elif name == "cap_rank" and self.has(name):
                self._derived[name] = self.fields["cap"].where(self.universe).rank(axis=1, pct=True)
            else:
                raise KeyError(f"Panel has no {name!r} field")
        return self._derived[name]

    def subset(self, *, end):
        selection = self.dates <= pd.Timestamp(end)
        return PanelStore({name: frame.loc[selection] for name, frame in self.fields.items()},
                          self.metadata, self.universe.loc[selection], dataset_id=self.dataset_id,
                          portfolio=self.portfolio, provenance=self.provenance)


def historical_membership(dates, tickers, reference):
    """Match stable PERMNO identifiers to inclusive membership intervals."""
    rows = pd.read_csv(reference, usecols=["permno", "start_date", "end_date"], dtype={"permno": "string"})
    starts = parse_dates(rows["start_date"]).dt.tz_localize(None)
    ends = parse_dates(rows["end_date"]).dt.tz_localize(None)
    missing_end = rows["end_date"].astype("string").fillna("").str.strip().eq("")
    valid = starts.notna() & (missing_end | (ends >= starts))
    if not valid.all():
        raise ValueError("The historical membership file contains invalid intervals")
    rows = rows.assign(start=starts, end=ends)
    by_id = {str(key): group for key, group in rows.groupby("permno")}
    mask = np.zeros((len(dates), len(tickers)), dtype=bool)
    for column, ticker in enumerate(tickers):
        identity = str(ticker)
        if identity.lower().startswith("s") and identity[1:].isdigit():
            identity = identity[1:]
        matches = by_id.get(identity)
        if matches is None:
            continue
        for start, end in zip(matches["start"], matches["end"]):
            left = dates.searchsorted(start)
            right = len(dates) if pd.isna(end) else dates.searchsorted(end, side="right")
            mask[left:right, column] = True
    return pd.DataFrame(mask, index=dates, columns=tickers)


def load_panel(bundle, dataset_id: str, *, membership_file: str | None, display=False):
    dataset = bundle.source_datasets[dataset_id]
    date_column, entity_column = dataset["date_column"], dataset["entity_column"]
    if dataset["kind"] != "market_ohlcv" or not date_column or not entity_column:
        raise ValueError("A backtest needs a market dataset with observation dates and security identifiers")
    field_contract = bundle.candidate_fields(dataset_id)
    roles = role_fields(field_contract)
    if not roles["close"]:
        raise ValueError("The dataset does not expose a supported close price")
    root = Path(bundle.eda_config.data_root)
    config = replace(bundle.eda_config, max_rows_per_file=0,
                     research_end="2100-12-31" if display else bundle.research_end)
    artifacts = bundle.datasets[dataset_id]["analysis_artifacts"]
    profiles = [read_json(bundle.root / name) for name in artifacts]
    expected = {source["path"]: source["sha256"] for report in profiles if report["status"] == "completed"
                for source in report["sources"]}
    pieces = []
    # Use the complete discovery manifest. load_source checks every file against
    # its size, timestamp and schema, plus the EDA hash where available.
    sampled = {item["path"] for item in dataset["selected_files"]}
    for file in dataset["files"]:
        if file["path"] in sampled and file["path"] not in expected:
            raise ValueError(f"Source was not successfully profiled by Agent 1: {file['path']}")
        frame, _ = load_source(root, {**file, "sha256": expected.get(file["path"])}, dataset, config)
        if frame.empty:
            continue
        piece = frame[list(field_contract)].apply(pd.to_numeric, errors="coerce")
        piece["__date"] = parse_dates(frame[date_column]).dt.tz_localize(None).dt.normalize()
        piece["__entity"] = frame[entity_column].astype("string").str.strip()
        if piece["__entity"].isna().any() or piece["__entity"].eq("").any():
            raise ValueError("Market data contains empty security identifiers")
        pieces.append(piece)
    if not pieces:
        raise ValueError("No market observations within the selected time boundary")
    observations = pd.concat(pieces, ignore_index=True)
    pieces.clear()
    if observations.duplicated(["__date", "__entity"]).any():
        raise ValueError("Market data contains duplicate security-date observations")
    wide = observations.set_index(["__date", "__entity"]).unstack("__entity").sort_index()
    del observations
    fields = {name: wide[name].astype(float).replace([np.inf, -np.inf], np.nan) for name in field_contract}
    # Keep original input names and exact meanings for the shared expression compiler.
    for role, name in roles.items():
        if name and (role not in fields or role == name):
            fields[role] = fields[name]
    close = fields["close"]
    is_spy = dataset["name"].split("/")[-1].upper().startswith("SPY_OHLCVOLUME")
    if is_spy and len(close.columns) != 1:
        raise ValueError("The SPY data must contain exactly one security")
    portfolio = "single_asset" if is_spy else "cross_sectional"
    provenance = {"dataset": dataset["name"], "selected_files": len(dataset["files"]), "panel_mode": "csv",
                  "discovered_files": dataset["discovered_file_count"], "portfolio": portfolio,
                  "start": str(close.index[0].date()), "end": str(close.index[-1].date())}
    if is_spy:
        universe = close.notna()
        provenance["universe"] = "SPY"
    elif membership_file:
        reference = source_path(root, membership_file)
        # Validate against the same Agent 1 source even when loading the display period.
        fingerprint = sha256_file(reference)
        reference_reports = [read_json(bundle.root / path) for item in bundle.datasets.values()
                             for path in item["analysis_artifacts"] if item["kind"] == "interval_reference"]
        if not any(source["path"] == membership_file and source["sha256"] == fingerprint
                   for report in reference_reports if report["status"] == "completed" for source in report["sources"]):
            raise ValueError("Historical membership file does not match the Agent 1 evidence")
        universe = historical_membership(close.index, close.columns, reference) & close.notna()
        if not universe.to_numpy().any():
            raise ValueError("The market dataset could not be joined to the historical universe by security ID")
        provenance["universe"] = membership_file
    else:
        universe = close.notna()
        provenance["universe"] = "available securities (no historical membership file)"
    return PanelStore(fields, field_contract, universe, dataset_id=dataset_id, portfolio=portfolio, provenance=provenance)
