import pytest

from algorithms.recurrence import fibonacci_iterative, fibonacci_recursive


@pytest.mark.parametrize("function",
    [fibonacci_iterative, fibonacci_recursive])
@pytest.mark.parametrize("n, expected",
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (5, 5),
        (10, 55),
        (20, 6765),
    ],
)
def test_fibonacci(function, n, expected):
    assert function(n) == expected


@pytest.mark.parametrize("function",
    [fibonacci_iterative, fibonacci_recursive])
@pytest.mark.parametrize("n", [-1, -5, -10])
def test_fibonacci_negative(function, n):
    with pytest.raises(ValueError):
        function(n) 


@pytest.mark.parametrize("function",
    [fibonacci_iterative, fibonacci_recursive])
@pytest.mark.parametrize("n", [2.5, "5", None, True, False, []])
def test_fibonacci_invalid_type(function, n):
    with pytest.raises(TypeError):
        function(n) 

