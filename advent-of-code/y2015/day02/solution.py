from math import prod


def dimensions(data: str) -> list[list[int]]:
    return [sorted(int(n) for n in line.split("x")) for line in data.split()]


def part1(data: str) -> int:
    return sum(3 * a * b + 2 * a * c + 2 * b * c for a, b, c in dimensions(data))


def part2(data: str) -> int:
    return sum(2 * a + 2 * b + prod((a, b, c)) for a, b, c in dimensions(data))
