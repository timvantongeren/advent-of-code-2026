TREE = "#"


def solve(lines: list[str]) -> int:
    """
    A square is a combination of points such that each of the following is a tree:
        (a, b)
        (a, x)
        (y, b)
        (y, x)

    E.g. in the second example:
        (1, 0)
        (4, 0)
        (1, 3)
        (4, 3)

    If then for each starting point consider whether it is a tree, and for all x>b and y>a
    whether those and (y,x) is also a tree, we uniquely identify all of them.

    So that works for rectangles, but we're looking for squares.
    So we need equal length sides, or y-a == x-b

    """
    # No reason to consider the very last one, as we always need x and y larger
    max_a = len(lines) - 1
    max_y = max_a + 1
    max_b = len(lines[0]) - 1
    max_x = max_b + 1

    tree_count = 0
    for a in range(max_a):
        for b in range(max_b):
            char = lines[a][b]
            if char != TREE:
                continue
            for x in range(b + 1, max_x):
                if lines[a][x] != TREE:
                    continue
                for y in range(a + 1, max_y):
                    if lines[y][b] != TREE:
                        continue
                    is_square = (y - a) == (x - b)
                    tree_count += (lines[y][x] == TREE) and is_square
    return tree_count
