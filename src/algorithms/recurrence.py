def validate_n(n):
    if type(n) is not int:
        raise TypeError("Expected an integer")
    if n < 0:
        raise ValueError("Expected a non-negative integer")


def fibonacci_iterative(n):
    validate_n(n)
    if n == 0:
        return 0
    left_num = 0
    right_num = 1
    cnt = 1
    while cnt < n:
        new_left_num = right_num
        right_num = left_num + right_num
        left_num = new_left_num
        cnt += 1
    return right_num


def fibonacci_recursive(n):
    validate_n(n)
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

