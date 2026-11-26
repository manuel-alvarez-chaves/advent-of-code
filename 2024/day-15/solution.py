"""Advent of Code 2024 - Day 15: https://adventofcode.com/2024/day/15

Run:   uv run day-15/solution.py
Test:  uv run pytest day-15
"""

from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"

EXAMPLE = """\
##########
#..O..O.O#
#......O.#
#.OO..O.O#
#..O@..O.#
#O#..O...#
#O..O..O.#
#.OO.O.OO#
#....O...#
##########

<vv>^<v^>v>^vv^v>v<>v^v<v<^vv<<<^><<><>>v<vvv<>^v^>^<<<><<v<<<v^vv^v>^
vvv<<^>^v^^><<>>><>^<<><^vv^^<>vvv<>><^^v>^>vv<>v<<<<v<^v>^<^^>>>^<v<v
><>vv>v^v^<>><>>>><^^>vv>v<^^^>>v^v^<^^>v^^>v^<^v>v<>>v^v^<v>v^^<^^vv<
<<v<^>>^^^^>>>v^<>vvv^><v<<<>^^^vv^<vvv>^>v<^^^^v<>^>vvvv><>>v^<<^^^^^
^><^><>>><>^^<<^^v>>><^<v>^<vv>>v>>>^v><>^v><<<<v>>v<v<v>vvv>^<><<>^><
^>><>^v<><^vvv<^^<><v<<<<<><^v<<<><<<^^<v<^^^><^>>^<v^><<<^>>^v<v^v<v^
>^>>^v>vv>^<<^v<>><<><<v<<v><>v<^vv<<<>^^v^>^^>>><<^v>>v^v><^^>>^<>vv^
<><^^>^^^<><vvvvv^v<v<<>^v<v>v<<^><<><<><<<^^<<<^<<>><<><^^^>^^<>^>v<>
^^>vv<^v^v<vv>^<><v<^v>^^^>>>^^vvv^>vvv<>>>^<^>>>>>^<<^v>^vvv<>^<><<v>
v^^>>><<^^<>>^v^<v^vv<>v^<<>^<^v^v><^<<<><<^<v><v<>vv>>v><v^<vv<>v^<<^
"""

# Fill these in as you go: example answers from the puzzle text,
# real answers once the site accepts them (keeps refactors honest).
EXAMPLE_1, EXAMPLE_2 = 10092, None
ANSWER_1, ANSWER_2 = None, None


def draw_grid(grid: dict) -> None:
    width, height = tuple(max(x) for x in zip(*grid.keys()))
    for x in range(width + 1):
        for y in range(height + 1):
            print(grid[(x, y)], end="")
        print()
    return None


def move_robot(grid, move):
    pos = next(k for k, v in grid.items() if v == "@")
    moves = {"<": (0, -1), ">": (0, 1), "^": (-1, 0), "v": (1, 0)}
    move = moves[move]

    next_pos = (pos[0] + move[0], pos[1] + move[1])

    # .
    if grid[next_pos] == ".":
        grid[next_pos] = "@"
        grid[pos] = "."

    # O
    elif grid[next_pos] == "O":
        next_points = [pos, next_pos]
        offset = 2
        while True:
            behind = (pos[0] + move[0] * offset, pos[1] + move[1] * offset)
            if grid[behind] == "O":
                next_points.append(behind)
                offset += 1
            if grid[behind] == ".":
                next_points.append(behind)
                break
            if grid[behind] == "#":
                next_points.append(behind)
                break
        if grid[next_points[-1]] != "#":
            for idx, behind in enumerate(next_points):
                match idx:
                    case 0:
                        grid[behind] = "."
                    case 1:
                        grid[behind] = "@"
                    case _:
                        grid[behind] = "O"
    return grid


def augment_grid(grid) -> dict:
    width, height = tuple(max(x) for x in zip(*grid.keys()))
    new_grid = {}
    for x in range(width + 1):
        count = 0
        for y in range(height + 1):
            match grid[(x, y)]:
                case "#":
                    new_grid[(x, count + y)] = "#"
                    new_grid[(x, count + y + 1)] = "#"
                    count += 1
                case "O":
                    new_grid[(x, count + y)] = "["
                    new_grid[(x, count + y + 1)] = "]"
                    count += 1
                case ".":
                    new_grid[(x, count + y)] = "."
                    new_grid[(x, count + y + 1)] = "."
                    count += 1
                case "@":
                    new_grid[(x, count + y)] = "@"
                    new_grid[(x, count + y + 1)] = "."
                    count += 1
    return new_grid


def calc_coordinate(grid):
    res = 0
    for k, v in grid.items():
        if v == "O":
            res += k[0] * 100 + k[1]
    return res


def parse(text: str) -> tuple[dict, str]:
    werehouse, moves = text.strip().split("\n\n")
    grid = {}
    for idx, line in enumerate(werehouse.splitlines()):
        for idy, i in enumerate(line):
            grid[(idx, idy)] = i
    moves = "".join(moves.splitlines())
    return grid, moves


def part1(data) -> int:
    grid, moves = data
    grid = dict(grid)
    for move in moves:
        grid = move_robot(grid, move)
    return calc_coordinate(grid)


def part2(data) -> int:
    # Work in progress: augment_grid() widens the warehouse, but pushing
    # the wide boxes isn't implemented yet.
    # grid, moves = data
    # draw_grid(augment_grid(grid))
    raise NotImplementedError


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
