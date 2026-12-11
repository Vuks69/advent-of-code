#!/usr/bin/python
from collections import deque

with open("2026/inputs/11.txt") as f:
    puzzle_input = f.read().splitlines()


def get_item_id(program: list[str], location: int) -> int:
    acc = location
    for line in program:
        comps = line.split(" ")
        l, _, r, *gate = comps[2:]
        if gate:
            c, v = gate[2:]
            c = int.__lt__ if c == "<" else int.__gt__
            if not c(acc, int(v)):
                continue
        acc = acc + int(r) if l == "acc" else int(l) - acc
    return acc


def part1(puzzle_input: list[str], id):
    return get_item_id(puzzle_input, id)


def merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    new_ranges = []
    rs = deque(sorted(ranges, key=lambda x: x[0]))
    while rs:
        start, end = rs.popleft()
        while rs:
            next_start, next_end = rs[0]
            if next_start <= end + 1:  # overlap detected
                end = max(end, next_end)
                rs.popleft()
            else:  # no overlap, no need to check further ranges
                break
        # next range is separate from current or there is no next range
        new_ranges.append((start, end))
    return new_ranges


def get_location_ids_ranged(program: list[str], item: int) -> list[tuple[int, int]]:
    program_r = program[::-1]  # go in reverse
    acc_ranges = [(item, item)]  # inclusive
    for line in program_r:
        comps = line.split(" ")
        next_ranges = []
        for rs, re in acc_ranges:
            l, f, r, *gate = comps[2:]
            if l == "acc":  # acc + c
                r = int(r)
                ns, ne = (rs - r, re - r)
            else:  # c - acc
                l = int(l)
                ns, ne = (l - re, l - rs)
            if gate:
                # split into skipped and executed branches
                c, v = gate[2:]
                v = int(v)
                if c == "<":
                    # executed branch: x < v
                    executed = (ns, min(ne, v - 1))
                    if executed[0] <= executed[1]:
                        next_ranges.append(executed)
                    # skipped branch: x >= v
                    skipped = (max(rs, v), re)
                    if skipped[0] <= skipped[1]:
                        next_ranges.append(skipped)
                else:
                    # executed branch: x > v
                    executed = (max(ns, v + 1), ne)
                    if executed[0] <= executed[1]:
                        next_ranges.append(executed)
                    # skipped branch: x <= v
                    skipped = (rs, min(re, v))
                    if skipped[0] <= skipped[1]:
                        next_ranges.append(skipped)
            else:
                next_ranges.append((ns, ne))
        acc_ranges = merge_ranges(next_ranges)
    return acc_ranges


def part2(puzzle_input: list[str]):
    ranges = get_location_ids_ranged(puzzle_input, 2026)
    return sum([abs(re - rs) + 1 for rs, re in ranges])


print(part1(puzzle_input, 2026))
print(part2(puzzle_input))
