from collections import Counter
import heapq
from typing import Iterator
from math import prod


def part1(input_: Iterator[str]) -> int:
    return prod(v for v, _ in heapq.nlargest(3, Counter(map(int, input_)).items(), key=lambda x: x[1]))


def part2(input_: Iterator[str]) -> int:
    return prod(v for v, _ in heapq.nsmallest(3, Counter(map(int, input_)).items(), key=lambda x: x[1]))


if __name__ == '__main__':
    with open('inputs/d01.txt', 'r') as fi:
        print(part1(fi))
    with open('inputs/d01.txt', 'r') as fi:
        print(part2(fi))
