"""Advent of Code 2024 - Day 9: https://adventofcode.com/2024/day/9

Run:   uv run day-09/solution.py
Test:  uv run pytest day-09
"""

from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
2333133121414131402
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 1928, None
ANSWER_1, ANSWER_2 = None, None


def parse(text: str) -> list:
    text = [int(i) for i in text.strip()]
    parsed = []
    count = 0
    for idx, i in enumerate(text):
        if idx % 2 == 0:
            parsed += [count] * i
            count += 1
        else:
            parsed += ["."] * i
    return parsed


def get_checksum(disk):
    return sum(i * x for i, x in enumerate(disk) if x != ".")


def defrag(parsed: list) -> list:
    pos_left = 0
    pos_right = len(parsed) - 1

    while True:
        while parsed[pos_left] != ".":
            pos_left += 1
        while parsed[pos_right] == ".":
            pos_right -= 1
        if pos_left >= pos_right:
            break

        parsed[pos_left], parsed[pos_right] = parsed[pos_right], parsed[pos_left]
    return parsed


def part1(data) -> int:
    return get_checksum(defrag(data.copy()))


def part2(data) -> int:
    raise NotImplementedError  # "i gave up"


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
