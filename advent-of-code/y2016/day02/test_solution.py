from types import ModuleType

EXAMPLE = "ULL\nRRDDD\nLURDL\nUUUUD\n"


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == "1985"


def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == "5DB3"
