"""Advent of Code 2024 - Day 7: https://adventofcode.com/2024/day/7

Run:   uv run day-07/solution.py
Test:  uv run pytest day-07
"""

import itertools
from pathlib import Path

from tqdm import tqdm

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
190: 10 19
3267: 81 40 27
83: 17 5
156: 15 6
7290: 6 8 6 15
161011: 16 10 13
192: 17 8 14
21037: 9 7 18 13
292: 11 6 16 20
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 3749, 11387
ANSWER_1, ANSWER_2 = 1153997401072, 97902809384118


def parse(text: str) -> list[tuple[int, list[int]]]:
    text = [line.split(":") for line in text.strip().split("\n")]
    data = [(int(res), nums.strip().split(" ")) for [res, nums] in text]
    clean_data = []
    for k, v in data:
        nums = [int(i) for i in v]
        clean_data.append((k, nums))
    return clean_data


def part1(data) -> int:
    true_test_values = []
    for k, v in tqdm(data, ascii=True):
        num_ops = len(v) - 1
        combs = list(itertools.product(["+", "*"], repeat=num_ops))
        for comb in combs:
            res = v[0]
            for idx in range(len(v) - 1):
                if comb[idx] == "+":
                    res += v[idx + 1]
                elif comb[idx] == "*":
                    res *= v[idx + 1]
            if res == k:
                true_test_values.append(k)
                break
    return sum(true_test_values)


def part2(data) -> int:
    true_test_values = []
    for k, v in tqdm(data, ascii=True):
        num_ops = len(v) - 1
        combs = list(itertools.product(["+", "*", "||"], repeat=num_ops))
        for comb in combs:
            res = v[0]
            for idx in range(len(v) - 1):
                if comb[idx] == "+":
                    res += v[idx + 1]
                elif comb[idx] == "*":
                    res *= v[idx + 1]
                elif comb[idx] == "||":
                    res = int(str(res) + str(v[idx + 1]))
            if res == k:
                true_test_values.append(k)
                break
    return sum(true_test_values)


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
