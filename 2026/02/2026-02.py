#!/usr/bin/env python3

import sys
from itertools import pairwise
from pathlib import Path

filepath = Path(__file__)
test_filename = filepath.stem + '.txt'
test_filepath = filepath.parent / test_filename
part_one_answer = 3645
part_two_answer = 5887


def parse(input_path: Path) -> str:
    return input_path.read_text().strip()


def get_next(prev: str, nxt: str) -> int:
    init = { 'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5 }
    value = init[nxt] - init[prev]
    return value if value > 0 else value + 6


def part_one(line: str) -> int:
    return sum(get_next(prev, nxt) for prev, nxt in pairwise('r' + line))


def part_two(line: str) -> int:
    sorted_line = ''.join(sorted(line, key=lambda x: 'rvbgyo'.find(x)))
    return part_one(sorted_line)


if __name__ == '__main__':
    paths = [test_filename] if len(sys.argv) <= 1 else sys.argv[1:]

    for path_str in paths:
        print(f"\n{path_str}:")
        puzzle_input = parse(Path(path_str))

        part_one_actual = part_one(puzzle_input)
        part_two_actual = part_two(puzzle_input)

        result_one = '\u2705 ' if part_one_actual == part_one_answer else '\u274c '
        result_two = '\u2705 ' if part_two_actual == part_two_answer else '\u274c '

        print(result_one, 'Part One:', part_one_actual)
        print(result_two, 'Part Two:', part_two_actual)
