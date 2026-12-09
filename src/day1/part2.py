from collections import defaultdict


def solve(lines: list[str]) -> int:
    numbers = [int(line.strip()) for line in lines]
    count: dict[int, int] = defaultdict(lambda: 0)
    for n in numbers:
        count[n] += 1

    numbers_with_counts = [(k, v) for k, v in count.items()]
    sorted_numbers = sorted(numbers_with_counts, key=lambda x: x[1], reverse=True)
    largest_three = [x[0] for x in sorted_numbers[-3:]]
    return largest_three[0] * largest_three[1] * largest_three[2]
