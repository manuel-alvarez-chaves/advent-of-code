"""Advent of Code 2024 - Day 8: https://adventofcode.com/2024/day/8

Run:   uv run day-08/solution.py
Test:  uv run pytest day-08
"""

from pathlib import Path

import numpy as np

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
............
........0...
.....0......
.......0....
....0.......
......A.....
............
............
........A...
.........A..
............
............
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 14, 34
ANSWER_1, ANSWER_2 = None, None


def find_antinodes(grid: np.ndarray, harmonics: bool = False) -> np.ndarray:
    nrows, ncols = grid.shape
    filled_grid = grid.copy()
    for antenna in np.unique(grid):
        if antenna == ("."):
            continue
        locs = np.argwhere(grid == antenna)
        locs = [(locs[idx], locs) for idx in range(len(locs))]
        for pair in locs:
            loc1 = pair[0]
            for loc2 in pair[1]:
                res = loc1 - loc2
                if (res == np.array([0, 0])).all():
                    continue
                repeats = 100 if harmonics else 1
                if harmonics:
                    filled_grid[loc1[0], loc1[1]] = "#"
                for i in range(repeats):
                    loc_antinode = loc1 + (i + 1) * res
                    if (
                        loc_antinode[0] >= 0
                        and loc_antinode[1] >= 0
                        and loc_antinode[0] < nrows
                        and loc_antinode[1] < ncols
                    ):
                        filled_grid[loc_antinode[0], loc_antinode[1]] = "#"
                    else:
                        break
    return filled_grid


def parse(text: str) -> np.ndarray:
    text = text.strip().split("\n")
    text = [list(line) for line in text]
    return np.array(text)


def part1(grid) -> int:
    filled_grid = find_antinodes(grid)
    return len(np.argwhere(filled_grid == "#"))


def part2(grid) -> int:
    filled_grid = find_antinodes(grid, True)
    return len(np.argwhere(filled_grid == "#"))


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
