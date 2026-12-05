#!/usr/bin/python
with open("2026/inputs/5.txt") as f:
    puzzle_input = f.read().splitlines()


def compute(*combination: list[str], digits: int = None, startval=0) -> int:
    value = startval
    for button in combination:
        if "*" in button:
            nv = value * int(button[2])
            if digits == None or nv < 10**digits:
                value = nv
        elif "/" in button:
            value = value // int(button[2])
        elif "->" in button:
            value = int(str(value).replace(button[1], button[4]))
        elif button == "[oct]":
            nv = int(oct(value)[2:])
            if digits == None or nv < 10**digits:
                value = nv
        elif button == "[bksp]":
            value = int(str(value)[:-1] or 0)
        else:  # [A]
            nv = value * 10 + int(button[1])
            if digits == None or nv < 10**digits:
                value = nv
    return value


def recurse_combinations(buttons: list[str], v: int, numbers: set[int]):
    """Bonus solution - hits recursion limits at digits >= 4"""
    for b in buttons:
        cv = compute(b, digits=4, startval=v)
        if cv == v or cv in numbers:
            continue
        numbers.add(cv)
        recurse_combinations(buttons, cv, numbers)


def iterate_combinations(buttons):
    numbers = {0}
    to_compute = {0}
    while len(to_compute) > 0:
        computed = set()
        for n in to_compute:
            for b in buttons:
                computed.add(compute(b, digits=4, startval=n))
        to_compute = computed - numbers
        numbers = numbers.union(computed)
    return numbers


def part1(puzzle_input: list[str]):
    buttons = puzzle_input[0].rsplit(" ")
    numbers: set[int] = set()
    for i in buttons:
        numbers.add(compute(i))
        for j in buttons:
            numbers.add(compute(i, j))
            for k in buttons:
                numbers.add(compute(i, j, k))
    return sum(numbers)


def part2(puzzle_input: list[str]):
    buttons = puzzle_input[0].rsplit(" ")
    numbers = iterate_combinations(buttons)
    return sum(numbers)


print(part1(puzzle_input))
print(part2(puzzle_input))
