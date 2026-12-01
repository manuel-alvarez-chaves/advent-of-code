"""Advent of Code 2026 - Day 1: https://adventofcode.com/2026/day/1

Run:   uv run day-01/solution.py
Test:  uv run pytest day-01
"""

from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 186276, 193050
ANSWER_1, ANSWER_2 = 11420235, 54025476


def parse(text: str):
    data = text.strip().splitlines()
    counts = {}
    for item in data:
        counts[item] = counts.get(item, 0) + 1
    return counts


def part1(data) -> int:
    counts = sorted(data.items(), key=lambda x: x[1], reverse=True)
    product = 1
    for idx, (item, count) in enumerate(counts):
        product *= int(item)
        if idx >= 2:
            break
    return product


def part2(data) -> int:
    counts = sorted(data.items(), key=lambda x: x[1])
    product = 1
    for idx, (item, count) in enumerate(counts):
        product *= int(item)
        if idx >= 2:
            break
    return product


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
    print(f"Part 1: {part1(data.copy())}")
    print(f"Part 2: {part2(data.copy())}")
