import re
from itertools import count
from math import sqrt, ceil
from typing import Iterator, Tuple


def parse_input(input_: Iterator[str]) -> Tuple[str, int, int]:
    return re.match(r'Seed: (\w+)', next(input_)).group(1), \
          int(re.match(r'Password start: (\d+)', next(input_)).group(1)), \
          int(re.match(r'Password length: (\d+)', next(input_)).group(1))


def part1(input_: Iterator[str]) -> str:
    seed, start, length = parse_input(input_)
    li = list(seed)
    for i in count():
        li.extend(reversed(li[i:2*i + 1]))
        if len(li) > start + length:
            return ''.join(li[start - 1:start + length - 1])


def part2(input_: Iterator[str]) -> str:
    seed, start, length = parse_input(input_)
    start += 100000000000000

    def get_parent(index: int) -> int:
        index -= len(seed) - 1
        iteration_added = ceil((-1 + sqrt(1 + 8 * index)) / 2)
        iteration_offset = (iteration_added * (iteration_added + 1)) // 2 - 1
        index_offset = iteration_offset - index
        return iteration_added + index_offset

    def get_value_at(index: int) -> str:
        while index >= len(seed):
            index = get_parent(index)
        return seed[index]

    return ''.join(get_value_at(index) for index in range(start - 1, start + length - 1))



if __name__ == '__main__':
    with open('inputs/d08.txt', 'r') as fi:
        print(part1(fi))
    with open('inputs/d08.txt', 'r') as fi:
        print(part2(fi))