from types import ModuleType

EXAMPLE = "1721\n979\n366\n299\n675\n1456\n"


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 514579


def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 241861950
