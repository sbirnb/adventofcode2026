from itertools import combinations
from typing import Iterable


def part1(input_: Iterable[str]) -> int:
    seen = set()
    count = 0
    for row, line in enumerate(input_):
        pairs = combinations((i for i, char in enumerate(line) if char == '#'), 2)
        for col1, col2 in pairs:
            count += (col1, col2, row - (col2 - col1)) in seen
            seen.add((col1, col2, row))
    return count


def part2(input_: Iterable[str]) -> int:
    count = 0
    points = {(row, col) for row, line in enumerate(input_) for col, char in enumerate(line) if char == '#'}
    for (row1, col1), (row2, col2) in map(sorted, combinations(points, 2)):
        if row2 < row1 or col2 <= col1:
            continue
        d_row = abs(row2 - row1)
        d_col = abs(col2 - col1)
        p3 = row1 + d_col, col1 - d_row
        p4 = row2 + d_col, col2 - d_row
        if p3 in points and p4 in points:
            count += p3 in points and p4 in points

    return count


if __name__ == '__main__':
    with open('inputs/d03.txt', 'r') as fi:
        print(part1(fi))

    with open('inputs/d03.txt', 'r') as fi:
        print(part2(fi))
