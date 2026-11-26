"""Advent of Code 2025 - Day 1: https://adventofcode.com/2025/day/1

Run:   uv run day-01/solution.py
Test:  uv run pytest day-01
"""

from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 3, 6
ANSWER_1, ANSWER_2 = 1066, 6223


def parse(text: str) -> list[tuple[str, int]]:
    return [(line[0], int(line[1:])) for line in text.strip().splitlines()]


def part1(data) -> int:
    counter = 0
    position = 50
    for direction, steps in data:
        position += steps if direction == "R" else -steps
        _, position = divmod(position, 100)
        if position == 0:
            counter += 1
    return counter


def part2(data) -> int:
    counter = 0
    position = 50
    for direction, steps in data:
        for _ in range(steps):
            position += 1 if direction == "R" else -1
            _, position = divmod(position, 100)
            if position == 0:
                counter += 1
    return counter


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
