from types import ModuleType

EXAMPLE = "^>v<"


def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 3
