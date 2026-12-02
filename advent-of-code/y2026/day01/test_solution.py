from types import ModuleType

EXAMPLE = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 186276


def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 193050
