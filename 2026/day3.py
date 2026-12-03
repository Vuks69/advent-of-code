#!/usr/bin/python
from dataclasses import dataclass

with open("2026/inputs/3.txt") as f:
    puzzle_input = f.read().splitlines()

tree = "#"


@dataclass
class Corner:
    x: int
    y: int

    def __le__(self, other):
        return self.x <= other.x and self.y <= other.y


def count_straight_squares(x, y, map_w, map_h, puzzle_input):
    total = 0
    for i in range(1, min(map_w - x, map_h - y)):
        if (
            puzzle_input[y][x + i] == tree
            and puzzle_input[y + i][x + i] == tree
            and puzzle_input[y + i][x] == tree
        ):
            total += 1
    return total


def count_angled_squares(x, y, map_w, map_h, puzzle_input):
    total = 0
    limit1 = Corner(0, 0)
    limit2 = Corner(map_w - 1, map_h - 1)
    # corner1 = Corner(x, y)
    corners = lambda a, b, c, d: (
        Corner(a + c, b + d),
        Corner(a + c - d, b + c + d),
        Corner(a - d, b + c),
    )
    for i in range(1, map_w - x):
        for j in range(1, map_h - y):
            corner2, corner3, corner4 = corners(x, y, i, j)
            if (
                limit1 <= corner2 <= limit2
                and limit1 <= corner3 <= limit2
                and limit1 <= corner4 <= limit2
                and puzzle_input[corner2.y][corner2.x] == tree
                and puzzle_input[corner3.y][corner3.x] == tree
                and puzzle_input[corner4.y][corner4.x] == tree
            ):
                total += 1
    return total


def part1(puzzle_input: list[str]) -> int:
    map_w: int = len(puzzle_input[0])
    map_h: int = len(puzzle_input)
    total: int = 0

    for y in range(map_h - 1):
        for x in range(map_w - 1):
            if puzzle_input[y][x] == tree:
                total += count_straight_squares(x, y, map_w, map_h, puzzle_input)
    return total


def part2(puzzle_input):
    map_w: int = len(puzzle_input[0])
    map_h: int = len(puzzle_input)
    total: int = 0

    for y in range(map_h - 1):
        for x in range(map_w - 1):
            if puzzle_input[y][x] == tree:
                total += count_straight_squares(x, y, map_w, map_h, puzzle_input)
                total += count_angled_squares(x, y, map_w, map_h, puzzle_input)
    return total


print(part1(puzzle_input))
print(part2(puzzle_input))
