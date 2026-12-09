from pathlib import Path

from helpers.inputs import ROOT, input_path

PARTS = (1, 2)

SOLUTION_TEMPLATE = """def solve(lines: list[str]) -> int:
    raise NotImplementedError
"""

TEST_TEMPLATE = """from day{day} import part1, part2
from helpers import read_lines

PART1_EXAMPLE_ANSWER = None
PART2_EXAMPLE_ANSWER = None


def test_part1() -> None:
    assert part1.solve(read_lines({day}, 1, "test")) == PART1_EXAMPLE_ANSWER


def test_part2() -> None:
    assert part2.solve(read_lines({day}, 2, "test")) == PART2_EXAMPLE_ANSWER
"""


def scaffold_day(day: int) -> list[Path]:
    """Create the solution, input and test files for a day, skipping files that exist.

    Args:
        day: Puzzle day.

    Returns:
        The paths of the files that were created.
    """
    package = ROOT / "src" / f"day{day}"
    files = {
        package / "__init__.py": "",
        **{package / f"part{part}.py": SOLUTION_TEMPLATE for part in PARTS},
        **{input_path(day, part, kind): "" for part in PARTS for kind in ("test", "real")},
        ROOT / "tests" / f"test_day{day}.py": TEST_TEMPLATE.format(day=day),
    }
    return [path for path, content in files.items() if _create(path, content)]


def _create(path: Path, content: str) -> bool:
    """Write ``content`` to ``path`` unless it exists. Returns whether the file was created."""
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    return True
