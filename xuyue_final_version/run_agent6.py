"""Run iterative research with Agents 1–6 from the command line."""

import argparse
from pathlib import Path

from agent1.core import read_json
from agent6.pipeline import PipelineOptions, run_pipeline


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, help="JSON overrides for the pipeline settings")
    parser.add_argument("--objective")
    parser.add_argument("--mode", choices=["offline", "llm"])
    parser.add_argument("--max-rounds", type=int)
    parser.add_argument("--max-symbols", type=int, help="0 uses all files in each dataset")
    args = parser.parse_args()
    try:
        values = read_json(args.config) if args.config else {}
        overrides = {key: val for key, val in vars(args).items() if key != "config" and val is not None}
        options = PipelineOptions.from_dict({**values, **overrides})
    except (OSError, TypeError, ValueError) as error:
        parser.error(str(error))
    run = run_pipeline(options)
    print(f"Status: {run.state['status']} | {run.state.get('stop_reason', '')}")
    print(f"Outputs: {run.root}")
    return 0 if run.state["status"] == "completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
