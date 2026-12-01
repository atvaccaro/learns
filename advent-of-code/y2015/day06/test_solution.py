from types import ModuleType

EXAMPLE = "turn on 0,0 through 999,999\ntoggle 0,0 through 999,0\n"


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 999000


def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 1002000
