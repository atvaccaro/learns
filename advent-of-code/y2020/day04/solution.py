import re
from collections.abc import Callable

REQUIRED = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"}
EYE_COLORS = {"amb", "blu", "brn", "gry", "grn", "hzl", "oth"}


def passports(data: str) -> list[dict[str, str]]:
    return [dict(re.findall(r"(\w+):(\S+)", block)) for block in data.split("\n\n")]


def in_range(value: str, low: int, high: int) -> bool:
    return value.isdigit() and low <= int(value) <= high


def height_ok(value: str) -> bool:
    match = re.fullmatch(r"(\d+)(cm|in)", value)
    if match is None:
        return False
    number, unit = match.groups()
    return in_range(number, 150, 193) if unit == "cm" else in_range(number, 59, 76)


CHECKS: dict[str, Callable[[str], bool]] = {
    "byr": lambda v: in_range(v, 1920, 2002),
    "iyr": lambda v: in_range(v, 2010, 2020),
    "eyr": lambda v: in_range(v, 2020, 2030),
    "hgt": height_ok,
    "hcl": lambda v: re.fullmatch(r"#[0-9a-f]{6}", v) is not None,
    "ecl": lambda v: v in EYE_COLORS,
    "pid": lambda v: re.fullmatch(r"\d{9}", v) is not None,
}


def part1(data: str) -> int:
    return sum(REQUIRED <= passport.keys() for passport in passports(data))


def part2(data: str) -> int:
    return sum(
        REQUIRED <= passport.keys() and all(CHECKS[k](passport[k]) for k in REQUIRED)
        for passport in passports(data)
    )
