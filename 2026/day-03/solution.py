"""Advent of Code 2026 - Day 3: https://adventofcode.com/2026/day/3

Run:   uv run day-03/solution.py
Test:  uv run pytest day-03
"""

from pathlib import Path
from time import perf_counter

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE_PART_1 = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""

EXAMPLE_PART_2 = """
#######
#######
#######
#######
#######
#######
#######
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 2, 196
ANSWER_1, ANSWER_2 = 418, 2544  # Part 2 takes 13 s on a M2 MacBook Pro


def parse(text: str):
    text = text.strip().splitlines()
    grid = {}
    for r, row in enumerate(text):
        for c, cell in enumerate(row):
            grid[(r, c)] = cell
    return grid


def part1(data) -> int:
    current_pos = (0, 0)
    score = 0
    for current_pos in data:
        if data[current_pos] == "#":
            # Find next # to the right
            next_pos = (current_pos[0], current_pos[1] + 1)
            while next_pos in data:
                if data[next_pos] == "#":
                    side = next_pos[1] - current_pos[1]
                    upper_right = (current_pos[0], current_pos[1] + side)
                    lower_right = (current_pos[0] + side, current_pos[1] + side)
                    lower_left = (current_pos[0] + side, current_pos[1])
                    if (
                        upper_right in data
                        and lower_right in data
                        and lower_left in data
                        and data[upper_right] == "#"
                        and data[lower_right] == "#"
                        and data[lower_left] == "#"
                    ):
                        score += 1
                next_pos = (next_pos[0], next_pos[1] + 1)
    return score


def part2(data) -> int:
    start = perf_counter()
    score = 0
    hashes = [pos for pos, cell in data.items() if cell == "#"]
    for r, c in hashes:
        for r2, c2 in hashes:
            dr, dc = r2 - r, c2 - c
            if dr >= 0 and dc > 0:
                lower_right = (r2 + dc, c2 - dr)
                lower_left = (r + dc, c - dr)
                if lower_right in hashes and lower_left in hashes:
                    score += 1
    finish = perf_counter()
    print(f"Part 2 took {finish - start:.1f} s")
    return score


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
    _check(EXAMPLE_1, part1, EXAMPLE_PART_1)


def test_part2_example():
    _check(EXAMPLE_2, part2, EXAMPLE_PART_2)


def test_part1_input():
    _check(ANSWER_1, part1, INPUT)


def test_part2_input():
    _check(ANSWER_2, part2, INPUT)


if __name__ == "__main__":
    data = parse(INPUT.read_text())
    print(f"Part 1: {part1(data.copy())}")
    print(f"Part 2: {part2(data.copy())}")
