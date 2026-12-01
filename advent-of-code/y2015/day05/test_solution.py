from types import ModuleType

EXAMPLE = "ugknbfddgicrmopn aaa jchzalrnumimnmhp"


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 2
