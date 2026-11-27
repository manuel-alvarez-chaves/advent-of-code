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
EXAMPLE_1, EXAMPLE_2 = 1928, 2858
ANSWER_1, ANSWER_2 = 6349606724455, None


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


def checksum(data: list[str]) -> int:
    total = 0
    for idx, i in enumerate(data):
        if i != ".":
            total += idx * i
    return total


def part1(data) -> int:
    l_idx, r_idx = 0, len(data) - 1
    while r_idx >= l_idx:
        if data[r_idx] != ".":
            char = data[r_idx]
            data[r_idx] = "."
            while l_idx < r_idx and data[l_idx] != ".":
                l_idx += 1
            if l_idx < r_idx:
                data[l_idx] = char
        r_idx -= 1
    data[r_idx + 1] = char
    return checksum(data)


def part2(data) -> int:
    moved = set()
    r_idx = len(data) - 1

    while r_idx > 0:
        if data[r_idx] != ".":
            val = data[r_idx]
            block_size = 0
            while r_idx >= 0 and data[r_idx] == val:
                block_size += 1
                r_idx -= 1

            block_start = r_idx + 1

            if val in moved:
                continue
            moved.add(val)

            l_idx = 0
            free_start = None
            while l_idx + block_size <= block_start:
                if all(data[i] == "." for i in range(l_idx, l_idx + block_size)):
                    free_start = l_idx
                    break
                l_idx += 1

            if free_start is not None:
                for i in range(block_size):
                    data[free_start + i] = val
                    data[block_start + i] = "."
        else:
            r_idx -= 1

    return checksum(data)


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
