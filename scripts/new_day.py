# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Scaffold an Advent of Code day and download its input.

Usage (from the repo root):
    uv run scripts/new_day.py 2025 1
    uv run scripts/new_day.py 2025 1 --no-fetch

Creates <year>/day-<dd>/solution.py from scripts/template.py (never overwrites)
and downloads input.txt once, using AOC_SESSION from the repo's .env file.
"""

import argparse
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = Path(__file__).resolve().parent / "template.py"
DEFAULT_USER_AGENT = "personal advent-of-code input fetcher (python urllib)"
UNLOCK_TZ = timezone(timedelta(hours=-5))  # puzzles unlock at midnight EST


def load_env(path: Path) -> dict[str, str]:
    """Minimal .env reader: KEY=value lines, '#' comments, optional quotes."""
    env: dict[str, str] = {}
    if not path.exists():
        return env
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        env[key.strip()] = value.strip().strip("'\"")
    return env


def scaffold(year: int, day: int, day_dir: Path) -> None:
    solution = day_dir / "solution.py"
    if solution.exists():
        print(f"exists, leaving alone: {solution.relative_to(ROOT)}")
        return
    day_dir.mkdir(parents=True, exist_ok=True)
    text = TEMPLATE.read_text()
    for key, value in {"__YEAR__": str(year), "__DD__": f"{day:02d}", "__DAY__": str(day)}.items():
        text = text.replace(key, value)
    solution.write_text(text)
    print(f"created: {solution.relative_to(ROOT)}")


def fetch_input(year: int, day: int, day_dir: Path) -> None:
    target = day_dir / "input.txt"
    if target.exists():
        print(f"exists, not re-downloading: {target.relative_to(ROOT)}")
        return

    unlock = datetime(year, 12, day, tzinfo=UNLOCK_TZ)
    if datetime.now(timezone.utc) < unlock:
        sys.exit(f"Day {day} unlocks at {unlock.astimezone():%Y-%m-%d %H:%M %Z}.")

    env = {**load_env(ROOT / ".env"), **os.environ}
    session = env.get("AOC_SESSION")
    if not session:
        sys.exit("AOC_SESSION missing: copy .env.example to .env and fill it in.")

    req = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={
            "Cookie": f"session={session}",
            "User-Agent": env.get("AOC_USER_AGENT") or DEFAULT_USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read()
    except urllib.error.HTTPError as e:
        hint = {
            400: "session cookie invalid or expired?",
            404: "puzzle not available (yet)?",
        }.get(e.code, "")
        sys.exit(f"HTTP {e.code} fetching input. {hint}")

    target.write_bytes(data)
    print(f"downloaded: {target.relative_to(ROOT)} ({len(data)} bytes)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)
    parser.add_argument("--no-fetch", action="store_true", help="skip input download")
    args = parser.parse_args()

    last_day = 12 if args.year >= 2025 else 25  # AoC went to 12 days in 2025
    if not 1 <= args.day <= last_day:
        parser.error(f"day must be 1-{last_day} for {args.year}")

    day_dir = ROOT / str(args.year) / f"day-{args.day:02d}"
    scaffold(args.year, args.day, day_dir)
    if not args.no_fetch:
        fetch_input(args.year, args.day, day_dir)


if __name__ == "__main__":
    main()
