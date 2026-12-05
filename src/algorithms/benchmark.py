import csv
from statistics import median
from time import perf_counter

from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from algorithms.recurrence import validate_n
from algorithms.sorting import bubble_sort, merge_sort


def measure_time(function, numbers):
    numbers_copy = numbers.copy()
    start = perf_counter()
    function(numbers_copy)
    end = perf_counter()
    return end - start 


def benchmark_sort(function, numbers, repeats=5):
    validate_n(repeats)
    if repeats == 0:
        raise ValueError("Repeats must be positive")
    times = []
    for _ in range(repeats):
        times.append(measure_time(function, numbers))
    return median(times)


def run_benchmark(sizes, repeats=5, seed=42):
    algorithms = {
        "bubble_sort": bubble_sort,
        "merge_sort": merge_sort,
    }

    generators = {
        "duplicates": generate_duplicates,
        "nearly_sorted": generate_nearly_sorted,
        "random": generate_random,
        "reversed": generate_reversed,
        "sorted": generate_sorted,
    }
    results = []

    for size in sizes:
        for data_type, generator in generators.items():

            if data_type in ("sorted", "reversed"):
                numbers = generator(size)
            else:
                numbers = generator(size, seed=seed)

            for algorithm_name, function in algorithms.items():
                elapsed = benchmark_sort(function, numbers, repeats=repeats)

                res = {
                    "algorithm": algorithm_name,
                    "data_type": data_type,
                    "size": size,
                    "repeats": repeats,
                    "seed": seed,
                    "median_time": elapsed,
                }
                results.append(res)

    return results


def save_results(results, filename):
    fieldnames = [
        "algorithm",
        "data_type",
        "size",
        "repeats",
        "seed",
        "median_time",
    ]
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":
    results = run_benchmark(
        [100, 500, 1000, 2000],
        repeats=5,
        seed=42,
    )

    save_results(results, "results.csv")