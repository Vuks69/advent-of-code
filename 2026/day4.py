#!/usr/bin/python
from copy import deepcopy
from itertools import cycle

with open("2026/inputs/4.txt") as f:
    puzzle_input = f.read().splitlines()


def replace(s, n, i):
    return s[:i] + n + s[i + 1 :]


def part1(puzzle_input: list[str]):
    total_cost = 0
    for line in puzzle_input:
        for i in range(len(line)):  # for each possible cycle...
            barcode = deepcopy(line)  # make a copy of the barcode to edit ?'s
            instruc = barcode[: i + 1]  # get the instruction cycle
            incycle = cycle(instruc)
            for j in range(i + 1, len(barcode)):
                # scan rest of barcode after the initial cycle
                inst_t = incycle.__next__()
                if inst_t == barcode[j]:  # simple match, go next instruction
                    continue
                elif inst_t == "?":  # cycle has a ?, replace
                    instruc = replace(instruc, barcode[j], (j - 1 - i) % len(instruc))
                    incycle = cycle(instruc)
                    for k in range((j + 1) % len(instruc)):
                        incycle.__next__()
                elif barcode[j] == "?":  # tested_barcode has a ?, replace
                    barcode = replace(barcode, inst_t, j)
                else:  # no match, reset without adding cost
                    break
            else:  # will NOT be executed if the loop is stopped by a break statement
                break
        total_cost += i + 1
    return total_cost


def part2(puzzle_input):
    return part1(["".join(puzzle_input)])


print(part1(puzzle_input))
print(part2(puzzle_input))
