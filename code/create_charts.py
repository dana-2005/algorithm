import pandas as pd
import matplotlib.pyplot as plt

# قراءة الملف
df = pd.read_csv("sorting_results.csv")

# ==========================
# Chart 1
# Random Data Line Chart
# ==========================

random_df = df[df["Input Type"] == "Random"]

plt.figure(figsize=(8,5))

for algo in random_df["Algorithm"].unique():

    data = random_df[random_df["Algorithm"] == algo]

    plt.plot(
        data["Size"],
        data["Execution Time(ms)"],
        marker="o",
        label=algo
    )

plt.title("Execution Time vs Input Size (Random Data)")
plt.xlabel("Input Size")
plt.ylabel("Execution Time (ms)")
plt.legend()
plt.grid(True)

plt.savefig("chart1_sorting_line.png")
plt.close()

# ==========================
# Chart 2
# Bar Chart Size 150
# ==========================

size150 = df[df["Size"] == 150]

avg = size150.groupby("Algorithm")["Execution Time(ms)"].mean()

plt.figure(figsize=(8,5))

avg.plot(kind="bar")

plt.title("Sorting Algorithms Comparison (Size 150)")
plt.ylabel("Execution Time (ms)")

plt.tight_layout()
plt.savefig("chart2_sorting_bar.png")
plt.close()

print("Charts Created Successfully")