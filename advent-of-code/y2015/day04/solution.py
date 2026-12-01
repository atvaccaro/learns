import hashlib
from itertools import count


def mine(key: str, zeros: int) -> int:
    prefix = "0" * zeros
    return next(
        n for n in count(1) if hashlib.md5(f"{key}{n}".encode()).hexdigest().startswith(prefix)
    )


def part1(data: str) -> int:
    return mine(data.strip(), 5)


def part2(data: str) -> int:
    return mine(data.strip(), 6)
