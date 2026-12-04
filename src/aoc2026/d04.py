from typing import Iterator


def get_smallest(barcode: str) -> int:

    def check(seq: Iterator[str]) -> bool:
        c = next(seq, None)
        return c is None or all(v == c for v in seq)

    def try_length(length: int, barcode: str) -> bool:
        return all(check(c for c in barcode[i::length] if c != '?') for i in range(length))

    return next((length for length in range(1, len(barcode)) if try_length(length, barcode)), len(barcode))


def part1(input_: Iterator[str]) -> int:
    return sum(get_smallest(line.strip()) for line in input_)


def part2(input_: Iterator[str]) -> int:
    return get_smallest(''.join(line.strip() for line in input_))


if __name__ == '__main__':
    with open('inputs/d04.txt', 'r') as fi:
        print(part1(fi))
    with open('inputs/d04.txt', 'r') as fi:
        print(part2(fi))