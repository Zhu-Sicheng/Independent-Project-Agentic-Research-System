"""Index every research attempt and publish the frozen run's results."""
import json
import sqlite3
from contextlib import closing

import pandas as pd

from agent1.core import clean_json, dump_json


def index_round(run, records, bundle):
    database = run.root.parent / "experiments.sqlite3"
    with closing(sqlite3.connect(database, timeout=30)) as db, db:
        db.execute("""CREATE TABLE IF NOT EXISTS attempts (
            run_id TEXT, dataset TEXT, canonical TEXT, cutoff TEXT, payload TEXT,
            PRIMARY KEY(run_id, dataset, canonical))""")
        db.execute("""CREATE TABLE IF NOT EXISTS field_usage (
            dataset TEXT, field TEXT, run_id TEXT, canonical TEXT,
            PRIMARY KEY(dataset, field, run_id, canonical))""")
        for row in run.redact(clean_json(records)):
            dataset = row["dataset_id"]
            key = row.get("canonical") or row.get("expression_raw") or row["expression_id"]
            # Only development evidence enters the cross-run lookup.
            evidence = {name: row.get(name) for name in (
                "expression_id", "round", "family", "hypothesis", "selected_expression",
                "decision", "status", "error", "reasoning", "debate", "parent_expression_id")}
            evidence["expression"] = row.get("expression") or row.get("expression_raw")
            evidence["metrics"] = row.get("is", {}).get("metrics")
            evidence["settings"] = row.get("is", {}).get("settings")
            evidence["flags"] = row.get("stability_is", {}).get("flags", [])
            db.execute("INSERT OR REPLACE INTO attempts VALUES (?,?,?,?,?)",
                       (run.id, dataset, key, bundle.research_end, json.dumps(evidence, ensure_ascii=False)))
            for field in row.get("required_fields") or []:
                db.execute("INSERT OR IGNORE INTO field_usage VALUES (?,?,?,?)",
                           (dataset, field, run.id, key))


def field_evidence(run, bundle, dataset, fields):
    database = run.root.parent / "experiments.sqlite3"
    cards = {}
    for field in fields:
        metadata = bundle.fields[dataset].get(field, {})
        cards[field] = {key: metadata.get(key) for key in (
            "semantic_role", "unit", "factor_usage", "missing_fraction", "blocking_reasons")}
        cards[field]["history"] = []
    if database.exists():
        with closing(sqlite3.connect(database, timeout=30)) as db:
            for field, card in cards.items():
                rows = db.execute("""SELECT payload FROM attempts JOIN field_usage
                    USING(run_id, dataset, canonical)
                    WHERE dataset=? AND field=? AND cutoff<=?
                    ORDER BY attempts.rowid DESC LIMIT 5""", (dataset, field, bundle.research_end))
                for payload, in rows:
                    item = json.loads(payload)
                    card["history"].append({"formula": item["selected_expression"] or item["expression"],
                                            "decision": item["decision"], "flags": item["flags"],
                                            "sharpe": (item["metrics"] or {}).get("sharpe")})
    return cards


def publish_results(run, records, bundle):
    rows, pool, fields = [], [], {}
    for item in records:
        display = item.get("display", {})
        metrics = item.get("is", {}).get("metrics", {})
        row = {key: item.get(key) for key in ("round", "dataset_id", "idea_id", "expression_id",
               "parent_expression_id", "family", "hypothesis", "decision", "status", "error", "reasoning")}
        row.update(formula=item.get("selected_expression") or item.get("expression_raw"),
                   is_sharpe=metrics.get("sharpe"), rank_ic=metrics.get("rank_ic"),
                   oos_sharpe=display.get("oos_sharpe"), holdout_sharpe=display.get("holdout_sharpe"),
                   delay=run.state["options"]["delay"], cost_bps=run.state["options"]["cost_bps"],
                   panel_mode=item.get("panel", {}).get("panel_mode", run.state["options"]["panel_mode"]),
                   display_error=item.get("display_error"),
                   is_coverage_valid=item.get("is", {}).get("coverage", {}).get("valid"),
                   grid_invalid=item.get("is", {}).get("grid_invalid"),
                   coverage_warnings=" | ".join(display.get("coverage", {}).get("full", {}).get("warnings", [])),
                   debate=item.get("debate", {}).get("reason"))
        rows.append(row)
        if item.get("decision") == "accept":
            pool.append(row)
        fields.setdefault(item["dataset_id"], set()).update(item.get("required_fields") or [])
    pd.DataFrame(rows).to_csv(run.root / "summary.csv", index=False, encoding="utf-8-sig")
    dump_json(run.root / "pool" / "index.json", pool)
    returns = {}
    for row in pool:
        identity = row["expression_id"]
        path = run.root / "pool" / f"{identity}_pnl.parquet"
        if path.exists():
            returns[identity] = pd.read_parquet(path)["pnl"]
    if returns:
        pd.DataFrame(returns).corr().to_csv(run.root / "pool" / "pnl_correlations.csv")
    for dataset, names in fields.items():
        cards = field_evidence(run, bundle, dataset, sorted(names))
        dump_json(run.root / "field_cards" / f"{dataset}.json", cards)
