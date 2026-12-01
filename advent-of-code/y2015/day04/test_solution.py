from types import ModuleType

EXAMPLE = "abcdef"


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 609043
