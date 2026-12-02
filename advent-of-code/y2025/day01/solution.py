def part1(data: str) -> int | str:
    directions = [s for s in data.splitlines() if s]
    heading = 50
    zeroes = 0
    for direction in directions:
        lr, n = direction[0], int(direction[1:])
        n = -n if lr == "L" else n
        heading = (heading + n) % 100
        if heading == 0:
            zeroes += 1
        print(direction, lr, n, heading, zeroes)
    return zeroes


def part2(data: str) -> int | str:
    directions = [s for s in data.splitlines() if s]
    heading = 50
    zeroes = 0
    for direction in directions:
        lr, n = direction[0], int(direction[1:])
        for _ in range(n):
            heading = (heading + (-1 if lr == "L" else 1)) % 100
            if heading == 0:
                zeroes += 1
                print("\t", direction, heading, zeroes)
        print(direction, heading, zeroes)
    return zeroes
