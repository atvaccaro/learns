# advent-of-code

Solutions for https://adventofcode.com/, laid out as `y<year>/day<NN>/`.

## Setup

Requires [uv](https://docs.astral.sh/uv/). Run `uv run aoc login` (paste the `session` cookie from adventofcode.com,
or `uv run --with browser-cookie3 aoc login --browser chrome` to read it from your browser). Or export `AOC_SESSION`.

Puzzle inputs are gitignored: AoC asks that they not be published.

## Usage

Run from this directory. `YEAR DAY` default to today's puzzle during December.

```sh
uv run aoc new            # scaffold solution.py and test, fetch input
uv run aoc run            # run both parts
uv run aoc run 2020 1 --part 2
uv run aoc run --example sample.txt
uv run aoc fetch 2016 3
```

Python days define `part1(data)` and `part2(data)`. Rust, Go, Nim and Elixir days are run
with their own toolchain and read `input.txt` themselves.

Set `AOC_USER_AGENT` to identify yourself to AoC.

## Checks

```sh
uv run ruff check            # lint + import sorting
uv run ruff format --check   # formatting (drop --check to apply)
uv run mypy
uv run pytest
```

Install the git hooks once per clone (ruff and mypy run on commits that touch this directory):

```sh
uv run pre-commit install
```
