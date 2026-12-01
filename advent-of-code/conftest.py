from pathlib import Path
from types import ModuleType

import pytest

from aoc.runner import load_solution


@pytest.fixture
def solution(request: pytest.FixtureRequest) -> ModuleType:
    """The solution.py next to the requesting test file."""
    return load_solution(Path(request.path).parent)
