"""Advent of Code 2026 - Day 5: https://adventofcode.com/2026/day/5

Run:   uv run day-05/solution.py
Test:  uv run pytest day-05
"""

from collections import deque
from itertools import product
from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 4268, 35332647
ANSWER_1, ANSWER_2 = 23141, 40354128


def parse(text: str):
    return text.strip().split(" ")


def action(display: str, instruction: str) -> str:
    """Perform the instruction on the display and return the new display."""
    if not (instruction.startswith("[") and instruction.endswith("]")):
        raise ValueError(f"Invalid instruction format: {instruction}")

    # Remove brackets
    instruction = instruction[1:-1]
    new_display = display
    if instruction == "bksp":
        if len(display) > 1:
            new_display = display[:-1]  # Backspace: remove last character
        else:
            new_display = "0"
    elif instruction.startswith("*"):
        # Multiply by number: e.g., "*3" means multiply the current display by 3
        num = int(instruction[1:])
        if display.isdigit():
            new_display = str(int(display) * num)
    elif instruction.startswith("/"):
        # Divide by number and round down
        num = int(instruction[1:])
        if display.isdigit():
            new_display = str(int(int(display) / num))  # Integer division
    elif "->" in instruction:
        # Replace instances of old_value with new_value
        old_value, new_value = instruction.split("->")
        new_display = display.replace(old_value, new_value)
    elif instruction == "oct":
        # Convert to octal representation of the current number
        if display.isdigit():
            new_display = str(oct(int(display)))[2:]  # Remove '0o' prefix
    else:
        if display == "0":
            new_display = instruction  # Replace 0 with the new number
        else:
            new_display = display + instruction  # Append the new number

    return display if len(new_display) > 4 else new_display


def check_sequence(display: str, instructions: list[str]) -> str:
    """Check if the sequence of instructions leads to a valid display."""
    for instruction in instructions:
        display = action(display, instruction)
    return display


def part1(data) -> int:
    max_size = 3
    instructions = [
        list(seq)
        for size in range(1, max_size + 1)
        for seq in product(data, repeat=size)
    ]

    score = set()
    for sequence in instructions:
        final_display = check_sequence("0", sequence)
        if final_display.isdigit():
            score.add(int(final_display))

    return sum(score)


def part2(data) -> int:
    """Find all reachable display values using breadth-first search (BFS)."""
    # Track every display state we've already seen so we never re-explore it
    # (and don't get stuck in cycles like [9] -> [bksp] -> [9]).
    visited = {"0"}

    queue = deque(["0"])
    while queue:
        display = queue.popleft()
        # Try pressing each available button from the current display state.
        for instruction in data:
            next_display = action(display, instruction)
            # Only enqueue states we haven't reached before.
            if next_display not in visited:
                visited.add(next_display)
                queue.append(next_display)

    return sum({int(display) for display in visited if display.isdigit()})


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
