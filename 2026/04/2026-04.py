#!/usr/bin/env python3

import sys
from pathlib import Path

filepath = Path(__file__)
test_filename = filepath.stem + '.txt'
test_filepath = filepath.parent / test_filename
part_one_answer = 7973
part_two_answer = 1919


def parse(input_path: Path) -> list[str]:
    return input_path.read_text().strip().split('\n')


def try_mask(pattern: str, length: int) -> bool:
    mask = ['?'] * length
    i = 0

    for char in pattern:
        if char != '?':
            if mask[i] == '?':
                mask[i] = char
            elif mask[i] != char:
                return False
        i = (i + 1) % length

    return True


def get_min_mask(pattern: str) -> int:
    for i in range(1, len(pattern)):
        if try_mask(pattern, i):
            return i

    return len(pattern)


def part_one(lines: list[str]) -> int:
    return sum(get_min_mask(line) for line in lines)


def part_two(lines: list[str]) -> int:
    single_input = ''.join(lines)
    return get_min_mask(single_input)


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
