"""Advent of Code 2024 - Day 4: https://adventofcode.com/2024/day/4

Run:   uv run day-04/solution.py
Test:  uv run pytest day-04
"""

from pathlib import Path

import numpy as np

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 18, 9
ANSWER_1, ANSWER_2 = 2378, 1796


def available_movements(
    arr: np.array, pos: tuple[np.array], offset: int
) -> tuple[bool]:
    n, m = arr.shape
    x, y = pos
    up, down, left, right = False, False, False, False
    if x - offset >= 0:
        up = True
    if x + offset <= n - 1:
        down = True
    if y - offset >= 0:
        left = True
    if y + offset <= m - 1:
        right = True
    return (up, down, left, right)


def string_to_array(text: str) -> np.array:
    arr, inner = [], []
    for char in text:
        if char == "\n":
            arr.append(inner)
            inner = []
        else:
            inner.append(char)
    arr.append(inner)
    return np.array(arr)


def parse(text: str) -> np.ndarray:
    return string_to_array(text.strip())


def part1(arr) -> int:
    pattern = "XMAS"
    count = 0
    for pos, val in np.ndenumerate(arr):
        x, y = pos
        up, down, left, right = available_movements(arr, pos, 3)
        # 6 7 8
        # 5   1
        # 4 3 2
        if right:  # 1
            text = val + arr[x, y + 1] + arr[x, y + 2] + arr[x, y + 3]
            if text == pattern:
                count += 1
        if right and down:  # 2
            text = val + arr[x + 1, y + 1] + arr[x + 2, y + 2] + arr[x + 3, y + 3]
            if text == pattern:
                count += 1
        if down:  # 3
            text = val + arr[x + 1, y] + arr[x + 2, y] + arr[x + 3, y]
            if text == pattern:
                count += 1
        if down and left:  # 4
            text = val + arr[x + 1, y - 1] + arr[x + 2, y - 2] + arr[x + 3, y - 3]
            if text == pattern:
                count += 1
        if left:  # 5
            text = val + arr[x, y - 1] + arr[x, y - 2] + arr[x, y - 3]
            if text == pattern:
                count += 1
        if left and up:  # 6
            text = val + arr[x - 1, y - 1] + arr[x - 2, y - 2] + arr[x - 3, y - 3]
            if text == pattern:
                count += 1
        if up:  # 7
            text = val + arr[x - 1, y] + arr[x - 2, y] + arr[x - 3, y]
            if text == pattern:
                count += 1
        if up and right:  # 8
            text = val + arr[x - 1, y + 1] + arr[x - 2, y + 2] + arr[x - 3, y + 3]
            if text == pattern:
                count += 1
    return count


def part2(arr) -> int:
    patterns = ["MASMAS", "MASSAM", "SAMMAS", "SAMSAM"]
    count = 0
    for pos, val in np.ndenumerate(arr):
        if val != "A":
            continue
        x, y = pos
        up, down, left, right = available_movements(arr, pos, 1)
        if up and down and left and right:
            # Plus
            # plus = arr[x - 1, y] + arr[x, y] + arr[x + 1, y] + arr[x, y - 1] + arr[x, y] + arr[x, y + 1]
            # if plus in patterns:
            #     count += 1

            # Cross
            cross = (
                arr[x - 1, y - 1]
                + arr[x, y]
                + arr[x + 1, y + 1]
                + arr[x + 1, y - 1]
                + arr[x, y]
                + arr[x - 1, y + 1]
            )
            if cross in patterns:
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
