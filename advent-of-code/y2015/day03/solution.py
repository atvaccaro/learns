MOVES = {"<": (-1, 0), ">": (1, 0), "^": (0, 1), "v": (0, -1)}


def deliver(data: str, carriers: int) -> int:
    positions = [(0, 0)] * carriers
    houses = {(0, 0)}
    for i, move in enumerate(data.strip()):
        x, y = positions[i % carriers]
        dx, dy = MOVES[move]
        positions[i % carriers] = (x + dx, y + dy)
        houses.add(positions[i % carriers])
    return len(houses)


def part1(data: str) -> int:
    return deliver(data, 1)


def part2(data: str) -> int:
    return deliver(data, 2)
