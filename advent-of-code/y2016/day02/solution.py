MOVES = {"U": (-1, 0), "R": (0, 1), "D": (1, 0), "L": (0, -1)}

# "." marks a gap in the keypad
SQUARE = ["123", "456", "789"]
DIAMOND = ["..1..", ".234.", "56789", ".ABC.", "..D.."]


def code(data: str, keypad: list[str]) -> str:
    row = next(r for r, keys in enumerate(keypad) if "5" in keys)
    column = keypad[row].index("5")
    result = ""
    for line in data.split():
        for move in line:
            r, c = row + MOVES[move][0], column + MOVES[move][1]
            if 0 <= r < len(keypad) and 0 <= c < len(keypad[r]) and keypad[r][c] != ".":
                row, column = r, c
        result += keypad[row][column]
    return result


def part1(data: str) -> str:
    return code(data, SQUARE)


def part2(data: str) -> str:
    return code(data, DIAMOND)
