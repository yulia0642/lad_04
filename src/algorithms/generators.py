import random

from algorithms.recurrence import validate_n


def generate_sorted(n):
    validate_n(n)
    return list(range(n))


def generate_reversed(n):
    validate_n(n)
    return list(range(n - 1, -1, -1))


def generate_random(n, seed=None):
    validate_n(n)
    rng = random.Random(seed)
    new_list = []
    for _ in range(n):
        new_list.append(rng.randint(0, 1000))
    return new_list


def generate_nearly_sorted(n, seed=None):
    sorted_list = generate_sorted(n)
    rng = random.Random(seed)
    if len(sorted_list) < 2:
        return sorted_list
    switch_cnt = max(n // 10, 1)
    for _ in range(switch_cnt):
        i, j = rng.sample(range(n), 2)
        sorted_list[i], sorted_list[j] = sorted_list[j], sorted_list[i]
    return sorted_list


def generate_duplicates(n, seed=None):
    validate_n(n)
    rng = random.Random(seed)
    new_list = []
    for _ in range(n):
        new_list.append(rng.randint(0, 4))
    return new_list