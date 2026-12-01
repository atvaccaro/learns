import re


def policies(data: str) -> list[tuple[int, int, str, str]]:
    return [
        (int(a), int(b), letter, password)
        for a, b, letter, password in re.findall(r"(\d+)-(\d+) (\w): (\w+)", data)
    ]


def part1(data: str) -> int:
    return sum(low <= pw.count(letter) <= high for low, high, letter, pw in policies(data))


def part2(data: str) -> int:
    return sum((pw[i - 1], pw[j - 1]).count(letter) == 1 for i, j, letter, pw in policies(data))
