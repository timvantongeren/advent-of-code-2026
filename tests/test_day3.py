import pytest

from day3 import part1, part2
from helpers import read_lines, read_named_lines

PART2_EXAMPLE_ANSWER = None


@pytest.mark.parametrize(
    ("filename", "answer"),
    [
        ("test_map_1.txt", 1),
        ("test_map_2.txt", 1),
        ("test_map_3.txt", 1),
        ("test_map_4.txt", 1),
        ("test_map_5.txt", 2),
        ("test_map_6.txt", 2),
        ("test_map_7.txt", 2),
        ("test_map_8.txt", 2),
        ("test_map_9.txt", 5),
        ("test_map_10.txt", 30),
    ],
)
def test_part1_maps(filename: str, answer: int) -> None:
    assert part1.solve(read_named_lines(3, 1, filename)) == answer


def test_part2() -> None:
    assert part2.solve(read_lines(3, 2, "test")) == PART2_EXAMPLE_ANSWER
