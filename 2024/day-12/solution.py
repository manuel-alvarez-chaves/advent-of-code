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
MMMISSJEEE
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 1930, None
ANSWER_1, ANSWER_2 = None, None

steps = [(-1, 0), (0, -1), (1, 0), (0, 1)]


def search(grid, pos, region=None):
    if region is None:
        region = []
    region.append(pos)
    for step in steps:
        new_pos = (pos[0] + step[0], pos[1] + step[1])
        if new_pos in grid and grid[new_pos] == grid[pos] and new_pos not in region:
            search(grid, new_pos, region)
        else:
            continue
    return region


def find_regions(grid) -> list:
    positions = list(grid.keys())
    regions = []
    for pos in positions:
        region = search(grid.copy(), pos)
        for loc in region[1:]:
            positions.remove(loc)
        regions.append(region)
    return [(grid[region[0]], region) for region in regions]


def calc_value_perimeter(region: list[tuple[int]]) -> int:
    area = len(region)
    sides = 0
    for point in region:
        for step in steps:
            if (point[0] + step[0], point[1] + step[1]) not in region:
                sides += 1

    return area * sides


def calc_value_sides(region: list[tuple[int]]) -> int:
    area = len(region)
    corners = []
    offsets = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for point in region:
        for off in offsets:
            corners.append((point[0] + off[0], point[1] + off[1]))
    expanded_grid = list(set(corners))

    corners = []
    for point in expanded_grid:
        up = (point[0] - 1, point[1]) in expanded_grid
        down = (point[0] + 1, point[1]) in expanded_grid
        left = (point[0], point[1] - 1) in expanded_grid
        right = (point[0], point[1] + 1) in expanded_grid
        if (up and left) ^ (up and right) ^ (down and left) ^ (down and right):
            corners.append(point)

        # Missing condition for concave corners

    return (area, len(corners))


def parse(text: str) -> dict[tuple[int, int], str]:
    res = {}
    for i, line in enumerate(text.strip().split("\n")):
        for j, char in enumerate(line):
            res[(i, j)] = char
    return res


def part1(grid) -> int:
    regions = find_regions(grid)
    total_value = 0
    for _, v in regions:
        total_value += calc_value_perimeter(v)
    return total_value


def part2(grid) -> int:
    # Work in progress: calc_value_sides() doesn't handle concave corners yet.
    # for (k, v) in find_regions(grid):
    #     print(f"{k}: {calc_value_sides(v)}")
    raise NotImplementedError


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
