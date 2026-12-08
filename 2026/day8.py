#!/usr/bin/python
from math import sqrt, ceil

with open("2026/inputs/8.txt") as f:
    puzzle_input = f.read().splitlines()


def generate_password(seed, p_start, p_len):
    password = seed
    N = 1
    while len(password) < p_start + p_len:
        password += password[N - 1 : 2 * N - 1][::-1]
        N += 1
    return password[p_start : p_start + p_len]


def pw_at_index(seed, idx):
    s = len(seed) - 1
    while idx > s:
        k = idx - s
        N = ceil((sqrt(1 + 8 * k) - 1) / 2)
        m = N * (N + 1) // 2
        idx = N - 1 + m - k
    return seed[idx]


def part1(puzzle_input: list[str]):
    p_seed = puzzle_input[0].split(" ")[1]
    p_start = int(puzzle_input[1].split(" ")[2]) - 1
    p_len = int(puzzle_input[2].split(" ")[2])
    return generate_password(p_seed, p_start, p_len)


def part2(puzzle_input: list[str]):
    seed = puzzle_input[0].split(" ")[1]
    strt = int(puzzle_input[1].split(" ")[2]) - 1 + 10**14
    plen = int(puzzle_input[2].split(" ")[2])
    return "".join([pw_at_index(seed, strt + i) for i in range(plen)])


print(part1(puzzle_input))
print(part2(puzzle_input))
