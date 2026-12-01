# Agent guide: advent-of-code

## What Advent of Code is

[Advent of Code](https://adventofcode.com) (AoC) is an annual set of programming puzzles
released once a day from December 1 to December 25 (the number of days can vary by year).

- A new puzzle unlocks at midnight US Eastern. Each day has two parts, and part 2 only
  appears after part 1 is answered correctly.
- Every user gets their own puzzle input, a text file that is the same for the whole day.
  The answer is a number or short string typed into the website. There is no code
  submission.
- Puzzles come with small examples in the puzzle text. Solutions are checked against these
  examples, then run on the real input.
- The author asks that puzzle text and personal inputs not be redistributed. That is why
  `input.txt` files are gitignored here.

This directory holds one person's personal solutions, for fun and practice.

## Scope: the harness only

Agents work on the harness: the `aoc` CLI, scaffolding, tests setup, mypy, CI and project
configuration. The puzzles and the solutions are the user's.

- Do not explain, review, correct or hint at any puzzle: the approach, the logic, the
  algorithm, or what an answer should be. Do not point out logic bugs in a solution.
  Only discuss a puzzle if the user explicitly asks.
- Do not write or complete a `partN` function unless asked. Scaffolding is fine.
- If a solution fails to run or its tests error, report the command and its output. Do not
  review or rewrite its logic.
- Never submit answers to adventofcode.com.
- Never read, print or commit `input.txt`, and never read, print or commit the session cookie
  (`~/.config/aoc/session`, or the `AOC_SESSION` variable).

## Layout

```
advent-of-code/
  src/aoc/          CLI: cli.py (typer commands), client.py (fetch + session), runner.py
  tests/            tests for the CLI itself
  conftest.py       `solution` fixture: loads the solution.py next to a test file
  y<year>/day<NN>/  one folder per puzzle, e.g. y2026/day01
    solution.py     part1(data: str) and part2(data: str), returning int or str
    test_solution.py  pytest tests that use only the puzzle's examples
    input.txt       the real input; gitignored, fetched by the CLI
```

- Year folders are `y2015`, not `2015`, because mypy cannot handle folder names that start
  with a digit.
- Older years (2015, 2016, 2019, 2020) include days in other languages: Rust (`Cargo.toml`,
  `src/main.rs`), Go, Elixir and Nim. They read `input.txt` from their own folder and are
  run with their own toolchain. New days use Python.

## Commands

Run from `advent-of-code/` with [uv](https://docs.astral.sh/uv/). Year and day default to
today's puzzle during December.

```sh
uv run aoc login                  # save the session cookie (see the README)
uv run aoc new                    # scaffold solution.py and test_solution.py, fetch input
uv run aoc run                    # run both parts and print answers with timing
uv run aoc run 2020 1 --part 2    # a specific day and part
uv run aoc run --example FILE     # run against a sample file instead of input.txt
uv run aoc fetch 2016 3           # download an input (cached, never downloaded twice)
uv run pytest                     # tests
uv run ruff check                 # lint and import sorting
uv run ruff format                # format
uv run mypy                       # strict type checks; CI runs all of these and pytest
```

## Conventions

- Python 3.10+, fully typed (mypy is strict), formatted and linted with ruff (line length 100).
  Pre-commit hooks run ruff and mypy; never bypass them with `--no-verify`.
- Solutions take the raw input text as a string and do no file I/O of their own.
- Tests use the puzzle's examples only, never real inputs. Unfinished parts use
  `NotImplementedError`, and the runner reports them as "not implemented".
- Keep the harness simple: standard library first, no new dependencies.
