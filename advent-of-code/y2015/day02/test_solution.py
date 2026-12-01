from types import ModuleType

EXAMPLE = "2x3x4"


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 58


def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 34
