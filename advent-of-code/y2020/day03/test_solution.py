from types import ModuleType

EXAMPLE = """\
..##.......
#...#...#..
.#....#..#.
..#.#...#.#
.#...##..#.
..#.##.....
.#.#.#....#
.#........#
#.##...#...
#...##....#
.#..#...#.#
"""


def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 7


def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 336
