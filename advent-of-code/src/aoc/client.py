"""Download and cache puzzle inputs."""

import importlib
import os
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Puzzles unlock at midnight US Eastern; December is always UTC-5.
EASTERN = timezone(timedelta(hours=-5))
SESSION_FILE = Path.home() / ".config" / "aoc" / "session"


class FetchError(Exception):
    pass


def session_token() -> str:
    token = os.environ.get("AOC_SESSION", "").strip()
    if not token and SESSION_FILE.exists():
        token = SESSION_FILE.read_text().strip()
    if not token:
        raise FetchError(
            f"No session token. Set AOC_SESSION or write it to {SESSION_FILE} "
            "(the 'session' cookie from adventofcode.com)."
        )
    return token


def save_session(token: str) -> Path:
    token = token.strip()
    if not token:
        raise FetchError("Empty session token.")
    SESSION_FILE.parent.mkdir(parents=True, exist_ok=True)
    SESSION_FILE.touch(mode=0o600)
    SESSION_FILE.chmod(0o600)
    SESSION_FILE.write_text(token)
    return SESSION_FILE


def cookie_from_browser(browser: str) -> str:
    """Read the adventofcode.com session cookie from a local browser profile."""
    try:
        browser_cookie3 = importlib.import_module("browser_cookie3")
    except ImportError as error:
        raise FetchError(
            "Reading browser cookies needs an extra package. Run: "
            f"uv run --with browser-cookie3 aoc login --browser {browser}"
        ) from error
    loader = getattr(browser_cookie3, browser, None)
    if loader is None:
        raise FetchError(
            f"Unsupported browser {browser!r}; try chrome, firefox, safari, edge or brave."
        )
    try:
        jar = loader(domain_name="adventofcode.com")
    except Exception as error:  # the library raises assorted errors per browser
        raise FetchError(f"Could not read {browser} cookies: {error}") from error
    for cookie in jar:
        if cookie.name == "session" and cookie.value:
            return str(cookie.value)
    raise FetchError(f"No adventofcode.com session cookie in {browser}; log in there first.")


def download(year: int, day: int) -> str:
    request = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={"User-Agent": os.environ.get("AOC_USER_AGENT", "aoc-runner")},
    )
    # Unredirected, so the cookie is never forwarded to another host.
    request.add_unredirected_header("Cookie", f"session={session_token()}")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body: bytes = response.read()
    except urllib.error.HTTPError as error:
        raise FetchError(
            f"HTTP {error.code} for {year} day {day}. A 400 or 500 usually means "
            "the session token is bad or expired."
        ) from error
    except urllib.error.URLError as error:
        raise FetchError(f"Could not reach adventofcode.com: {error.reason}") from error
    return body.decode()


def fetch_input(year: int, day: int, path: Path) -> bool:
    """Write the input to path unless it is already there. True if downloaded."""
    if path.exists():
        return False
    unlock = datetime(year, 12, day, tzinfo=EASTERN)
    if datetime.now(EASTERN) < unlock:
        raise FetchError(f"{year} day {day} unlocks at {unlock:%Y-%m-%d %H:%M %z}.")
    text = download(year, day)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return True
