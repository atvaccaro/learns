"""aoc: fetch inputs and run solutions."""

from datetime import datetime
from pathlib import Path
from typing import Annotated, NoReturn, Optional

import typer

from aoc import client, runner

app = typer.Typer(no_args_is_help=True, help=__doc__)

TEMPLATE = '''def part1(data: str) -> int | str:
    raise NotImplementedError


def part2(data: str) -> int | str:
    raise NotImplementedError
'''

TEST_TEMPLATE = '''from types import ModuleType

import pytest

EXAMPLE = """\\
"""


@pytest.mark.skip(reason="add the puzzle example")
def test_part1(solution: ModuleType) -> None:
    assert solution.part1(EXAMPLE) == 0


@pytest.mark.skip(reason="part 2 unlocks after part 1; add its example")
def test_part2(solution: ModuleType) -> None:
    assert solution.part2(EXAMPLE) == 0
'''

Year = Annotated[Optional[int], typer.Argument(min=2015, help="Default: today.")]
Day = Annotated[Optional[int], typer.Argument(min=1, max=25, help="Default: today.")]


def fail(message: object) -> NoReturn:
    typer.secho(str(message), fg=typer.colors.RED, err=True)
    raise typer.Exit(1)


def resolve(year: int | None, day: int | None) -> tuple[int, int]:
    if year is not None and day is not None:
        return year, day
    if year is not None or day is not None:
        fail("Pass both YEAR and DAY, or neither.")
    today = datetime.now(client.EASTERN)
    if today.month != 12 or today.day > 25:
        fail("No puzzle today; pass YEAR and DAY.")
    return today.year, today.day


def ensure_input(year: int, day: int) -> Path:
    path = runner.day_dir(year, day) / "input.txt"
    try:
        if client.fetch_input(year, day, path):
            typer.echo(f"fetched {path.relative_to(runner.ROOT)}", err=True)
    except client.FetchError as error:
        fail(error)
    return path


@app.command()
def login(
    browser: Annotated[
        Optional[str],
        typer.Option(help="Read the cookie from chrome, firefox, safari, edge or brave."),
    ] = None,
) -> None:
    """Save your adventofcode.com session cookie."""
    try:
        token = (
            client.cookie_from_browser(browser)
            if browser
            else typer.prompt("session cookie", hide_input=True)
        )
        path = client.save_session(token)
    except client.FetchError as error:
        fail(error)
    typer.echo(f"saved {path}")


@app.command()
def fetch(year: Year = None, day: Day = None) -> None:
    """Download a puzzle input (cached; never downloads twice)."""
    ensure_input(*resolve(year, day))


@app.command()
def new(year: Year = None, day: Day = None) -> None:
    """Scaffold a Python solution and test, then fetch the input."""
    year, day = resolve(year, day)
    directory = runner.day_dir(year, day)
    directory.mkdir(parents=True, exist_ok=True)
    for name, content in [("solution.py", TEMPLATE), ("test_solution.py", TEST_TEMPLATE)]:
        path = directory / name
        if not path.exists():
            path.write_text(content)
            typer.echo(f"created {path.relative_to(runner.ROOT)}")
    ensure_input(year, day)


@app.command()
def run(
    year: Year = None,
    day: Day = None,
    part: Annotated[Optional[int], typer.Option(min=1, max=2, help="Python only.")] = None,
    example: Annotated[
        Optional[Path],
        typer.Option(exists=True, dir_okay=False, help="Use this input file. Python only."),
    ] = None,
) -> None:
    """Run a solution, fetching its input first if needed."""
    year, day = resolve(year, day)
    directory = runner.day_dir(year, day)
    if not directory.is_dir():
        fail(f"{directory} does not exist; try `aoc new {year} {day}`.")
    python = (directory / "solution.py").exists()
    if not python and (part or example):
        fail("--part and --example only work with solution.py.")
    input_path = example
    if input_path is None and runner.needs_input(directory):
        input_path = ensure_input(year, day)
    try:
        if python:
            assert input_path is not None
            runner.run_python(directory, input_path, [part] if part else [1, 2])
        else:
            runner.run_other(directory)
    except runner.RunError as error:
        fail(error)
