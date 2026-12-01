"""Wire commands: `123 -> x`, `x AND y -> d`, `x LSHIFT 2 -> f`, `NOT x -> h`."""

import operator

GATES = {
    "AND": operator.and_,
    "OR": operator.or_,
    "LSHIFT": operator.lshift,
    "RSHIFT": operator.rshift,
}


def solve(data: str, overrides: dict[str, int]) -> dict[str, int]:
    wires = dict(overrides)

    def value(token: str) -> int:
        return int(token) if token.isdigit() else wires[token]

    instructions = data.splitlines()
    # Instructions whose inputs are not known yet are retried later.
    for instruction in instructions:
        *expression, _, target = instruction.split()
        if target in overrides:
            continue
        try:
            if len(expression) == 1:
                wires[target] = value(expression[0])
            elif len(expression) == 2:
                wires[target] = ~value(expression[1])
            else:
                left, gate, right = expression
                wires[target] = GATES[gate](value(left), value(right))
        except KeyError:
            instructions.append(instruction)
    return wires


def part1(data: str) -> int:
    return solve(data, {})["a"]


def part2(data: str) -> int:
    return solve(data, {"b": part1(data)})["a"]
