#!/usr/bin/python
from copy import deepcopy
from functools import reduce
from pprint import pprint
import heapq

with open("2026/inputs/10.txt") as f:
    puzzle_input = f.read().splitlines()


walkable_objects = "@.S"
U = (0, -1)
D = (0, 1)
L = (-1, 0)
R = (1, 0)


def get_adjacency_lists(region) -> dict[tuple[int, int], set[tuple[int, int]]]:
    h = len(region)
    w = len(region[0])
    adjacency_lists: dict[tuple[int, int], set[tuple[int, int]]] = {}
    for y in range(1, h - 1):  # skip top and bottom row
        for x in range(1, w - 1):  # skip left and right wall
            if region[y][x] in walkable_objects:
                adjacency_lists[(x, y)] = set()
                for dx, dy in [U, D, L, R]:
                    if region[y + dy][x + dx] in walkable_objects:
                        adjacency_lists[(x, y)].add((x + dx, y + dy))
    return adjacency_lists


def manhattan_distances(
    adjacency_lists: dict[tuple[int, int], set[tuple[int, int]]],
    start: tuple[int, int],
):
    dist: dict[tuple[int, int], int] = {v: 10**6 for v in adjacency_lists.keys()}
    dist[start] = 0
    queue = [start]
    while len(queue) > 0:
        cur = queue.pop(0)
        for v in adjacency_lists[cur]:
            if dist[cur] + 1 < dist[v]:
                dist[v] = dist[cur] + 1
                queue.append(v)
    dist = {k: v for k, v in dist.items() if v != 10**6}
    return dist


def solve_region(region: list[str]) -> int:
    h = len(region)
    w = len(region[0])
    bot_positions = [(x, 1) for x in range(1, w - 1) if region[1][x] == "@"]
    goal_positions = [(x, h - 2) for x in range(1, w - 1) if region[h - 2][x] == "S"]
    bot_goal_pairs = set(zip(bot_positions, goal_positions))
    adjacency_lists = get_adjacency_lists(region)
    return sum(
        [
            manhattan_distances(adjacency_lists, bot)[goal]
            for bot, goal in bot_goal_pairs
        ]
    )


def part1(puzzle_input: list[str]):
    if puzzle_input[-1] != "":
        puzzle_input.append("")
    regions: list[list[str]] = []
    j = 0
    for i in range(len(puzzle_input)):
        if puzzle_input[i] == "":
            regions.append(puzzle_input[j:i])
            j = i + 1
    answer = reduce(int.__mul__, [solve_region(region) for region in regions])
    return answer


def transition(
    region: list[str], state: list[tuple[int, int]], direction: tuple[int, int]
):
    new_state = list(deepcopy(state))
    dx, dy = direction
    for i in range(len(state)):
        x, y = state[i]
        if region[y + dy][x + dx] in walkable_objects:
            new_state[i] = (x + dx, y + dy)
    return tuple(new_state)


def heuristic(state, goal_distances) -> int:
    return max([goal_distances[i][state[i]] for i in goal_distances.keys()])


def parallel_a_star(
    region,
    goal_distances: dict[int, dict[tuple[int, int], int]],
    start_state: list[tuple[int, int]],
):
    h_start = heuristic(start_state, goal_distances)
    g = 0
    min_heap = []
    heapq.heapify(min_heap)
    heapq.heappush(min_heap, (h_start, g, start_state))
    best_g = {start_state: g}
    while min_heap:
        f, g, state = heapq.heappop(min_heap)
        if heuristic(state, goal_distances) == 0 or f == g:
            return g
        if g > best_g[state]:
            continue
        for d in [U, D, L, R]:
            next_state = transition(region, state, d)
            next_g = g + 1
            if next_state not in best_g or next_g < best_g[next_state]:
                best_g[next_state] = next_g
                next_h = heuristic(next_state, goal_distances)
                heapq.heappush(min_heap, (next_g + next_h, next_g, next_state))


def solve_region_broadcast(region: list[str]) -> int:
    h = len(region)
    w = len(region[0])
    adjacency_lists = get_adjacency_lists(region)
    bot_positions = tuple([(x, 1) for x in range(1, w - 1) if region[1][x] == "@"])
    goal_positions = tuple(
        [(x, h - 2) for x in range(1, w - 1) if region[h - 2][x] == "S"]
    )
    goal_distances = {
        i: manhattan_distances(adjacency_lists, goal)
        for i, goal in enumerate(goal_positions)
    }
    return parallel_a_star(region, goal_distances, bot_positions)


def part2(puzzle_input: list[str]):
    if puzzle_input[-1] != "":
        puzzle_input.append("")
    regions: list[list[str]] = []
    j = 0
    for i in range(len(puzzle_input)):
        if puzzle_input[i] == "":
            regions.append(puzzle_input[j:i])
            j = i + 1
    return reduce(int.__mul__, [solve_region_broadcast(region) for region in regions])


pprint(part1(puzzle_input))
pprint(part2(puzzle_input))
