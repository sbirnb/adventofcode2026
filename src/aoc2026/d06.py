from collections import defaultdict
from encodings.punycode import adapt
from functools import reduce
from itertools import count
from typing import Iterator, Sequence, Mapping, Collection, Set, Tuple


def parse_input(input_: Iterator[str]) -> Mapping[int, Set[int]]:
    graph = defaultdict(set)
    for line in input_:
        source_str, targets = line.split('-')
        source = int(source_str)
        for target in map(int, targets.split(',')):
            graph[source].add(target)
            graph[target].add(source)
    return graph


def part1(input_: Iterator[str]) -> int:
    graph = parse_input(input_)
    corners = [node for node, adjacent in graph.items() if len(adjacent) == 2]

    def traverse(node: int) -> Iterator[Set[int]]:
        seen = {node}
        boundary = {node}
        while boundary:
            boundary = reduce(set.union, map(graph.__getitem__, boundary)) - seen
            seen |= boundary
            yield boundary

    for boundaries in zip(*(traverse(corner) for corner in corners[:-1])):
        center = reduce(set.intersection, boundaries)
        if len(center) == 1:
            return next(iter(center))
    assert False, "oops"


def part2(input_: Iterator[str], target: int = 2026, c: Tuple[Tuple[int, int], Tuple[int, int], Tuple[int, int]] = ((47, 30), (29, 59), (56, 35))) -> str:
    p1, p2, p3 = c
    graph = parse_input(input_)

    corner = next(node for node, adjacent in graph.items() if len(adjacent) == 2)
    grid = [[corner, next(iter(graph[corner]))]]
    seen = set(grid[0])

    while True:
        next_ = next((node for node in graph[grid[-1][-1]] if len(graph[node]) < 4 and node not in seen), None)
        grid[-1].append(next_)
        seen.add(next_)
        if len(graph[next_]) == 2:
            break

    while len(seen) != len(graph):
        column = []
        for left in grid[-1]:
            next_, = graph[left] - seen
            column.append(next_)
            seen.add(next_)
        grid.append(column)
    coords = {val: (row, col) for row, vals in enumerate(grid) for col, val in enumerate(vals) if val in {1, 2, 3, target}}

    def remap(row: int, col: int, transpose: bool=False):
        r1, c1 = coords[1]
        r2, c2 = coords[2]
        y1, x1 = p1 if not transpose else reversed(p1)
        y2, x2 = p2 if not transpose else reversed(p2)
        return y1 + (row - r1) * (y2 - y1) // (r2 - r1), x1 + (col - c1) * (x2 - x1) // (c2 - c1)

    if remap(*coords[3]) == p3:
        return ','.join(map(str, remap(*coords[target])))
    elif remap(*coords[3], True) == p3:
        return ','.join(map(str, remap(*coords[target])))
    assert False, 'Oops'


if __name__ == '__main__':
    with open('inputs/d06.txt', 'r') as fi:
        print(part1(fi))
    with open('inputs/d06.txt', 'r') as fi:
        print(part2(fi))
