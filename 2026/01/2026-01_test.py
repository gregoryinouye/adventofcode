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
        '57',
        '57',
        '55',
        '57',
        '76',
        '78',
        '57',
        '45',
        '43',
        '78',
        '43',
        '76',
        '43',
        '78',
        '57',
        '45',
        '57',
        '76',
        '43',
        '43',
        '76',
    ]


def test_part_one_with_example_input(test_example_input):
    assert solution.part_one(test_example_input) == 186276


def test_part_two_with_example_input(test_example_input):
    assert solution.part_two(test_example_input) == 193050


def test_part_one(test_input):
    assert solution.part_one(test_input) == solution.part_one_answer


def test_part_two(test_input):
    assert solution.part_two(test_input) == solution.part_two_answer
