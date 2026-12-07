import re
from collections import defaultdict
from typing import Iterator, Any, Sequence, Tuple
import numpy as np


def parse_input(input_: Iterator[str]) -> Iterator[Tuple[str, str, Sequence[Any]]]:
    for line in input_:
        target, at_x, at_y, from_x, from_y, from_node, between1, between2 = re.match(r'(\w+) is (?:at (\d+),(\d+)|\+?(-?\d+),\+?(-?\d+) from (\w+)|between (\w+) and (\w+))', line).groups()
        if at_x is not None:
            yield 'AT', target, (int(at_x), int(at_y))
        elif from_x is not None:
            yield 'FROM', target, (from_node, int(from_x), int(from_y))
        elif between1 is not None:
            yield 'BETWEEN', target, (between1, between2)


def part1(input_: Iterator[str]) -> str:
    positions = dict()
    hints = defaultdict(list)
    for hint_type, target, data in parse_input(input_):
        if hint_type == 'AT':
            positions[target] = data
        else:
            hints[target].append((hint_type, data))

    def get_position(target_: str) -> Tuple[int, int]:
        if target_ in positions:
            return positions[target_]
        for hint_type, data in hints[target_]:
            if hint_type == 'BETWEEN':
                (x1, y1), (x2, y2) = map(get_position, data)
                positions[target_] = (x1 + x2) // 2, (y1 + y2) // 2
                return positions[target_]
            elif hint_type == 'FROM':
                x, y = get_position(data[0])
                dx, dy = data[1:]
                positions[target_] = x + dx, y + dy
                return positions[target_]

    return ','.join(map(str, get_position('SHOVEL')))


def part2(input_: Iterator[str]) -> str:

    hints = tuple(parse_input(input_))
    ids = dict()

    for hint_type, target, data in hints:
        vars = [target]
        if hint_type == 'BETWEEN':
            vars.extend(data)
        elif hint_type == 'FROM':
            vars.append(data[0])
        for var in vars:
            if var not in ids:
                ids[var] = len(ids)

    x_coeffs = []
    x_consts = []
    y_coeffs = []
    y_consts = []

    for hint_type, target, data in hints:
        x_c = [0] * len(ids)
        y_c = [0] * len(ids)
        if hint_type == 'AT':
            x_c[ids[target]] = y_c[ids[target]] = 1
            x_consts.append(data[0])
            y_consts.append(data[1])
        elif hint_type == 'FROM':
            source, dx, dy = data
            x_c[ids[source]] = y_c[ids[source]] = 1
            x_c[ids[target]] = y_c[ids[target]] = -1
            x_consts.append(-dx)
            y_consts.append(-dy)
        elif hint_type == 'BETWEEN':
            for source in data:
                x_c[ids[source]] = y_c[ids[source]] = .5
            x_c[ids[target]] = y_c[ids[target]] = -1
            x_consts.append(0)
            y_consts.append(0)
        x_coeffs.append(x_c)
        y_coeffs.append(y_c)

    return f'{round(np.linalg.lstsq(np.array(x_coeffs), np.array(x_consts))[0][ids['X']])},{round(np.linalg.lstsq(np.array(y_coeffs), np.array(y_consts))[0][ids['X']])}'


if __name__ == '__main__':
    with open('inputs/d07.txt', 'r') as fi:
        print(part1(fi))
    with open('inputs/d07.txt', 'r') as fi:
        print(part2(fi))
