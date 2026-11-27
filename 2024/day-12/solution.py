"""Advent of Code 2024 - Day 12: https://adventofcode.com/2024/day/12

Run:   uv run day-12/solution.py
Test:  uv run pytest day-12
"""

from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
RRRRIICCFF
RRRRIICCCF
VVRRRCCFFF
VVRCCCJFFF
VVVVCJJCFE
VVIVCCJJEE
VVIIICJJEE
MIIIIIJJEE
MIIISIJEEE
MMMISSJEEE"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 1930, 1206
ANSWER_1, ANSWER_2 = 1431440, None


class Grid:
    def __init__(self, data: dict[tuple[int, int], str]):
        self.data = data
        self.rows = max(r for r, _ in data) + 1
        self.cols = max(c for _, c in data) + 1

    def __getitem__(self, pos: tuple[int, int]) -> str:
        return self.data[pos]

    def __setitem__(self, pos: tuple[int, int], value: str):
        self.data[pos] = value

    def __contains__(self, pos: tuple[int, int]) -> bool:
        return pos in self.data

    def __iter__(self):
        for row in range(self.rows):
            for col in range(self.cols):
                yield (row, col), self.data[(row, col)]

    def __str__(self):
        return "\n".join(
            "".join(self.data[(row, col)] for col in range(self.cols))
            for row in range(self.rows)
        )

    def copy(self) -> "Grid":
        return Grid(self.data.copy())

    def neighbors(self, pos: tuple[int, int]) -> list[tuple[int, int]]:
        row, col = pos
        candidates = [
            (row - 1, col),  # up
            (row + 1, col),  # down
            (row, col - 1),  # left
            (row, col + 1),  # right
        ]
        return [p for p in candidates if p in self.data]


def find_region(grid: Grid, start: tuple[int, int]) -> set[tuple[int, int]]:
    # Flood fill algorithm to find all connected cells with the same value
    target = grid[start]
    region = set()
    stack = [start]
    while stack:
        pos = stack.pop()
        if pos in region:
            continue
        if grid[pos] != target:
            continue
        region.add(pos)
        for neighbor in grid.neighbors(pos):
            if neighbor not in region and grid[neighbor] == target:
                stack.append(neighbor)
    return region


def calc_area(region: set[tuple[int, int]]) -> int:
    return len(region)


def calc_perimeter(grid: Grid, region: set[tuple[int, int]]) -> int:
    # Each cell has 4 sides; every side shared with a same-region neighbor
    # is interior, the rest (other regions or the map edge) need fence.
    perimeter = 0
    for pos in region:
        same = sum(1 for neighbor in grid.neighbors(pos) if neighbor in region)
        perimeter += 4 - same
    return perimeter


def parse(text: str) -> dict[tuple[int, int], str]:
    grid = {}
    for row, line in enumerate(text.strip().splitlines()):
        for col, char in enumerate(line):
            grid[(row, col)] = char
    return Grid(grid)


def part1(data) -> int:
    # Get regions
    visited = set()
    regions = []
    for (row, col), _ in data:
        if (row, col) in visited:
            continue
        region = find_region(data, (row, col))
        for pos in region:
            visited.add(pos)
        regions.append(region)

    # Calculate score
    score = 0
    for r in regions:
        area, perimeter = calc_area(r), calc_perimeter(data, r)
        score += area * perimeter
    return score


def part2(data) -> int:
    return NotImplementedError  # i gave up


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
