import re


def passport_fields(data: str) -> list[list[str]]:
    return [re.findall(r"(\w+):\S+", block) for block in data.split("\n\n")]


def part1(data: str) -> int:
    raise NotImplementedError


def part2(data: str) -> int:
    raise NotImplementedError
