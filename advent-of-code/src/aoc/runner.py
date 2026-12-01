"""Locate a day's solution and run it."""

import importlib.util
import shutil
import subprocess
import time
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[2]

# marker file -> command, run from inside the day directory
COMMANDS = {
    "Cargo.toml": ["cargo", "run", "--release", "--quiet"],
    "main.go": ["go", "run", "main.go"],
    "main.nim": ["nim", "c", "-r", "--hints:off", "main.nim"],
    "main.exs": ["elixir", "main.exs"],
}
SOURCES = ["src/main.rs", "main.go", "main.nim", "main.exs"]


class RunError(Exception):
    pass


def day_dir(year: int, day: int, root: Path = ROOT) -> Path:
    return root / f"y{year}" / f"day{day:02d}"


def needs_input(directory: Path) -> bool:
    """Python solutions take input as an argument; others open input.txt."""
    if (directory / "solution.py").exists():
        return True
    return any(
        "input.txt" in (directory / source).read_text()
        for source in SOURCES
        if (directory / source).exists()
    )


def load_solution(directory: Path) -> ModuleType:
    path = directory / "solution.py"
    name = f"aoc_{directory.parent.name}_{directory.name}"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None or not path.exists():
        raise RunError(f"No solution.py in {directory}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_python(directory: Path, input_path: Path, parts: list[int]) -> None:
    module = load_solution(directory)
    data = input_path.read_text()
    for part in parts:
        start = time.perf_counter()
        try:
            answer = getattr(module, f"part{part}")(data)
        except NotImplementedError:
            print(f"part {part}: not implemented")
            continue
        elapsed = time.perf_counter() - start
        print(f"part {part}: {answer}  ({elapsed:.3f}s)")


def run_other(directory: Path) -> None:
    for marker, command in COMMANDS.items():
        if not (directory / marker).exists():
            continue
        if shutil.which(command[0]) is None:
            raise RunError(f"{command[0]} is not installed")
        result = subprocess.run(command, cwd=directory)
        if result.returncode != 0:
            raise RunError(f"{command[0]} exited with {result.returncode}")
        return
    raise RunError(f"Nothing runnable in {directory}")
