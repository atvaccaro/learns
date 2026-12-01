from types import ModuleType

EXAMPLE = "ugknbfddgicrmopn aaa jchzalrnumimnmhp"


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 2


def test_part2(solution: ModuleType) -> None:
    words = "qjhvhtzxzqqjkmpb xxyxx uurcxstgmygtbstg ieodomkazucvgmuy"
    assert solution.part2(words) == 2
