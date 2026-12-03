"""Advent of Code 2026 - Day 2: https://adventofcode.com/2026/day/2

Run:   uv run day-02/solution.py
Test:  uv run pytest day-02
"""

from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE_PART_1 = """\
vvvvvv
"""

EXAMPLE_PART_2 = """\
roygbvroygbvroygbv
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 35, 103
ANSWER_1, ANSWER_2 = 3604, 5965

WAYPOINTS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def parse(text: str):
    return list(text.strip())


def part1(data) -> int:
    current_pos = 0
    score = 0
    for color in data:
        next_pos = WAYPOINTS[color]
        distance = next_pos - current_pos
        if distance <= 0:
            distance += len(WAYPOINTS)
        score += distance
        current_pos = next_pos
    return score


def part2(data) -> int:
    current_pos = 0
    score = 0

    available = {color: data.count(color) for color in data}

    while sum(available.values()) > 0:
        next_color = None
        max_distance = -1
        for color, count in available.items():
            if count > 0:
                next_pos = WAYPOINTS[color]
                distance = next_pos - current_pos
                if distance <= 0:
                    distance += len(WAYPOINTS)
                if distance > max_distance:
                    max_distance = distance
                    next_color = color

        # Move to the next color and update score and availability
        if next_color is not None:
            score += max_distance
            current_pos = WAYPOINTS[next_color]
            available[next_color] -= 1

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
