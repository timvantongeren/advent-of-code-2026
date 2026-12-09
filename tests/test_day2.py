import pytest

from day2 import part1, part2
from helpers import read_lines

PART2_EXAMPLE_ANSWER = None


def test_single_step():
    route = "roygbvro"
    robot_location = 0
    i = "o"
    ahead = route[robot_location:]
    next_location = ahead.index(i)
    assert next_location == 1
    assert route[next_location] == "o"
    assert next_location - robot_location == 1


@pytest.mark.parametrize(
    ("program", "answer"),
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_part1(program, answer) -> None:
    assert part1.travelled(read_lines(2, 1, "test")[0], program) == answer


@pytest.mark.parametrize(
    ("program", "answer"),
    [
        ("rybryb", 32),  # rrbbyy
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_part2(program, answer) -> None:
    assert part2.solve([program]) == answer
