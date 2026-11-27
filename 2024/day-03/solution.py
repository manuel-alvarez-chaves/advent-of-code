"""Advent of Code 2024 - Day 3: https://adventofcode.com/2024/day/3

Run:   uv run day-03/solution.py
Test:  uv run pytest day-03
"""

import re
from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
xmul(2,4)%&mul[3,7]!@^do_not_mul(5,5)+mul(32,64]then(mul(11,8)mul(8,5))
"""

# Part 2 uses a different example in the puzzle text.
EXAMPLE_PART2 = """\
xmul(2,4)&mul[3,7]!^don't()_mul(5,5)+mul(32,64](mul(11,8)undo()?mul(8,5))
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 161, 48
ANSWER_1, ANSWER_2 = 175015740, 112272912


def parse(text: str) -> str:
    return text


def part1(memory) -> int:
    pattern = re.compile(r"mul\((\d+),(\d+)\)")
    matches = pattern.findall(memory)
    result = 0
    for match in matches:
        result += int(match[0]) * int(match[1])
    return result


def part2(memory) -> int:
    result = 0
    multiply = True
    pattern = re.compile(r"do\(\)|don't\(\)|mul\((\d+),(\d+)\)")
    for match in re.finditer(pattern, memory):
        if match.group(0) == "do()":
            multiply = True
        elif match.group(0) == "don't()":
            multiply = False
        elif multiply:
            result += int(match.group(1)) * int(match.group(2))
    return result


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
    _check(EXAMPLE_2, part2, EXAMPLE_PART2)


def test_part1_input():
    _check(ANSWER_1, part1, INPUT)


def test_part2_input():
    _check(ANSWER_2, part2, INPUT)


if __name__ == "__main__":
    data = parse(INPUT.read_text())
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
