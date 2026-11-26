"""Advent of Code 2025 - Day 2: https://adventofcode.com/2025/day/2

Run:   uv run day-02/solution.py
Test:  uv run pytest day-02
"""

from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """
11-22,95-115,998-1012,1188511880-1188511890,222220-222224,\
1698522-1698528,446443-446449,38593856-38593862,565653-565659,\
824824821-824824827,2121212118-2121212124
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 1227775554, 4174379265
ANSWER_1, ANSWER_2 = 18595663903, 19058204438


def parse(text: str):
    return text.strip().split(",")


def part1(data) -> int:
    def _is_valid(gid: str) -> bool:
        # Split the string into two halves of equal length
        # If the two halves are the same, it's NOT valid
        mid = len(gid) // 2
        return gid[:mid] != gid[mid:]

    invalid_ids = []
    for r in data:
        start, end = map(int, r.split("-"))
        for i in range(start, end + 1):
            if not _is_valid(str(i)):
                invalid_ids.append(i)
    return sum(invalid_ids)


def part2(data) -> int:
    def _is_valid(gid: str) -> bool:
        # Divide in parts of length i, where i is a divisor of the length of the string
        # and check if filling the string with that part results in the same string
        length = len(gid)
        for i in range(1, length // 2 + 1):
            if length % i == 0:
                if gid[:i] * (length // i) == gid:
                    return False
        return True

    invalid_ids = []
    for r in data:
        start, end = map(int, r.split("-"))
        num_invalid = 0
        for i in range(start, end + 1):
            if not _is_valid(str(i)):
                invalid_ids.append(i)
                num_invalid += 1
    return sum(invalid_ids)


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
