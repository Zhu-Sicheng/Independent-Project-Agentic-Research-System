"""Import evaluator feedback into the append-only research database."""

import argparse
from pathlib import Path

from agent1.core import read_json
from research.memory import ResearchMemory


def main():
    parser = argparse.ArgumentParser(description="Import external Agent 4/5 feedback. Final-test records are stored but never retrieved for research.")
    parser.add_argument("--database", default="research_database/research.sqlite3")
    parser.add_argument("--feedback", type=Path, required=True)
    args = parser.parse_args()
    memory = ResearchMemory(args.database)
    try:
        print(memory.import_feedback(read_json(args.feedback), args.feedback))
    except (ValueError, OSError) as error:
        parser.exit(1, f"Feedback import error: {error}\n")
    finally:
        memory.close()


if __name__ == "__main__":
    main()
