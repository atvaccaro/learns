from math import prod


def trees(data: str, down: int, right: int) -> int:
    grid = data.split()
    return sum(
        grid[row][step * right % len(grid[row])] == "#"
        for step, row in enumerate(range(0, len(grid), down))
    )


def part1(data: str) -> int:
    return trees(data, 1, 3)


def part2(data: str) -> int:
    return prod(trees(data, d, r) for d, r in [(1, 1), (1, 3), (1, 5), (1, 7), (2, 1)])
