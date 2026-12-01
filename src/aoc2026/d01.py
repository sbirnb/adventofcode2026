from collections import Counter
from functools import reduce
import heapq
from typing import Iterator


def part1(input_: Iterator[str]) -> int:
    counts = ((cnt, v) for v, cnt in Counter(map(int, input_)).items())
    return reduce((lambda product, c2: product * c2[1]), heapq.nlargest(3, counts), 1)


def part2(input_: Iterator[str]) -> int:
    counts = ((-cnt, v) for v, cnt in Counter(map(int, input_)).items())
    return reduce((lambda product, c2: product * c2[1]), heapq.nlargest(3, counts), 1)


if __name__ == '__main__':
    with open('inputs/d01.txt', 'r') as fi:
        print(part1(fi))
    with open('inputs/d01.txt', 'r') as fi:
        print(part2(fi))