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
        'rgbrgbrgbr',
        '?rv',
        'o??v???y',
        '??bg?v??',
        '??b?????',
        '??',
    ]


@pytest.fixture
def test_example_input_2():
    return [
        'rro??',
        '?g',
        '?g???',
        '??r?????',
        '??g?',
        '??',
        'yy?v?o',
        '???v',
        'b?g??',
        '?y??v?or',
        '????r?o',
        '??',
        '?????',
        '?r??v?r',
    ]


def test_part_one_with_example_input(test_example_input):
    assert solution.part_one(test_example_input) == 16


def test_part_two_with_example_input(test_example_input_2):
    assert solution.part_two(test_example_input_2) == 16


def test_part_one(test_input):
    assert solution.part_one(test_input) == solution.part_one_answer


def test_part_two(test_input):
    assert solution.part_two(test_input) == solution.part_two_answer
