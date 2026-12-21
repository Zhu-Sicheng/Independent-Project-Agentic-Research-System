"""Keep promising development results in the active factor library."""

from __future__ import annotations

from pathlib import Path

from research.library import PROJECT_METRICS, FactorLibrary, finite, make_card, promising


def write_feedback(memory_db: Path, records: list[dict], run_id: str, research_end: str, *, ideas=None, emit=None) -> int:
    cards = []
    for record in records:
        if not promising(record):
            continue
        idea = (ideas or {}).get(record.get("idea_id"), {})
        evaluation = record["is"]
        metrics = evaluation["metrics"]
        formula = record.get("selected_expression") or record["expression"]
        flags = (record.get("stability_is") or {}).get("flags") or []
        card = make_card({
            "title": (record.get("hypothesis") or formula)[:240],
            "description": idea.get("mechanism") or record.get("reasoning") or formula,
            "family": record["family"],
            "dataset_id": record["dataset_id"],
            "expression": formula,
            "scope": {"universe": record["portfolio"], "start": record.get("sample_start"),
                      "end": research_end, "evaluation": "development",
                      "cost_bps": (evaluation.get("settings") or {}).get("cost_bps")},
            "metrics": [{"name": key, "value": metrics[key]} for key in PROJECT_METRICS if finite(metrics.get(key))],
        }, "project", source={
            "run_id": run_id, "expression_id": record["expression_id"], "round": record["round"],
            "raw_expression": record["expression"], "idea_fingerprint": idea.get("fingerprint"),
            "parent_expression_id": record.get("parent_expression_id"), "decision": record["decision"],
            "flags": flags, "review": record.get("reasoning"),
        })
        cards.append(card)
    with FactorLibrary(memory_db) as library:
        results = library.add(cards)
    written = 0
    for card, result in zip(cards, results):
        if result["status"] not in {"added", "replaced"}:
            continue
        written += 1
        if emit:
            source = card["source"]
            emit("feedback_saved", record_id=result["card_id"], expression_id=source["expression_id"],
                 decision=source["decision"], metrics={item["name"]: item["value"] for item in card["metrics"]},
                 stability_flags=source["flags"])
    return written
