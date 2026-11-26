"""Advent of Code 2024 - Day 6: https://adventofcode.com/2024/day/6

Run:   uv run day-06/solution.py
Test:  uv run pytest day-06
"""

from pathlib import Path

import numpy as np
from tqdm import tqdm

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
....#.....
.........#
..........
..#.......
.......#..
..........
.#..^.....
........#.
#.........
......#...
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 41, 6
ANSWER_1, ANSWER_2 = None, None


class Guard:
    def __init__(self, x, y):
        self.x = int(x)
        self.y = int(y)
        self.direction = 0

    def rotate(self):
        #  0
        # 3 1
        #  2
        self.direction = (self.direction + 1) % 4

    def move(self):
        if self.direction == 0:
            self.y -= 1
        elif self.direction == 1:
            self.x += 1
        elif self.direction == 2:
            self.y += 1
        elif self.direction == 3:
            self.x += -1

    def next_move(self):
        if self.direction == 0:
            return self.x, self.y - 1
        elif self.direction == 1:
            return self.x + 1, self.y
        elif self.direction == 2:
            return self.x, self.y + 1
        elif self.direction == 3:
            return self.x - 1, self.y


def traverse_maze(grid: np.ndarray, iter_limit: int = 10_000) -> np.ndarray:
    grid = grid.copy()
    nrows, ncols = grid.shape

    # Guard
    loc_guard = np.where(grid == "^")
    guard = Guard(loc_guard[1][0], loc_guard[0][0])
    grid[guard.y, guard.x] = "X"
    for idx in range(iter_limit):
        nx, ny = guard.next_move()
        if (nx >= 0 and ny >= 0) and (nx < ncols and ny < nrows):
            if grid[ny, nx] == "#":
                guard.rotate()
            else:
                guard.move()
                grid[guard.y, guard.x] = "X"
        else:
            # Out of bounds
            break
        if idx == iter_limit - 1:
            return False
    return grid


def parse(text: str) -> np.ndarray:
    return np.array([list(row) for row in text.strip().split("\n")])


def part1(grid) -> int:
    solved_grid = traverse_maze(grid)
    return int(np.sum(solved_grid == "X"))


def part2(grid) -> int:
    solved_grid = traverse_maze(grid)
    count = 0
    for pos in tqdm(np.argwhere(solved_grid == "X"), ascii=True):
        if np.array_equal(pos, np.argwhere(grid == "^")[0]):
            continue

        new_grid = grid.copy()
        new_grid[pos[0], pos[1]] = "#"

        if traverse_maze(new_grid) is False:
            count += 1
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
