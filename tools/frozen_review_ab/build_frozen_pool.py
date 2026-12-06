"""Build a frozen candidate pool for the causal reviewer A/B.

We reuse every already-evaluated expression that has both in-sample evidence and
displayed OOS/holdout segments. The reviewer A/B then re-judges the same frozen
candidates twice -- with and without the debater's challenge -- so the only
difference between the two accepted pools is the debater itself.

Outputs ``.git/frozen_pool/candidates.jsonl`` plus a short stats file.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
EXPERIMENTS = REPO / "experiments"
OUT = REPO / ".git" / "frozen_pool"


def canonical(expression: str) -> str:
    from factorlab.expr import parser as P

    return P.to_string(P.parse(expression))


def hypothesis_for(record: dict, run_dir: Path) -> dict:
    idea_id = record.get("idea_id")
    ideas = {}
    for ideas_path in run_dir.glob("agent2/*/ideas.json"):
        try:
            payload = json.loads(ideas_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        items = payload.get("ideas", payload) if isinstance(payload, dict) else payload
        for idea in items or []:
            if isinstance(idea, dict) and idea.get("idea_id"):
                ideas[idea["idea_id"]] = idea
    idea = ideas.get(idea_id) or {}
    if idea:
        from factorlab.agent4.evaluation import hypothesis_from_idea

        return hypothesis_from_idea(idea)
    return {
        "name": record.get("hypothesis") or "recovered hypothesis",
        "mechanism": record.get("hypothesis") or "",
        "signal_concept": "",
        "family": record.get("_family") or "",
        "expected_sign": "positive",
        "forecast_horizon_days": None,
        "source": "recovered",
    }


def evaluation_files() -> list[Path]:
    patterns = (
        "*/evaluations.json",
        "*/*/evaluations.json",
        "*/runs/*/evaluations.json",
        "*/runs/*/*/evaluations.json",
    )
    files: list[Path] = []
    for pattern in patterns:
        files.extend(sorted(EXPERIMENTS.glob(pattern)))
    return sorted(set(path for path in files if path.is_file()))


def metric(block, key):
    try:
        value = float((block or {}).get(key))
    except (TypeError, ValueError):
        return None
    return value if value == value and abs(value) != float("inf") else None


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    files = evaluation_files()
    print("evaluation files:", len(files))
    candidates = {}
    sources = Counter()
    skipped = Counter()
    for path in files:
        run_dir = path.parent
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            skipped["unreadable"] += 1
            continue
        hypotheses = None
        for record in payload.get("records") or []:
            if record.get("status") != "evaluated" or not record.get("expression"):
                skipped["not_evaluated"] += 1
                continue
            is_metrics = ((record.get("is") or {}).get("metrics")) or {}
            segments = ((record.get("display") or {}).get("segments")) or {}
            oos = segments.get("oos") or {}
            hold = segments.get("holdout") or {}
            if metric(is_metrics, "sharpe") is None:
                skipped["no_is"] += 1
                continue
            if metric(oos, "sharpe") is None or metric(hold, "sharpe") is None:
                skipped["no_display"] += 1
                continue
            try:
                key = canonical(record["expression"])
            except Exception:
                skipped["unparseable"] += 1
                continue
            if key in candidates:
                continue
            if hypotheses is None:
                hypotheses = True
            hypothesis = hypothesis_for(record, run_dir)
            debate = record.get("debate") or {}
            candidates[key] = {
                "expression": record["expression"],
                "hypothesis": hypothesis,
                "is_sharpe": metric(is_metrics, "sharpe"),
                "is_turnover": metric(is_metrics, "turnover"),
                "is_max_drawdown": metric(is_metrics, "max_drawdown"),
                "is_ic": metric(is_metrics, "ic"),
                "is_rank_ic": metric(is_metrics, "rank_ic"),
                "is_metrics": is_metrics,
                "is_config": (record.get("is") or {}).get("config") or {},
                "oos_sharpe": metric(oos, "sharpe"),
                "holdout_sharpe": metric(hold, "sharpe"),
                "source": path.parent.parent.name if path.parent.parent != EXPERIMENTS else path.parent.name,
                "existing_debate": debate or None,
            }
            sources[candidates[key]["source"]] += 1

    rows = list(candidates.values())
    with (OUT / "candidates.jsonl").open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    stats = {
        "n_candidates": len(rows),
        "sources": dict(sources.most_common(20)),
        "skipped": dict(skipped),
        "oos_positive_share": sum(row["oos_sharpe"] > 0 for row in rows) / max(1, len(rows)),
        "holdout_positive_share": sum(row["holdout_sharpe"] > 0 for row in rows) / max(1, len(rows)),
    }
    (OUT / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=2)[:2000])


if __name__ == "__main__":
    main()
