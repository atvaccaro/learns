from pathlib import Path

import pytest
from typer.testing import CliRunner

from aoc import cli, client, runner


def test_day_dir_is_zero_padded(tmp_path: Path) -> None:
    assert runner.day_dir(2026, 1, tmp_path) == tmp_path / "y2026" / "day01"


def test_cached_input_skips_download(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def explode(year: int, day: int) -> str:
        raise AssertionError("should not download")

    monkeypatch.setattr(client, "download", explode)
    path = tmp_path / "input.txt"
    path.write_text("cached")
    assert client.fetch_input(2020, 1, path) is False


def test_download_is_cached(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(client, "download", lambda year, day: f"{year}-{day}\n")
    path = tmp_path / "day01" / "input.txt"
    assert client.fetch_input(2020, 1, path) is True
    assert path.read_text() == "2020-1\n"


def test_locked_puzzle_is_not_fetched(tmp_path: Path) -> None:
    with pytest.raises(client.FetchError, match="unlocks"):
        client.fetch_input(2999, 1, tmp_path / "input.txt")


def test_new_then_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner.day_dir, "__defaults__", (tmp_path,))
    monkeypatch.setattr(client, "download", lambda year, day: "abc\n")
    cli_runner = CliRunner()
    assert cli_runner.invoke(cli.app, ["new", "2020", "3"]).exit_code == 0
    result = cli_runner.invoke(cli.app, ["run", "2020", "3"])
    assert result.exit_code == 0
    assert "part 1: not implemented" in result.output


def test_year_without_day_is_rejected() -> None:
    assert CliRunner().invoke(cli.app, ["run", "2020"]).exit_code == 1
