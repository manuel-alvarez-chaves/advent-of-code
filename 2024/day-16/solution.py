"""Advent of Code 2024 - Day 16: https://adventofcode.com/2024/day/16

Run:   uv run day-16/solution.py
Test:  uv run pytest day-16
"""

from heapq import heappop, heappush
from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
#################
#...#...#...#..E#
#.#.#.#.#.#.#.#.#
#.#.#.#...#...#.#
#.#.#.#.###.#.#.#
#...#.#.#.....#.#
#.#.#.#.#.#####.#
#.#...#.#.#.....#
#.#.#####.#.###.#
#.#.#.......#...#
#.#.###.#####.###
#.#.#...#.....#.#
#.#.#.#####.###.#
#.#.#.........#.#
#.#.#.#########.#
#S#.............#
#################
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 11048, None
ANSWER_1, ANSWER_2 = None, None

steps = [(-1, 0), (0, -1), (1, 0), (0, 1)]


def dijkstra(grid, start, end):
    pq = [(0, start, (0, 0), [start])]
    visited = set()

    while pq:
        cost, node, direction, path = heappop(pq)
        if node == end:
            return cost, path
        if node in visited:
            continue
        visited.add(node)

        for step in steps:
            new_node = (node[0] + step[0], node[1] + step[1])
            new_path = path + [new_node]
            is_corner = step != direction
            new_cost = cost + 1 + (1000 if is_corner else 0)
            if new_node in grid and grid[new_node] != "#":
                heappush(pq, (new_cost, new_node, step, new_path))
    return -1, []


def parse(text: str) -> tuple[dict, tuple, tuple]:
    grid = {}
    start, end = None, None
    for row, line in enumerate(text.strip().splitlines()):
        for col, char in enumerate(line):
            grid[(row, col)] = char
            if char == "S":
                start = (row, col)
            if char == "E":
                end = (row, col)
    return grid, start, end


def part1(data) -> int:
    res, _path = dijkstra(*data)
    return res


def part2(data) -> int:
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
