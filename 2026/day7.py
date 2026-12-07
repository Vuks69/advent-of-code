#!/usr/bin/python
from dataclasses import dataclass
from enum import Enum, auto
from sympy import *

with open("2026/inputs/7.txt") as f:
    puzzle_input = f.read().splitlines()


class Reftype(Enum):
    EXACT = auto()
    RELATIVE = auto()
    INTERPOLATED = auto()


@dataclass
class Coordinates:
    name: str | None
    reftype: Reftype
    locations: dict[str, Coordinates]
    x: int | None = None
    y: int | None = None
    ref1: str | None = None
    ref2: str | None = None

    def exact(self):
        match self.reftype:
            case Reftype.EXACT:
                return self
            case Reftype.RELATIVE:
                return self + self.locations[self.ref1].exact()
            case Reftype.INTERPOLATED:
                return (
                    self.locations[self.ref1].exact()
                    + self.locations[self.ref2].exact()
                ) / 2

    def uncertain_refs(self):
        match self.reftype:
            case Reftype.EXACT:
                return set()
            case Reftype.RELATIVE:
                if self.ref1 not in self.locations:
                    return {self.ref1}
                return self.locations[self.ref1].uncertain_refs()
            case Reftype.INTERPOLATED:
                ret = set()
                if self.ref1 not in self.locations:
                    ret.add(self.ref1)
                else:
                    ret = ret.union(self.locations[self.ref1].uncertain_refs())
                if self.ref2 not in self.locations:
                    ret.add(self.ref2)
                else:
                    ret = ret.union(self.locations[self.ref2].uncertain_refs())
                return ret

    def build_equations(self) -> tuple[Eq, Eq]:
        match self.reftype:
            case Reftype.EXACT:
                x = Eq(Symbol(f"{self.name}x"), self.x)
                y = Eq(Symbol(f"{self.name}y"), self.y)
            case Reftype.RELATIVE:
                x = Eq(Symbol(f"{self.name}x"), self.x + Symbol(f"{self.ref1}x"))
                y = Eq(Symbol(f"{self.name}y"), self.y + Symbol(f"{self.ref1}y"))
            case Reftype.INTERPOLATED:
                x = Eq(
                    Symbol(f"{self.name}x"),
                    (Symbol(f"{self.ref1}x") + Symbol(f"{self.ref2}x")) / 2,
                )
                y = Eq(
                    Symbol(f"{self.name}y"),
                    (Symbol(f"{self.ref1}y") + Symbol(f"{self.ref2}y")) / 2,
                )
        return x, y

    def __add__(self, other: Coordinates):
        return Coordinates(
            None, Reftype.EXACT, self.locations, self.x + other.x, self.y + other.y
        )

    def __truediv__(self, other: int):
        return Coordinates(
            None, Reftype.EXACT, self.locations, self.x // other, self.y // other
        )


def relative_locations(instructions: list[str]) -> dict[str, Coordinates]:
    locations: dict[str, Coordinates] = {}
    for line in instructions:
        if " is at " in line:
            # NAME is at POSITION
            name, _, _, pos = line.split(" ")
            x, y = [int(i) for i in pos.split(",")]
            locations[name] = Coordinates(name, Reftype.EXACT, locations, x, y)
        elif " from " in line:
            # NAME is RELPOS from REFERENCE
            name, _, rel, _, ref = line.split(" ")
            x, y = [int(i) for i in rel.split(",")]
            locations[name] = Coordinates(name, Reftype.RELATIVE, locations, x, y, ref)
        elif " is between " in line:
            # NAME is between REF1 and REF2
            name, _, _, ref1, _, ref2 = line.split(" ")
            locations[name] = Coordinates(
                name, Reftype.INTERPOLATED, locations, ref1=ref1, ref2=ref2
            )
    return locations


def get_equations(instructions: list[str]) -> list[Eq]:
    eqns = []
    for line in instructions:
        if " is at " in line:
            # NAME is at POSITION
            name, _, _, pos = line.split(" ")
            x, y = [int(i) for i in pos.split(",")]
            eqns += [Eq(Symbol(f"{name}x"), x), Eq(Symbol(f"{name}y"), y)]
        elif " from " in line:
            # NAME is RELPOS from REFERENCE
            name, _, rel, _, ref = line.split(" ")
            dx, dy = [int(i) for i in rel.split(",")]
            eqns += [
                Eq(Symbol(f"{name}x"), Symbol(f"{ref}x") + dx),
                Eq(Symbol(f"{name}y"), Symbol(f"{ref}y") + dy),
            ]
        elif " is between " in line:
            # NAME is between REF1 and REF2
            name, _, _, ref1, _, ref2 = line.split(" ")
            eqns += [
                Eq(
                    Symbol(f"{name}x"),
                    (Symbol(f"{ref1}x") + Symbol(f"{ref2}x")) / 2,
                ),
                Eq(
                    Symbol(f"{name}y"),
                    (Symbol(f"{ref1}y") + Symbol(f"{ref2}y")) / 2,
                ),
            ]
    return eqns


def part1(puzzle_input: list[str]):
    locations = relative_locations(puzzle_input)
    target = locations["SHOVEL"].exact()
    return f"{target.x},{target.y}"


def part2(puzzle_input: list[str]):
    eqns = get_equations(puzzle_input)
    exprs = [eq.lhs - eq.rhs for eq in eqns]
    symbols = sorted(
        set().union(*(expr.free_symbols for expr in exprs)),
        key=str,
    )
    solutions = linsolve(exprs, symbols)
    solution = next(iter(solutions))
    values = dict(zip(symbols, solution))
    x, y = values.get(Symbol("Xx")), values.get(Symbol("Xy"))
    return f"{x},{y}"


print(part1(puzzle_input))
print(part2(puzzle_input))
