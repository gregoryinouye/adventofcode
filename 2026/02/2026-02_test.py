import pathlib
import pytest
import importlib

filepath = pathlib.Path(__file__)
day = filepath.stem.split('_')[0]
solution = importlib.import_module(day)


@pytest.fixture
def test_input():
    return solution.parse(solution.test_filepath)


@pytest.fixture
def test_example_input():
    return [
        'obbvb',
        'roygbv',
        'vbgyor',
        'vvvvvv',
    ]

@pytest.fixture
def test_example_input_2():
    return [
        'rybryb',
        'vrvbvg',
        'groovyyoyo',
        'roygbvroygbvroygbv',
    ]


def test_part_one_with_example_input(test_example_input):
    assert solution.part_one(test_example_input[0]) == 16
    assert solution.part_one(test_example_input[1]) == 11
    assert solution.part_one(test_example_input[2]) == 30
    assert solution.part_one(test_example_input[3]) == 35


def test_part_two_with_example_input(test_example_input_2):
    assert solution.part_two(test_example_input_2[0]) == 32
    assert solution.part_two(test_example_input_2[1]) == 33
    assert solution.part_two(test_example_input_2[2]) == 55
    assert solution.part_two(test_example_input_2[3]) == 103


def test_part_one(test_input):
    assert solution.part_one(test_input) == solution.part_one_answer


def test_part_two(test_input):
    assert solution.part_two(test_input) == solution.part_two_answer
