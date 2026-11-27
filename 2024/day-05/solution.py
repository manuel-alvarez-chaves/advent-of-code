"""Advent of Code 2024 - Day 5: https://adventofcode.com/2024/day/5

Run:   uv run day-05/solution.py
Test:  uv run pytest day-05
"""

from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
47|53
97|13
97|61
97|47
75|29
61|13
75|53
29|13
97|29
53|29
61|53
97|53
61|29
47|13
75|47
97|75
47|61
75|61
47|29
75|13
53|13

75,47,61,53,29
97,61,53,29,13
75,29,13
75,97,47,61,53
61,13,29
97,13,75,29,47
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 143, 123
ANSWER_1, ANSWER_2 = 6242, 5169


def parse(text: str) -> tuple[dict[int, list[int]], list[list[int]]]:
    rules_text, updates_text = text.strip().split("\n\n")
    rules = {}
    for rule in rules_text.splitlines():
        x, y = (int(i) for i in rule.split("|"))
        if x not in rules:
            rules[x] = [y]
        else:
            rules[x].append(y)
    updates = [[int(i) for i in item.split(",")] for item in updates_text.splitlines()]
    return rules, updates


def is_correct(update: list[int], rules: dict[int, list[int]]) -> bool:
    for idx, i in enumerate(update[1:]):
        if i in rules:
            for page in rules[i]:
                if page in update[: idx + 1]:
                    return False
    return True


def middle(update: list[int]) -> int:
    return update[int((len(update) - 1) / 2)]


def part1(data) -> int:
    rules, updates = data
    return sum(middle(update) for update in updates if is_correct(update, rules))


def part2(data) -> int:
    rules, updates = data
    incorrect_updates = [update for update in updates if not is_correct(update, rules)]
    correct_middles = []
    for update in incorrect_updates:
        new_update = [update[0]]
        for i in update[1:]:
            new_pos = len(new_update)
            if i in rules:
                for page in rules[i]:
                    if page in new_update:
                        pos = new_update.index(page)
                        if pos < new_pos:
                            new_pos = pos
            new_update.insert(new_pos, i)
        correct_middles.append(middle(new_update))
    return sum(correct_middles)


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
