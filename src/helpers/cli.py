import argparse
import importlib

from helpers.inputs import ROOT, read_lines
from helpers.scaffold import scaffold_day


def new() -> None:
    """Entry point of ``uv run new <day>``: create the files for a day."""
    parser = argparse.ArgumentParser(description="Create the files for an Advent of Code day.")
    parser.add_argument("day", type=int)
    args = parser.parse_args()

    created = scaffold_day(args.day)
    for path in created:
        print(f"created {path.relative_to(ROOT).as_posix()}")
    if not created:
        print(f"day {args.day} already exists")


def solve() -> None:
    """Entry point of ``uv run solve <day> <part>``: print the answer for the real input."""
    parser = argparse.ArgumentParser(description="Solve a part on the real input.")
    parser.add_argument("day", type=int)
    parser.add_argument("part", type=int, choices=[1, 2])
    args = parser.parse_args()

    module = importlib.import_module(f"day{args.day}.part{args.part}")
    print(module.solve(read_lines(args.day, args.part, "real")))
