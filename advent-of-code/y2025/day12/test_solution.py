from types import ModuleType

import pytest

EXAMPLE = """\
"""


@pytest.mark.skip(reason="add the puzzle example")
def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 0


@pytest.mark.skip(reason="part 2 unlocks after part 1; add its example")
def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 0
