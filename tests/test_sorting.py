import pytest

from algorithms.sorting import bubble_sort, merge, merge_sort


@pytest.mark.parametrize("function", [bubble_sort, merge_sort])
@pytest.mark.parametrize("numbers, expected",
    [
        [[], []],
        [[5], [5]],
        [[3, 1, 2], [1, 2, 3]],
        [[1, 2, 3], [1, 2, 3]],
        [[5, 4, 3, 2, 1], [1, 2, 3, 4, 5]],
        [[3, 1, 3, 2], [1, 2, 3, 3]],
        [[-3, 5, 0, -1], [-3, -1, 0, 5]],
    ]
)
def test_sorting(function, numbers, expected):
    numbers_copy = numbers.copy()
    assert function(numbers_copy) == expected


def test_bubble_sort_in_place():
    numbers = [3, 1, 2]
    result = bubble_sort(numbers)
    assert result is numbers
    assert numbers == [1, 2, 3]


def test_merge_sort_no_mutation():
    numbers = [5, 10, 9]
    result = merge_sort(numbers)
    assert numbers == [5, 10, 9]
    assert result == [5, 9, 10]

@pytest.mark.parametrize("left, right, expected",
    [
        [[], [], []],
        [[1, 2], [], [1, 2]],
        [[], [3, 4], [3, 4]],
        [[1, 3], [2, 4], [1, 2, 3, 4]],
        [[1, 3, 5], [2], [1, 2, 3, 5]],
        [[1, 2], [1, 2], [1, 1, 2, 2]],
    ]
)
def test_merge(left, right, expected):
    assert merge(left, right) == expected