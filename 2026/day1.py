#!/usr/bin/python
with open("2026/inputs/1.txt") as f:
    puzzle_input = f.read().splitlines()


def naive(pi, f):
    iarr = [int(i) for i in pi]
    iset = set(iarr)
    icounts = {i: iarr.count(i) for i in iset}
    v1 = f(list(icounts.items()), key=lambda x: x[1])[0]
    del icounts[v1]
    v2 = f(list(icounts.items()), key=lambda x: x[1])[0]
    del icounts[v2]
    v3 = f(list(icounts.items()), key=lambda x: x[1])[0]
    return v1 * v2 * v3


def part1(puzzle_input):
    """What do you get if you multiply together the three IDs which appear most often?"""
    return naive(puzzle_input, max)


def part2(puzzle_input):
    """What do you get if you multiply together the three IDs which appear least often?"""
    return naive(puzzle_input, min)


def smart(pi, s: slice):
    import numpy as np

    iarr = [int(i) for i in pi]
    arr = np.array(sorted(set(iarr)))
    h = np.histogram(iarr, bins=arr)
    return arr[np.argsort(h[0][:-1])[s]].prod()


def part1v2(puzzle_input):
    """What do you get if you multiply together the three IDs which appear most often?"""
    return smart(puzzle_input, slice(-3, None))


def part2v2(puzzle_input):
    """What do you get if you multiply together the three IDs which appear least often?"""
    return smart(puzzle_input, slice(3))


print(part1(puzzle_input))
print(part1v2(puzzle_input))
print(part2(puzzle_input))
print(part2v2(puzzle_input))
