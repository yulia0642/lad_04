import csv

import pytest

from algorithms.benchmark import (
    benchmark_sort,
    measure_time,
    run_benchmark,
    save_results,
)
from algorithms.sorting import bubble_sort


def test_measure_time():	#Тип результата — float, значение неотрицательно
    numbers = [5, 3, 1, 4, 2]
    elapsed = measure_time(bubble_sort, numbers)
    assert type(elapsed) is float
    assert elapsed >= 0


def test_measure_time_no_mutation():	#Исходный список не изменился
    numbers = [5, 8, 3, 9, 2, 1]
    numbers_copy = numbers.copy()
    measure_time(bubble_sort, numbers)
    assert numbers == numbers_copy


def test_benchmark_sort():	#Тип медианы — float, значение неотрицательно
    numbers = [5, 3, 1, 4, 2]
    elapsed = benchmark_sort(bubble_sort, numbers)
    assert type(elapsed) is float
    assert elapsed >= 0


def test_benchmark_negative_repeats(repeats=-1):	#При repeats=-1 возникает ValueError
    numbers = [5, 8, 3, 9, 2, 1]
    with pytest.raises(ValueError):
        benchmark_sort(bubble_sort, numbers, repeats=-1)


def test_benchmark_zero_repeats(repeats=0):	#При repeats=0 возникает ValueError
    numbers = [5, 8, 3, 9, 2, 1]
    with pytest.raises(ValueError):
        benchmark_sort(bubble_sort, numbers, repeats=0)


@pytest.mark.parametrize("repeats", [2.5, "5", None, True])
def test_benchmark_invalid_repeats(repeats):	#При repeats из [2.5, "5", None, True] возникает TypeError
    numbers = [5, 3, 1, 4, 2]
    with pytest.raises(TypeError):
        benchmark_sort(bubble_sort, numbers, repeats)


def test_run_benchmark_count():
    results = run_benchmark([10, 20], repeats=2, seed=42)
    assert len(results) == 20


def test_run_benchmark_fields():
    expected_keys = {
        "algorithm",
        "data_type",
        "size",
        "repeats",
        "seed",
        "median_time",
    }
    results = run_benchmark([10, 20], repeats=2, seed=42)
    for result in results:
        assert set(result.keys()) == expected_keys
        assert result["algorithm"] in ("bubble_sort", "merge_sort")
        assert result["data_type"] in ("random", "sorted", "reversed", "nearly_sorted", "duplicates")
        assert result["size"] in (10, 20)
        assert result["repeats"] == 2
        assert result["seed"] == 42
        assert result["median_time"] >= 0
        assert type(result["median_time"]) is float


def test_save_results(tmp_path):
    results = run_benchmark([10], repeats=2, seed=42)
    filename = tmp_path / "results.csv"

    save_results(results, filename)

    assert filename.exists()

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert len(rows) == len(results)

    expected_fieldnames = [
        "algorithm",
        "data_type",
        "size",
        "repeats",
        "seed",
        "median_time",
    ]
    assert reader.fieldnames == expected_fieldnames

    for i in range(len(results)):
        for field in expected_fieldnames:
            assert rows[i][field] == str(results[i][field])
