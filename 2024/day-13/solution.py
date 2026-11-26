"""Advent of Code 2024 - Day 13: https://adventofcode.com/2024/day/13

Run:   uv run day-13/solution.py
Test:  uv run pytest day-13
"""

import re
from pathlib import Path

import numpy as np

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
Button A: X+94, Y+34
Button B: X+22, Y+67
Prize: X=8400, Y=5400

Button A: X+26, Y+66
Button B: X+67, Y+21
Prize: X=12748, Y=12176

Button A: X+17, Y+86
Button B: X+84, Y+37
Prize: X=7870, Y=6450

Button A: X+69, Y+23
Button B: X+27, Y+71
Prize: X=18641, Y=10279
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 480, None
ANSWER_1, ANSWER_2 = None, None

cost_A = 3
cost_B = 1

pattern = re.compile(r"(\d+)")


def cost(chunk, error=False):
    a, b, c, d, e, f = chunk
    buttons = np.array([[a, c], [b, d]])
    prize = np.array([e, f])
    if error:
        prize += 10000000000000

    presses = np.linalg.solve(buttons, prize).round().astype(int)
    if (presses @ buttons.T == prize).all():
        return presses @ (cost_A, cost_B)
    else:
        return 0


def parse(text: str) -> list[list[int]]:
    data = pattern.findall(text)
    data = list(map(int, data))
    chunks = []
    for i in range(0, len(data), 6):
        chunks.append(data[i : i + 6])
    return chunks


def part1(data) -> int:
    return int(sum(cost(entry) for entry in data))


def part2(data) -> int:
    return int(sum(cost(entry, True) for entry in data))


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
