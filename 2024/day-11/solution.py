"""Advent of Code 2024 - Day 11: https://adventofcode.com/2024/day/11

Run:   uv run day-11/solution.py
Test:  uv run pytest day-11
"""

from functools import cache
from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
125 17
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 55312, None
ANSWER_1, ANSWER_2 = 220722, 261952051690787


@cache
def count_stones(stone: int, num_blinks: int):
    if num_blinks == 0:
        return 1
    if stone == 0:
        return count_stones(1, num_blinks - 1)

    digits = str(stone)
    if len(digits) % 2 == 0:
        mid = len(digits) // 2
        left = int(digits[:mid])
        right = int(digits[mid:])
        return count_stones(left, num_blinks - 1) + count_stones(right, num_blinks - 1)
    return count_stones(stone * 2024, num_blinks - 1)


def parse(text: str) -> list[int]:
    return [int(i) for i in text.strip().split(" ")]


def part1(data) -> int:
    return sum(count_stones(i, 25) for i in data)


def part2(data) -> int:
    return sum(count_stones(i, 75) for i in data)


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
