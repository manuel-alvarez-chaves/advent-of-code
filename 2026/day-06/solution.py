"""Advent of Code 2026 - Day 6: https://adventofcode.com/2026/day/6

Run:   uv run day-06/solution.py
Test:  uv run pytest day-06
"""

from pathlib import Path

import networkx as nx

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 6, None
ANSWER_1, ANSWER_2 = 1352, None

COORDS_EXAMPLE = {
    "1": (11, 20),
    "2": (10, 22),
    "3": (12, 20),
}

COORDS_INPUT = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}


def parse(text: str):
    return text.strip().splitlines()


def build_graph(data):
    G = nx.Graph()
    for line in data:
        node, neighbors = line.split("-")
        neighbors = neighbors.split(",")
        for neighbor in neighbors:
            G.add_edge(node, neighbor)
    return G


def part1(data) -> int:
    g = build_graph(data)
    # Find the node with the minimum eccentricity (the center of the graph)
    center_node = min(nx.eccentricity(g), key=nx.eccentricity(g).get)
    return int(center_node)


def part2(data) -> int:
    return NotImplementedError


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
