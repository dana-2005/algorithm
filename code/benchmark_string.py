import time
import csv

from brute_force import brute_force_search
from horspool import horspool_search

algorithms = {
    "Brute Force": brute_force_search,
    "Horspool": horspool_search
}

tests = [

    # 300 Characters

    ("Pattern at Start", "ABC" + "X"*297, "ABC"),
    ("Pattern at End", "X"*297 + "ABC", "ABC"),
    ("Multiple Matches", ("ABCXYZ"*50), "ABC"),
    ("No Match", "X"*300, "ABC"),

    # 500 Characters

    ("Pattern at Start", "ABC" + "X"*497, "ABC"),
    ("Pattern at End", "X"*497 + "ABC", "ABC"),
    ("Multiple Matches", ("ABCXYZ"*83) + "AB", "ABC"),
    ("No Match", "X"*500, "ABC")

]

results = []

for test_name, text, pattern in tests:

    for algo_name, algo in algorithms.items():

        start = time.perf_counter()

        positions, comparisons = algo(text, pattern)

        end = time.perf_counter()

        execution_time = (end - start) * 1000

        results.append([
            algo_name,
            test_name,
            len(text),
            round(execution_time, 4),
            comparisons
        ])

        print(algo_name, test_name, len(text))

with open("string_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Algorithm",
        "Scenario",
        "Text Size",
        "Execution Time(ms)",
        "Comparisons"
    ])

    writer.writerows(results)

print("\nResults saved to string_results.csv")