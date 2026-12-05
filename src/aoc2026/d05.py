from typing import Iterator, Callable
import re
from operator import mul, floordiv


def parse_input(input_: Iterator[str]) -> Iterator[Callable[[int], int]]:
    for append, op_char, op_val, sub_v1, sub_v2, u_op in re.findall(re.compile(r'\[(\d+)]|\[([*/])(\d+)]|(\d+)->(\d+)|\[([a-z]+)]'), next(input_)):
        if append:
            yield lambda x, v=int(append): x * 10 + v
        elif op_char:
            op = {'*': mul, '/': floordiv}[op_char]
            yield lambda x, op=op, v=int(op_val): op(x, v)
        elif sub_v1:
            yield lambda x, sub_v1=sub_v1, sub_v2=sub_v2: int(str(x).replace(sub_v1, sub_v2))
        elif u_op:
            yield {'oct': (lambda x: int(oct(x)[2:])), 'bksp': (lambda x: int(str(x)[:-1] or '0'))}[u_op]


def part1(input_: Iterator[str]) -> int:
    ops = tuple(parse_input(input_))
    reachable = {0}
    queue = [0]
    for _ in range(3):
        for _ in range(len(queue)):
            v = queue.pop(0)
            for op in ops:
                if (w := op(v)) not in reachable:
                    reachable.add(w)
                    queue.append(w)
    return sum(reachable)


def part2(input_: Iterator[str]) -> int:
    ops = tuple(lambda x, op=op: y if (y := op(x)) < 10000 else x for op in parse_input(input_))
    reachable = {0}
    queue = [0]
    while queue:
        v = queue.pop(0)
        for op in ops:
            if (w := op(v)) not in reachable:
                reachable.add(w)
                queue.append(w)
    return sum(reachable)


if __name__ == '__main__':
    with open('inputs/d05.txt', 'r') as fi:
        print(part1(fi))
    with open('inputs/d05.txt', 'r') as fi:
        print(part2(fi))