from types import ModuleType


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(">") == 2
    assert solution.part1("^>v<") == 4
    assert solution.part1("^v^v^v^v^v") == 2


def test_part2(solution: ModuleType) -> None:
    assert solution.part2("^v") == 3
    assert solution.part2("^>v<") == 3
    assert solution.part2("^v^v^v^v^v") == 11
