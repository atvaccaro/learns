from types import ModuleType

EXAMPLE = """
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
"""


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 3


def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 6
