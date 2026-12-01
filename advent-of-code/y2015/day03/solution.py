MOVES = {"<": (-1, 0), ">": (1, 0), "^": (0, 1), "v": (0, -1)}


def part1(data: str) -> int:
    raise NotImplementedError


def part2(data: str) -> int:
    x, y = [0, 0], [0, 0]
    houses: set[tuple[int, int]] = set()
    for i, move in enumerate(data.strip()):
        x[i % 2] += MOVES[move][0]
        y[i % 2] += MOVES[move][1]
        houses.add((x[i % 2], y[i % 2]))
    return len(houses)
