"""Command-line interface for TaskVault."""

from __future__ import annotations

import argparse
from pathlib import Path

from .stats import completion_rate
from .storage import load


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="taskvault")
    parser.add_argument("--file", type=Path, default=Path("tasks.json"))
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("stats", help="Show completion statistics")

    args = parser.parse_args(argv)
    tasks = load(args.file)
    if args.command == "stats":
        rate = completion_rate(tasks)
        print(f"Completion rate: {rate:.0%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
