"""Advent of Code 2024 - Day 10: https://adventofcode.com/2024/day/10

Run:   uv run day-10/solution.py
Test:  uv run pytest day-10
"""

from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
89010123
78121874
87430965
96549874
45678903
32019012
01329801
10456732
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 36, 81
ANSWER_1, ANSWER_2 = None, None

steps = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def search(pos, grid, height=0, unique=True, end=None) -> int:
    if end is None:
        end = []
    if height == 9:
        end.append(pos)
    for step in steps:
        new_pos = (pos[0] + step[0], pos[1] + step[1])
        if new_pos in grid and grid[new_pos] == height + 1:
            if unique:
                search(new_pos, grid, height + 1, True, end)
            else:
                search(new_pos, grid, height + 1, False, end)
        else:
            continue
    if unique:
        return len(set(end))
    else:
        return len(end)


def parse(text: str) -> dict:
    grid = {}
    for row, line in enumerate(text.strip().split("\n")):
        for col, i in enumerate(line):
            if i == ".":
                continue
            grid[(row, col)] = int(i)
    return grid


def part1(grid) -> int:
    score = 0
    for pos in grid:
        if grid[pos] == 0:
            score += search(pos, grid)
    return score


def part2(grid) -> int:
    rating = 0
    for pos in grid:
        if grid[pos] == 0:
            rating += search(pos, grid, height=0, unique=False, end=None)
    return rating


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
