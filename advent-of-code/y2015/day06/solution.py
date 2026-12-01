from collections.abc import Callable


def apply(data: str, actions: dict[str, Callable[[int], int]]) -> int:
    lights = [[0] * 1000 for _ in range(1000)]
    for line in data.splitlines():
        words = line.replace(",", " ").split()
        # "toggle x1 y1 through x2 y2" or "turn on|off x1 y1 through x2 y2"
        action = actions[words[0] if words[0] == "toggle" else words[1]]
        x1, y1, x2, y2 = (int(words[i]) for i in (-5, -4, -2, -1))
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                lights[x][y] = action(lights[x][y])
    return sum(map(sum, lights))


def part1(data: str) -> int:
    return apply(data, {"on": lambda _: 1, "off": lambda _: 0, "toggle": lambda v: 1 - v})


def part2(data: str) -> int:
    return apply(
        data, {"on": lambda v: v + 1, "off": lambda v: max(v - 1, 0), "toggle": lambda v: v + 2}
    )
