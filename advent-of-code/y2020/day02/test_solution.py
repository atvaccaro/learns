from types import ModuleType

EXAMPLE = "1-3 a: abcde\n1-3 b: cdefg\n2-9 c: ccccccccc\n"


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 2


def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 1
