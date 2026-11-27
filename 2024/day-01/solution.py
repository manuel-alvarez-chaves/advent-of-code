"""Advent of Code 2024 - Day 1: https://adventofcode.com/2024/day/1

Run:   uv run day-01/solution.py
Test:  uv run pytest day-01
"""

from pathlib import Path

import numpy as np

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
3   4
4   3
2   5
1   3
3   9
3   3
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 11, 31
ANSWER_1, ANSWER_2 = 1660292, 22776016


def parse(text: str) -> tuple[np.ndarray, np.ndarray]:
    text = np.array([line.split() for line in text.strip().splitlines()], dtype=int)
    locations_1, locations_2 = np.hsplit(text, 2)
    return np.sort(locations_1.flatten()), np.sort(locations_2.flatten())


def part1(data) -> int:
    locations_1, locations_2 = data
    distances = np.abs(locations_1 - locations_2)
    return int(np.sum(np.abs(distances)))


def part2(data) -> int:
    locations_1, locations_2 = data
    u, c = np.unique(locations_2, return_counts=True)
    unique_counts = dict(zip(u, c))
    score = [i * unique_counts.get(i, 0) for i in locations_1]
    return int(np.sum(score))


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
