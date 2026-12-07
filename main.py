from algorithms.benchmark import run_benchmark, save_results
from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from algorithms.recurrence import fibonacci_iterative, fibonacci_recursive
from algorithms.sorting import bubble_sort, merge_sort
from algorithms.stack import Stack


def demo_fibonacci():
    n = int(input("Enter n: "))

    print("Iterative:", fibonacci_iterative(n))
    print("Recursive:", fibonacci_recursive(n))


def demo_sorting():
    numbers = list(map(int, input("Enter numbers: ").split()))

    print("Original:", numbers)
    print("Bubble sort:", bubble_sort(numbers.copy()))
    print("Merge sort:", merge_sort(numbers))


def demo_stack():
    stack = Stack()

    while True:
        print("\n1. Push")
        print("2. Pop")
        print("3. Peek")
        print("4. Size")
        print("5. Is empty")
        print("0. Back")

        choice = input("Choose operation: ")

        if choice == "1":
            item = int(input("Enter item: "))
            stack.push(item)

        elif choice == "2":
            print("Removed:", stack.pop())

        elif choice == "3":
            print("Top:", stack.peek())

        elif choice == "4":
            print("Size:", len(stack))

        elif choice == "5":
            print("Is empty:", not bool(stack))

        elif choice == "0":
            break

        else:
            print("Invalid operation")


def demo_generators():
    n = int(input("Enter list size: "))
    seed = int(input("Enter seed: "))

    print("Sorted:", generate_sorted(n))
    print("Reversed:", generate_reversed(n))
    print("Random:", generate_random(n, seed=seed))
    print("Nearly sorted:", generate_nearly_sorted(n, seed=seed))
    print("Duplicates:", generate_duplicates(n, seed=seed))


def demo_benchmark():
    sizes = list(map(int, input("Enter list sizes: ").split()))
    repeats = int(input("Enter number of repeats: "))
    seed = int(input("Enter seed: "))

    results = run_benchmark(sizes, repeats=repeats, seed=seed)
    save_results(results, "results.csv")

    print("Results saved to results.csv")


def main():
    while True:
        print("\n--- Algorithmic Toolkit ---")
        print("1. Fibonacci")
        print("2. Sorting")
        print("3. Stack")
        print("4. Generators")
        print("5. Benchmark")
        print("0. Exit")

        choice = input("Choose operation: ")

        try:
            if choice == "1":
                demo_fibonacci()

            elif choice == "2":
                demo_sorting()

            elif choice == "3":
                demo_stack()

            elif choice == "4":
                demo_generators()

            elif choice == "5":
                demo_benchmark()

            elif choice == "0":
                break

            else:
                print("Invalid operation")

        except (ValueError, TypeError, IndexError, RecursionError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()