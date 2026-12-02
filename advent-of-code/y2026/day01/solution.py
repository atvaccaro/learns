import math
from collections import Counter


def part1(data: str) -> int | str:
    counter = Counter(int(line) for line in data.splitlines() if line.strip())
    return math.prod(tup[0] for tup in counter.most_common(3))


def part2(data: str) -> int | str:
    counter = Counter(int(line) for line in data.splitlines() if line.strip())
    return math.prod(list(reversed([tup[0] for tup in counter.most_common()]))[:3])
