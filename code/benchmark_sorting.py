import random
import time
import csv

from insertion_sort import insertion_sort
from merge_sort import merge_sort
from quick_sort import quick_sort


def generate_random(size):
    return [random.randint(1, 1000) for _ in range(size)]

def generate_sorted(size):
    return list(range(size))

def generate_reverse(size):
    return list(range(size, 0, -1))

def generate_nearly_sorted(size):
    arr = list(range(size))

    for _ in range(size // 10):
        i = random.randint(0, size - 1)
        j = random.randint(0, size - 1)
        arr[i], arr[j] = arr[j], arr[i]

    return arr


sizes = [50, 100, 150]

tests = {
    "Random": generate_random,
    "Sorted": generate_sorted,
    "Reverse": generate_reverse,
    "Nearly Sorted": generate_nearly_sorted
}

algorithms = {
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort
}

results = []

for test_name, generator in tests.items():

    for size in sizes:

        data = generator(size)

        for algo_name, algo in algorithms.items():

            arr = data.copy()

            start = time.perf_counter()

            _, comparisons = algo(arr)

            end = time.perf_counter()

            execution_time = (end - start) * 1000

            results.append([
                algo_name,
                test_name,
                size,
                round(execution_time, 4),
                comparisons
            ])

            print(algo_name, test_name, size)


with open("sorting_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Algorithm",
        "Input Type",
        "Size",
        "Execution Time(ms)",
        "Comparisons"
    ])

    writer.writerows(results)

print("\nResults saved to sorting_results.csv")