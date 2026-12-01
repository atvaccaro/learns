from types import ModuleType

EXAMPLE = "R8, R4, R4, R8"


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 8


def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 4
