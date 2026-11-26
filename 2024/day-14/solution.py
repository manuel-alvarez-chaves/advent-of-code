"""Advent of Code 2024 - Day 14: https://adventofcode.com/2024/day/14

Run:   uv run day-14/solution.py
Test:  uv run pytest day-14
"""

import re
from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
p=0,4 v=3,-3
p=6,3 v=-1,-3
p=10,3 v=-1,2
p=2,0 v=2,-1
p=0,0 v=1,3
p=3,0 v=-2,-2
p=7,6 v=-1,-3
p=3,0 v=-1,-2
p=9,3 v=2,3
p=7,3 v=-1,2
p=2,4 v=2,-3
p=9,5 v=-3,-3
"""

# The example runs on an 11x7 room; the real input on 101x103.
EXAMPLE_SIZE = (11, 7)
INPUT_SIZE = (101, 103)

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 12, None
ANSWER_1, ANSWER_2 = None, None

pattern = re.compile(r"-?\d+")


class Robot:
    def __init__(self, position, velocity):
        self.initial_position = position
        self.x = position[0]
        self.y = position[1]
        self.vx = velocity[0]
        self.vy = velocity[1]

    def move(self, width, height):
        # X
        new_x = self.x + self.vx
        if new_x > width:
            new_x = new_x - width - 1
        if new_x < 0:
            new_x = width + new_x + 1
        self.x = new_x
        # Y
        new_y = self.y + self.vy
        if new_y > height:
            new_y = new_y - height - 1
        if new_y < 0:
            new_y = height + new_y + 1
        self.y = new_y

    def __repr__(self):
        return f"Robot - [pos: ({self.x}, {self.y}) | vel: ({self.vx}, {self.vy})]"


def draw_grid(robots: list[Robot], width: int, height: int) -> None:
    grid = {(x, y): "." for x in range(width) for y in range(height)}

    for robot in robots:
        val = grid[(robot.x, robot.y)]
        if val == ".":
            grid[(robot.x, robot.y)] = 1
        else:
            grid[(robot.x, robot.y)] += 1

    text = ""
    for y in range(height):
        for x in range(width):
            text += str(grid[(x, y)])
        text += "\n"

    print(text)
    return None


def calc_safety_factor(robots: list[Robot], width: int, height: int) -> int:
    quadrants = [0, 0, 0, 0]
    for robot in robots:
        if robot.x < width // 2 and robot.y < height // 2:
            quadrants[0] += 1
        elif robot.x < width // 2 and robot.y > height // 2:
            quadrants[1] += 1
        elif robot.x > width // 2 and robot.y < height // 2:
            quadrants[2] += 1
        elif robot.x > width // 2 and robot.y > height // 2:
            quadrants[3] += 1

    safety_factor = 1
    for i in quadrants:
        safety_factor *= i
    return safety_factor


def parse(text: str) -> list:
    data = []
    for line in text.strip().split("\n"):
        if line == "":
            continue
        x, y, vx, vy = map(int, pattern.findall(line))
        data.append([(x, y), (vx, vy)])
    return data


def part1(data, size: tuple[int, int] = INPUT_SIZE) -> int:
    width, height = size
    robots = [Robot(*entry) for entry in data]
    for _ in range(100):
        for robot in robots:
            robot.move(width - 1, height - 1)
    return calc_safety_factor(robots, width - 1, height - 1)


def part2(data, size: tuple[int, int] = INPUT_SIZE) -> int:
    # Simulate for a while and find the time at which the robots have
    # the smallest safety factor. This means that the robots are clustered
    # together in one of the quadrants forming the christmas tree.
    # (Call draw_grid(robots, width, height) at that step to see it.)
    width, height = size
    robots = [Robot(*entry) for entry in data]
    scores = []
    for _ in range(10000):
        for robot in robots:
            robot.move(width - 1, height - 1)
        scores.append(calc_safety_factor(robots, width - 1, height - 1))
    return scores.index(min(scores)) + 1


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
    _check(EXAMPLE_1, lambda data: part1(data, EXAMPLE_SIZE), EXAMPLE)


def test_part2_example():
    _check(EXAMPLE_2, lambda data: part2(data, EXAMPLE_SIZE), EXAMPLE)


def test_part1_input():
    _check(ANSWER_1, part1, INPUT)


def test_part2_input():
    _check(ANSWER_2, part2, INPUT)


if __name__ == "__main__":
    data = parse(INPUT.read_text())
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
