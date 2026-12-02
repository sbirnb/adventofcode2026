from itertools import pairwise, chain
from typing import Iterator, Counter

OFFSET = {color: offset for offset, color in enumerate('roygbv')}


def get_dist(o1: int, o2: int) -> int:
    return o2 - o1 if o2 > o1 else 6 - o1 + o2


def part1(input_: Iterator[str]) -> int:
    dist = 0
    for o1, o2 in pairwise(chain([0], map(OFFSET.__getitem__, next(input_).strip()))):
        dist += get_dist(o1, o2)
    return dist


def part2(input_: Iterator[str]) -> int:
    counts = Counter(map(OFFSET.__getitem__, next(input_).strip()))
    current = 0
    dist = 0
    while counts:
        next_ = max(counts, key=lambda offset: get_dist(current, offset))
        count = counts.pop(next_)
        dist += get_dist(current, next_) + 6 * (count - 1)
        current = next_
    return dist


if __name__ == '__main__':
    with open('inputs/d02.txt', 'r') as fi:
        print(part1(fi))
    with open('inputs/d02.txt', 'r') as fi:
        print(part2(fi))
