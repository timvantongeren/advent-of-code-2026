from day1 import part1, part2
from helpers import read_lines

PART1_EXAMPLE_ANSWER = 186276
PART2_EXAMPLE_ANSWER = None


def test_part1() -> None:
    assert part1.solve(read_lines(1, 1, "test")) == PART1_EXAMPLE_ANSWER


def test_part2() -> None:
    assert part2.solve(read_lines(1, 2, "test")) == PART2_EXAMPLE_ANSWER
