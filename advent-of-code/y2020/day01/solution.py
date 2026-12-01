from itertools import combinations
from math import prod


def solve(data: str, size: int) -> int:
    numbers = [int(n) for n in data.split()]
    return next(prod(group) for group in combinations(numbers, size) if sum(group) == 2020)


def part1(data: str) -> int:
    return solve(data, 2)


def part2(data: str) -> int:
    return solve(data, 3)
