# so the route is always "roygbv" repeating.
# If we start on red, it's always optimal to do red again for 6 dist.
# after we take v, as that's the furthest from r after at dist 5.
# Basically, starting at r, we go all r, then v, then b, then g, then y, then o
# We can thus simply count the letters, and first check if all letters have 1
# at least, as then we go 6*r + 5 + 6*(v-1) + 5 etc.
# Which btw is 6*r + 6*v + ... - 5
# which is just 6*len(program) - 5

# well that assert is false, we miss numbers.

from collections import defaultdict


def solve(lines: list[str]) -> int:
    program = lines[0]
    counts: dict[str, int] = defaultdict(lambda: 0)
    for i in program:
        counts[i] += 1

    # program order is roygbv
    total = 0
    the_order = ["r", "v", "b", "g", "y", "o"]
    for i in the_order:
        if counts[i] > 0:
            if i != "r":
                total -= 1
            total += counts[i] * 6
        else:
            # This should only happen if there is non-zero count afterwards
            after = the_order[the_order.index(i) :]
            for a in after:
                if counts[a] > 0:
                    total -= 1
                    break
    return total
