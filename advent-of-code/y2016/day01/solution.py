TURNS = {"L": -1, "R": 1}


def directions(data: str) -> list[tuple[int, int]]:
    """(turn, distance) pairs."""
    return [(TURNS[d[0]], int(d[1:])) for d in data.replace(" ", "").strip().split(",")]


def part1(data: str) -> int:
    location = [0, 0, 0, 0]  # N, E, S, W
    heading = 0
    for turn, distance in directions(data):
        heading = (heading + turn) % 4
        location[heading] += distance
    return abs(location[0] - location[2]) + abs(location[1] - location[3])


def part2(data: str) -> int:
    location = [0, 0]
    visited: set[tuple[int, ...]] = {(0, 0)}
    heading = 0
    for turn, distance in directions(data):
        heading = (heading + turn) % 4
        for _ in range(distance):
            location[heading % 2] += -1 if heading > 1 else 1
            if tuple(location) in visited:
                return abs(location[0]) + abs(location[1])
            visited.add(tuple(location))
    raise ValueError("no location visited twice")
