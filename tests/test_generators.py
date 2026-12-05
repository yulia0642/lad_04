import pytest

from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)

ALL_GENERATORS = [
    generate_sorted,
    generate_reversed,
    generate_random,
    generate_nearly_sorted,
    generate_duplicates,
]

RANDOM_GENERATORS = [
    generate_random,
    generate_nearly_sorted,
    generate_duplicates,
]


@pytest.mark.parametrize("function", ALL_GENERATORS)
@pytest.mark.parametrize("n", [0, 1, 5, 100])
def test_generator_length(function, n):
    assert len(function(n)) == n


@pytest.mark.parametrize("function", ALL_GENERATORS)
@pytest.mark.parametrize("n", [-1, -5])
def test_generator_negative(function, n):
    with pytest.raises(ValueError):
        function(n)


@pytest.mark.parametrize("function", ALL_GENERATORS)
@pytest.mark.parametrize("n", [2.5, "5", None, True])
def test_generator_invalid_type(function, n):
    with pytest.raises(TypeError):
        function(n)


def test_generate_sorted():
    assert generate_sorted(5) == [0, 1, 2, 3, 4]


def test_generate_reversed():
    assert generate_reversed(5) == [4, 3, 2, 1, 0]


def test_generate_random():
    numbers = generate_random(100, seed=42)
    assert all(type(number) is int for number in numbers)
    assert all(0 <= number <= 1000 for number in numbers)


def test_generate_nearly_sorted():
    numbers = generate_nearly_sorted(100, seed=42)
    assert sorted(numbers) == list(range(100))


def test_generate_duplicates():
    numbers = generate_duplicates(100, seed=42)
    assert len(set(numbers)) <= 5
    assert all(0 <= number <= 4 for number in numbers)
    assert all(type(number) is int for number in numbers)


@pytest.mark.parametrize("function", RANDOM_GENERATORS)
def test_seed_reproducibility(function):
    first_result = function(100, seed=42)
    second_result = function(100, seed=42)
    assert first_result == second_result