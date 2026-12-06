"""Frozen-candidate reviewer A/B worker.

Re-judges the same expression twice: control (reviewer sees only in-sample
evidence) vs treatment (reviewer additionally sees the debater's challenge).
The candidates, their hypotheses and their in-sample/display evidence are frozen,
so the only difference between the two accepted pools is the debater.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
POOL = REPO / ".git" / "frozen_pool"
RESULTS = POOL / "results"
SHARD_TAG = "{shard:02d}-of-{shards:02d}"


def output_path(shard: int, shards: int) -> Path:
    return RESULTS / f"shard-{shard:02d}-of-{shards:02d}.jsonl"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shard", type=int, default=0)
    parser.add_argument("--shards", type=int, default=1)
    parser.add_argument("--max-evals", type=int, default=8)
    parser.add_argument("--limit", type=int, default=0)
    args = parser.parse_args()

    from factorlab.agent4.isolation import IS_END_DEFAULT, split_is_panel
    from factorlab.agents.critic import CriticAgent
    from factorlab.agents.llm import build_client
    from factorlab.config import LLMSettings, load_dotenv
    from factorlab.data import load_processed
    from factorlab.debater import DebaterAgent
    from factorlab.expr.spec import FactorSpec

    load_dotenv()
    RESULTS.mkdir(parents=True, exist_ok=True)
    out_path = output_path(args.shard, args.shards)
    done = set()
    if out_path.exists():
        for line in out_path.read_text(encoding="utf-8").splitlines():
            try:
                done.add(json.loads(line)["expression"])
            except (json.JSONDecodeError, KeyError):
                continue

    pool_file = POOL / "sampled.jsonl"
    if not pool_file.exists():
        pool_file = POOL / "candidates.jsonl"
    rows = []
    with pool_file.open(encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                rows.append(json.loads(line))
    shard_rows = [row for index, row in enumerate(rows) if index % args.shards == args.shard]
    if args.limit:
        shard_rows = shard_rows[: args.limit]
    shard_rows = [row for row in shard_rows if row["expression"] not in done]
    print(
        f"shard {args.shard}/{args.shards}: {len(shard_rows)} candidates, "
        f"{len(done)} already done",
        flush=True,
    )

    panel = split_is_panel(load_processed(REPO / "data" / "processed" / "panel"), IS_END_DEFAULT)

    class FrozenGridResult:
        """GridResult stand-in built from the frozen evaluation evidence."""

        def __init__(self, summary: dict):
            self._summary = summary

        def summary(self) -> dict:
            return self._summary

    def frozen_summary(row: dict) -> dict:
        best = dict(row.get("is_config") or {})
        for key, value in (row.get("is_metrics") or {}).items():
            if value is not None:
                best[key] = value
        return {
            "best": best,
            "n_evals": 8,
            "objective": "sharpe",
            "selection": "best in-sample Sharpe (frozen evidence)",
        }
    client = build_client(LLMSettings.from_env())
    critic = CriticAgent(client)
    debater = DebaterAgent(
        client,
        evidence_level="field",
        field_cards_dir=REPO / "experiments" / "field_cards",
    )
    print(f"llm available: {client.available} | panel: {panel.shape}", flush=True)

    started = time.time()
    handle = out_path.open("a", encoding="utf-8")
    written = 0
    for index, row in enumerate(shard_rows):
        expression = row["expression"]
        hypothesis = row["hypothesis"]
        record = {
            "expression": expression,
            "source": row.get("source"),
            "is_sharpe": row.get("is_sharpe"),
            "oos_sharpe": row.get("oos_sharpe"),
            "holdout_sharpe": row.get("holdout_sharpe"),
            "control_decision": None,
            "treatment_decision": None,
            "debate_verdict": None,
            "debate_severity": None,
            "error": None,
        }
        try:
            from concurrent.futures import ThreadPoolExecutor

            spec = FactorSpec(kind="expression", expression=expression)
            summary = frozen_summary(row)
            grid_result = FrozenGridResult(summary)
            record["review_sharpe"] = (summary.get("best") or {}).get("sharpe")
            executor = ThreadPoolExecutor(max_workers=2)
            control_future = executor.submit(
                critic.review, hypothesis, spec, grid_result, [], panel,
                1, None, None,
            )
            debate = debater.debate(
                hypothesis,
                {"title": hypothesis.get("name"), "family": hypothesis.get("family")},
                expression,
                prior_records=[],
            )
            record["debate_verdict"] = debate.get("verdict")
            record["debate_severity"] = debate.get("severity")
            control = control_future.result()
            treatment = critic.review(
                hypothesis, spec, grid_result, [], panel,
                max_rounds=1, stability=None, extra={"debate": debate},
            )
            executor.shutdown(wait=True)
            record["control_decision"] = control.get("decision")
            record["treatment_decision"] = treatment.get("decision")
            record["control_reason"] = str(control.get("reasoning") or "")[:300]
            record["treatment_reason"] = str(treatment.get("reasoning") or "")[:300]
            record["control_source"] = control.get("source")
            record["treatment_source"] = treatment.get("source")
        except Exception as exc:  # keep the shard alive; record the failure
            record["error"] = f"{type(exc).__name__}: {exc}"
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
        handle.flush()
        written += 1
        if written % 20 == 0:
            elapsed = (time.time() - started) / 60.0
            rate = written / max(elapsed, 1e-6)
            print(
                f"shard {args.shard}: {index + 1}/{len(shard_rows)} done, "
                f"{rate:.1f}/min, {elapsed:.1f} min elapsed",
                flush=True,
            )
    handle.close()
    print(f"shard {args.shard}: finished {written} candidates", flush=True)


if __name__ == "__main__":
    main()
