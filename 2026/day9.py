#!/usr/bin/python
from enum import Enum, auto
from pprint import pprint

with open("2026/inputs/9.txt") as f:
    puzzle_input = f.read().splitlines()


class Cardinal(Enum):
    North = (0, -1)
    East = (1, 0)
    South = (0, 1)
    West = (-1, 0)


trace_costs = {
    "#": 0,
    ".": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}
conn_out = {
    "#": set(),
    ".": {d for d in Cardinal},
    "|": {Cardinal.North, Cardinal.South},
    "-": {Cardinal.West, Cardinal.East},
    "F": {Cardinal.East, Cardinal.South},
    "7": {Cardinal.West, Cardinal.South},
    "L": {Cardinal.North, Cardinal.East},
    "J": {Cardinal.North, Cardinal.West},
}
conn_in = {
    "#": set(),
    ".": {d for d in Cardinal},
    "|": {Cardinal.North, Cardinal.South},
    "-": {Cardinal.West, Cardinal.East},
    "F": {Cardinal.North, Cardinal.West},
    "7": {Cardinal.North, Cardinal.East},
    "L": {Cardinal.West, Cardinal.South},
    "J": {Cardinal.East, Cardinal.South},
}


class PCBElement:
    sym: str
    cost: int
    out: set[Cardinal]
    acc: set[Cardinal]
    pos: tuple[int]

    def __init__(self, s):
        self.sym = s
        self.cost = trace_costs[s]
        self.out = conn_out[s]
        self.acc = conn_in[s]

    def __repr__(self):
        return self.sym


def partial_rebuild(pcb: list[list[PCBElement]]) -> list[list[PCBElement]]:
    w = len(pcb[0])
    h = len(pcb)
    recheck = True
    while recheck:
        recheck = False
        for y in range(h):
            for x in range(w):
                if pcb[y][x].sym == ".":
                    available = set()
                    required = set()
                    for c in Cardinal:
                        dx, dy = c.value
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < len(pcb[0]) and 0 <= ny < len(pcb):
                            if c in pcb[ny][nx].acc:
                                available.add(c)
                                if pcb[ny][nx].sym != ".":
                                    required.add(c)
                    if len(required) == 2:
                        for s, c in conn_out.items():
                            if required == c:
                                pcb[y][x] = PCBElement(s)
                                recheck = True
                    if len(available) == 2:
                        for s, c in conn_out.items():
                            if available == c:
                                pcb[y][x] = PCBElement(s)
                                recheck = True
    return pcb


def get_print_cost(pcb: list[list[PCBElement]]) -> int:
    total_cost = 0
    for y in range(len(pcb)):
        for x in range(len(pcb[0])):
            factor = 1 + y + 1000 * x
            total_cost += factor * pcb[y][x].cost
    return total_cost


def part1(puzzle_input: list[str]):
    pcb = [[PCBElement(s) for s in line] for line in puzzle_input]
    pcb = partial_rebuild(pcb)
    return get_print_cost(pcb)


def part2(puzzle_input: list[str]):
    return "Try p2 again later, with edge list."


print(part1(puzzle_input))
print(part2(puzzle_input))
