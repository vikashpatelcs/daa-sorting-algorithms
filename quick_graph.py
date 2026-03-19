import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

df = pd.read_csv("/workspaces/codespaces-blank/quick.csv")

algorithms = df["algorithm"].unique()

case_map = {
    "Sorted":         "Best Case",
    "Random":         "Average Case",
    "Reverse_Sorted": "Worst Case"
}

input_types = ["Sorted", "Random", "Reverse_Sorted"]

for input_type in input_types:
    subset = df[df["input_type"] == input_type]
    case_label = case_map[input_type]

    # Execution Time vs n
    fig, ax = plt.subplots(figsize=(10, 6))
    for algo in algorithms:
        algo_data = subset[subset["algorithm"] == algo].sort_values("n")
        ax.plot(algo_data["n"], algo_data["time_ms"], marker="o", label=algo)
    ax.set_title(f"QuickSort {case_label} - Execution Time vs n", fontsize=14, fontweight="bold")
    ax.set_xlabel("Input Size (n)")
    ax.set_ylabel("Time (ms)")
    ax.legend(fontsize=9, loc="upper left")
    ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
    ax.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(f"/workspaces/codespaces-blank/testcases/quick_{input_type}_time.png", dpi=150)
    plt.close()
    print(f"Saved quick_{input_type}_time.png")

    # Comparisons vs n
    fig, ax = plt.subplots(figsize=(10, 6))
    for algo in algorithms:
        algo_data = subset[subset["algorithm"] == algo].sort_values("n")
        ax.plot(algo_data["n"], algo_data["comparisons"], marker="o", label=algo)
    ax.set_title(f"QuickSort {case_label} - Comparisons vs n", fontsize=14, fontweight="bold")
    ax.set_xlabel("Input Size (n)")
    ax.set_ylabel("Number of Comparisons")
    ax.legend(fontsize=9, loc="upper left")
    ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
    ax.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(f"/workspaces/codespaces-blank/testcases/quick_{input_type}_comparisons.png", dpi=150)
    plt.close()
    print(f"Saved quick_{input_type}_comparisons.png")

print("\nDone! All 6 QuickSort graphs saved.")