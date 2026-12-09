from pathlib import Path
from typing import Literal

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"

type InputKind = Literal["test", "real"]


def input_path(day: int, part: int, kind: InputKind) -> Path:
    """Return the path of a puzzle input, e.g. ``data/day1/part2/test.txt``.

    Args:
        day: Puzzle day.
        part: Puzzle part, 1 or 2.
        kind: ``test`` for the example input, ``real`` for the personal input.

    Returns:
        The path, whether or not the file exists.
    """
    return DATA_DIR / f"day{day}" / f"part{part}" / f"{kind}.txt"


def read_lines(day: int, part: int, kind: InputKind) -> list[str]:
    """Read a puzzle input as lines without trailing newlines.

    Args:
        day: Puzzle day.
        part: Puzzle part, 1 or 2.
        kind: ``test`` for the example input, ``real`` for the personal input.

    Returns:
        The lines of the input file.

    Raises:
        FileNotFoundError: If the input file does not exist.
        ValueError: If the input file is empty, which means the input was not pasted yet.
    """
    path = input_path(day, part, kind)
    lines = path.read_text().splitlines()
    if not lines:
        raise ValueError(f"{path.relative_to(ROOT)} is empty, paste the puzzle input in it")
    return lines
