#!/usr/bin/python
from itertools import cycle

with open("2026/inputs/2.txt") as f:
    puzzle_input = f.read().splitlines()


def part1(puzzle_input):
    distance = 0
    waypoints = cycle("roygbv")
    waypoints.__next__()

    for instruction in puzzle_input[0]:
        distance += 1
        while waypoints.__next__() != instruction:
            distance += 1
    return distance


def part2(puzzle_input: list[str]):
    distance = 1
    for i in "roygbv":
        # distance += 5 + 6 * (puzzle_input[0].count(i) - 1)
        distance += 6 * puzzle_input[0].count(i) - 1
    return distance


print(part1(puzzle_input))
print(part2(puzzle_input))
