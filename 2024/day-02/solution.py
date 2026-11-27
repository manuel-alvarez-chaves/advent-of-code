"""Advent of Code 2024 - Day 2: https://adventofcode.com/2024/day/2

Run:   uv run day-02/solution.py
Test:  uv run pytest day-02
"""

from pathlib import Path

import numpy as np

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 2, 4
ANSWER_1, ANSWER_2 = 379, 430


def analyze_report(report: np.array) -> bool:
    report = report.flatten()
    diff = np.diff(report)
    # Check if report increases or decreases
    if not (np.all(diff < 0) or np.all(diff > 0)):
        return False

    # Check if the levels differ by at least 1 and less than 4
    diff = np.abs(diff)
    if not (np.all(diff <= 3) and np.all(diff >= 1)):
        return False

    return True


def parse(text: str) -> list[np.ndarray]:
    return [
        np.array([int(i) for i in row.split()], dtype=int)
        for row in text.strip().splitlines()
    ]


def part1(data) -> int:
    count = 0
    for row in data:
        if analyze_report(row):
            count += 1
    return count


def part2(data) -> int:
    count = 0
    for row in data:
        if analyze_report(row):
            count += 1
            continue
        for idx in range(len(row)):
            new_row = np.delete(row, idx)
            if analyze_report(new_row):
                count += 1
                break
    return count


# --- Tests -------------------------------------------------------------------


def _check(expected, fn, source: str | Path):
    import pytest

    if expected is None:
        pytest.skip("expected answer not filled in yet")
    if isinstance(source, Path):
        if not source.exists():
            pytest.skip(f"{source.name} not downloaded")
        source = source.read_text()
    assert fn(parse(source)) == expected


def test_part1_example():
    _check(EXAMPLE_1, part1, EXAMPLE)


def test_part2_example():
    _check(EXAMPLE_2, part2, EXAMPLE)


def test_part1_input():
    _check(ANSWER_1, part1, INPUT)


def test_part2_input():
    _check(ANSWER_2, part2, INPUT)


if __name__ == "__main__":
    data = parse(INPUT.read_text())
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
