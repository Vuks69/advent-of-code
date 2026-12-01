#!/usr/bin/python
with open("2026/inputs/1.txt") as f:
    puzzle_input = f.read().splitlines()

def get_f_common_id(d: dict, f: function):
    return f(list(d.items()), key=lambda x: x[1])[0]

def part1(puzzle_input):
    """What do you get if you multiply together the three IDs which appear most often?"""
    iarr = [int(i) for i in puzzle_input]
    iset = set(iarr)
    icounts = {
        i: iarr.count(i) for i in iset
    }
    v1 = get_f_common_id(icounts, max)
    del icounts[v1]
    v2 = get_f_common_id(icounts, max)
    del icounts[v2]
    v3 = get_f_common_id(icounts, max)
    return v1 * v2 * v3


def part2(puzzle_input):
    """What do you get if you multiply together the three IDs which appear least often?"""
    iarr = [int(i) for i in puzzle_input]
    iset = set(iarr)
    icounts = {
        i: iarr.count(i) for i in iset
    }
    v1 = get_f_common_id(icounts, min)
    del icounts[v1]
    v2 = get_f_common_id(icounts, min)
    del icounts[v2]
    v3 = get_f_common_id(icounts, min)
    return v1 * v2 * v3


print(part1(puzzle_input))
print(part2(puzzle_input))
