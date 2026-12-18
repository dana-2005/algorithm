import tkinter as tk
from tkinter import ttk
import random
import time

from insertion_sort import insertion_sort
from merge_sort import merge_sort
from quick_sort import quick_sort


# ------------------------
# تشغيل الخوارزمية
# ------------------------

def run_algorithm():

    size = int(size_combo.get())

    arr = [random.randint(1, 1000) for _ in range(size)]

    algo = algo_combo.get()

    start = time.perf_counter()

    if algo == "Insertion Sort":
        sorted_arr, comparisons = insertion_sort(arr)

    elif algo == "Merge Sort":
        sorted_arr, comparisons = merge_sort(arr)

    elif algo == "Quick Sort":
        sorted_arr, comparisons = quick_sort(arr)

    else:
        result_label.config(text="Please select algorithm")
        return

    end = time.perf_counter()

    execution_time = (end - start) * 1000

    result_text = (
        f"Algorithm: {algo}\n\n"
        f"Input Size: {size}\n\n"
        f"Execution Time: {execution_time:.4f} ms\n\n"
        f"Comparisons: {comparisons}\n\n"
        f"First 20 Sorted Elements:\n"
        f"{sorted_arr[:20]}"
    )

    result_label.config(text=result_text)


# ------------------------
# واجهة البرنامج
# ------------------------

window = tk.Tk()

window.title("Algorithm Benchmark Project")

window.geometry("800x600")

window.configure(bg="#f4f4f4")


title = tk.Label(
    window,
    text="Algorithm Benchmark Project",
    font=("Arial", 24, "bold"),
    bg="#f4f4f4"
)

title.pack(pady=20)


algo_label = tk.Label(
    window,
    text="Choose Algorithm",
    font=("Arial", 12),
    bg="#f4f4f4"
)

algo_label.pack()


algo_combo = ttk.Combobox(
    window,
    values=[
        "Insertion Sort",
        "Merge Sort",
        "Quick Sort"
    ],
    width=30
)

algo_combo.pack(pady=10)


size_label = tk.Label(
    window,
    text="Choose Input Size",
    font=("Arial", 12),
    bg="#f4f4f4"
)

size_label.pack()


size_combo = ttk.Combobox(
    window,
    values=[
        "50",
        "100",
        "150"
    ],
    width=30
)

size_combo.pack(pady=10)

size_combo.set("50")


run_button = tk.Button(
    window,
    text="Run Algorithm",
    font=("Arial", 12, "bold"),
    command=run_algorithm,
    width=20,
    height=2
)

run_button.pack(pady=20)


result_label = tk.Label(
    window,
    text="",
    font=("Arial", 11),
    bg="#f4f4f4",
    justify="left"
)

result_label.pack(pady=20)


window.mainloop()