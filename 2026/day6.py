#!/usr/bin/python
with open("2026/inputs/6.txt") as f:
    puzzle_input = f.read().splitlines()


def construct_forward_star(puzzle_input) -> dict[int, set[int]]:
    forward_star: dict[int, set[int]] = {}
    for line in puzzle_input:  # init the forward star
        vertex, edges = line.split("-")
        forward_star[int(vertex)] = {int(e) for e in edges.split(",")}
    missing_edges = set()
    for s in forward_star.values():  # create the missing vertices
        for edge in s:
            if edge not in forward_star:
                missing_edges.add(edge)
    for e in missing_edges:
        forward_star[e] = set()
    for vertex in forward_star.keys():  # fill the missing edges
        for v, e in forward_star.items():
            if vertex in e:
                forward_star[vertex].add(v)
    return forward_star


def get_grid_size(
    forward_star: dict[int, set[int]], corners: set[int]
) -> tuple[int, int]:
    map_h = 2
    last = next(iter(corners))  # start from corner
    current = next(iter(forward_star[last]))  # corner neighbors are always borders
    while len(forward_star[current]) > 2:
        for next_neighbor in forward_star[current]:
            if next_neighbor == last or len(forward_star[next_neighbor]) == 4:
                continue
            map_h += 1
            last = current
            current = next_neighbor
            break
    return map_h, current


def manhattan_distance(forward_star: dict[int, set[int]], start: int, end: int):
    dist = {v: 10**6 for v in forward_star.keys()}
    dist[start] = 0
    q = [start]
    while len(q) > 0:
        cur = q.pop(0)
        for v in forward_star[cur]:
            if dist[cur] + 1 < dist[v]:
                dist[v] = dist[cur] + 1
                q.append(v)
    return dist[end]


def part1(puzzle_input: list[str]):
    forward_star = construct_forward_star(puzzle_input)
    corners = {vx for vx, ed in forward_star.items() if len(ed) == 2}
    corner = next(iter(corners))
    grid_size, next_corner = get_grid_size(forward_star, corners)
    d_corner_to_center = grid_size - 1
    for v in forward_star.keys():
        if (
            manhattan_distance(forward_star, corner, v) == d_corner_to_center
            and manhattan_distance(forward_star, next_corner, v) == d_corner_to_center
        ):
            return v


class Coordinates:
    x: int
    y: int
    d: int
    u: int
    v: int
    ub: set
    vb: set

    def __init__(self, x, y, d):
        self.x = x
        self.y = y
        self.d = d
        self.u = x + y
        self.v = x - y
        self.ub = set(range(self.u - d, self.u + d + 1))
        self.vb = set(range(self.v - d, self.v + d + 1))

    def contains(self, u: int, v: int):
        return max(abs(u - self.u), abs(v - self.v)) == self.d


def trilaterate(anchors: list[Coordinates]) -> list[tuple[int, int]]:
    valid_u = set.intersection(*(i.ub for i in anchors))
    valid_v = set.intersection(*(i.vb for i in anchors))
    return [
        ((u + v) // 2, (u - v) // 2)
        for u in valid_u
        for v in valid_v
        if (u + v) % 2 == 0 and all(a.contains(u, v) for a in anchors)
    ]


def part2(puzzle_input: list[str]):
    forward_star = construct_forward_star(puzzle_input)
    corners = {vx for vx, ed in forward_star.items() if len(ed) == 2}
    map_size, _ = get_grid_size(forward_star, corners)
    cd = map_size // 2

    known_vertices = [(1, 47, 30), (2, 29, 59), (3, 56, 35)]

    center_id = part1(puzzle_input)
    center_anchors = [
        Coordinates(x, y, manhattan_distance(forward_star, nid, center_id))
        for nid, x, y in known_vertices
    ]
    corner_measured = {
        c: [manhattan_distance(forward_star, c, v) for v, _, _ in known_vertices]
        for c in corners
    }

    corner_anchors = []
    for cx, cy in trilaterate(center_anchors):
        corner_coords = [
            (cx - cd, cy - cd),
            (cx + cd, cy - cd),
            (cx - cd, cy + cd),
            (cx + cd, cy + cd),
        ]
        matched = []
        for cid, measured in corner_measured.items():
            for x, y in corner_coords:
                if measured == [
                    abs(x - kx) + abs(y - ky) for _, kx, ky in known_vertices
                ]:
                    matched.append(
                        Coordinates(x, y, manhattan_distance(forward_star, cid, 2026))
                    )
                    break
        if len(matched) == 4:
            corner_anchors = matched
            break

    target_anchors = [
        Coordinates(x, y, manhattan_distance(forward_star, nid, 2026))
        for nid, x, y in known_vertices
    ] + corner_anchors

    return trilaterate(target_anchors)[0]


print(part1(puzzle_input))
print(part2(puzzle_input))
