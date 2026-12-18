import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("string_results.csv")

# ==========================
# Chart 3
# Line Chart
# ==========================

plt.figure(figsize=(8,5))

for algo in df["Algorithm"].unique():

    data = df[df["Algorithm"] == algo]

    plt.plot(
        range(len(data)),
        data["Execution Time(ms)"],
        marker="o",
        label=algo
    )

plt.title("String Matching Execution Time")
plt.xlabel("Test Scenario")
plt.ylabel("Execution Time (ms)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("chart3_string_line.png")
plt.close()

# ==========================
# Chart 4
# Bar Chart
# ==========================

avg = df.groupby("Algorithm")["Execution Time(ms)"].mean()

plt.figure(figsize=(8,5))

avg.plot(kind="bar")

plt.title("Average Execution Time")
plt.ylabel("Execution Time (ms)")

plt.tight_layout()
plt.savefig("chart4_string_bar.png")
plt.close()

print("String Charts Created Successfully")