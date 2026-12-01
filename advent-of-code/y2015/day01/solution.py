STEPS = {"(": 1, ")": -1}


def part1(data: str) -> int:
    return sum(STEPS[c] for c in data.strip())


def part2(data: str) -> int:
    floor = 0
    for position, c in enumerate(data.strip(), start=1):
        floor += STEPS[c]
        if floor < 0:
            return position
    raise ValueError("never reaches the basement")
