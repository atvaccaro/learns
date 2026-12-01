from types import ModuleType

EXAMPLE = "123 -> x\n456 -> b\nx AND b -> a\n"


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 72


def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 123 & 72
