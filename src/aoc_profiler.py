import argparse
import re
from typing import Sequence, Iterator, Callable, Iterable, Any, Tuple
from timeit import timeit
from importlib import import_module
from os import listdir
from tabulate import tabulate
import platform
import cpuinfo


def profile_solutions():
    parser = argparse.ArgumentParser()
    parser.add_argument('--samples', type=int, default=10)
    parser.add_argument('--parts', nargs='*', type=int, default=[1, 2], choices=[1, 2])
    parser.add_argument('--days', type=int, nargs='*')
    parser.add_argument('--inputs', type=str, default='inputs/')
    parser.add_argument('--output', type=str, default='README.md')

    args = parser.parse_args()

    samples = args.samples

    days = args.days or get_all_days()
    parts = args.parts

    inputs = tuple(get_input(day, args.inputs) for day in days)
    solutions = tuple(tuple(get_solution(day, part) for part in parts) for day in days)

    times = []

    for day, day_solutions, input_ in zip(days, solutions, inputs):
        print(f'Running for day {day}')
        results = [profile_solution(samples, solution, input_) for solution in day_solutions]
        day_times = [t * 1000 for t, v in results]
        for p, (t, v) in zip(parts, results):
            print(f'Part {p}: {v} ({t * 100:.04f} ms)')
        times.append({'Day': day, **{f'Part {part}': t for part, t in zip(parts, day_times)}, 'Total': sum(day_times)})

    times.append({'Day': 'All', **{h: sum(row[h] for row in times) for h in (*(f'Part {p}' for p in parts), 'Total')}})

    with open(args.output, 'w') as fi:
        fi.write(f'''
# Solution Runtimes (in ms)

**Cpu**: {cpuinfo.get_cpu_info()['brand_raw']}

**Samples**: {samples}

{tabulate(times, headers='keys', tablefmt='pipe')}

        ''')


def get_solution(day: int, part: int) -> Callable[[Iterator[str]], Any]:
    day_module = import_module(f'aoc2026.d{str(day).rjust(2, '0')}')
    return getattr(day_module, f'part{part}')


def get_input(day: int, input_root: str) -> Sequence[str]:
    with open(f'{input_root}/d{str(day).rjust(2, '0')}.txt') as fi:
        return tuple(fi)


def get_all_days() -> Sequence[int]:
    import aoc2026
    return sorted(int(match.group(1)) for day in listdir(aoc2026.__path__[0]) if (match := re.match(r'd(\d+)', day)))


def profile_solution(samples: int, solution: Callable[[Iterator[str]], int], input_: Iterable[str]) -> Tuple[float, Any]:

    class Wrapper:

        def __init__(self):
            self.results = []

        def __call__(self):
            self.results.append(solution(iter(input_)))

    wrapper = Wrapper()
    elapsed = timeit(wrapper, number=samples)
    if len(wrapper.results) == 0 or not all(result == wrapper.results[0] for result in wrapper.results):
        raise ValueError('Got inconsistent results', wrapper.results)
    return elapsed / samples, wrapper.results[0]


if __name__ == '__main__':
    profile_solutions()