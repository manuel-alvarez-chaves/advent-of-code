"""Advent of Code 2026 - Day 4: https://adventofcode.com/2026/day/4

Run:   uv run day-04/solution.py
Test:  uv run pytest day-04
"""

from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE_PART_1 = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

EXAMPLE_PART_2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 16, 16
ANSWER_1, ANSWER_2 = 7990, 1729

COLORS = {"r", "o", "y", "g", "b", "v"}


def parse(text: str):
    return text.strip().splitlines()


def is_valid_period(line: str, period: int) -> bool:

    for offset in range(period):
        expected_color = None

        for index in range(offset, len(line), period):
            char = line[index]
            if char == "?":
                continue

            if expected_color is None:
                expected_color = char
            elif char != expected_color:
                return False

    return True


def shortest_period(line: str) -> int:
    for period in range(1, len(line) + 1):
        if is_valid_period(line, period):
            return period
    return len(line)


def part1(data) -> int:
    score = 0
    for line in data:
        score += shortest_period(line)
    return score


def part2(data) -> int:
    line = "".join(data)
    score = shortest_period(line)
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
