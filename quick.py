import time
import os
import csv
import random
import sys

sys.setrecursionlimit(100000)

# ─────────────────────────────────────────
# Read input file
# ─────────────────────────────────────────
def read_file(filename):
    with open(filename, 'r') as f:
        lines = f.read().splitlines()
    n = int(lines[0])
    nums = [int(lines[i+1]) for i in range(n)]
    return nums

# ─────────────────────────────────────────
# Quick Sort - Pivot 1: First Element
# ─────────────────────────────────────────
def quick_sort_first(arr):
    a = arr[:]
    comparisons = [0]
    stack = [(0, len(a)-1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            pi = _partition_first(a, low, high, comparisons)
            stack.append((low, pi-1))
            stack.append((pi+1, high))
    return a, comparisons[0]

def _partition_first(a, low, high, comparisons):
    pivot = a[low]
    a[low], a[high] = a[high], a[low]
    i = low - 1
    for j in range(low, high):
        comparisons[0] += 1
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i+1], a[high] = a[high], a[i+1]
    return i + 1

# ─────────────────────────────────────────
# Quick Sort - Pivot 2: Random Element
# ─────────────────────────────────────────
def quick_sort_random(arr):
    a = arr[:]
    comparisons = [0]
    stack = [(0, len(a)-1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            pi = _partition_random(a, low, high, comparisons)
            stack.append((low, pi-1))
            stack.append((pi+1, high))
    return a, comparisons[0]

def _partition_random(a, low, high, comparisons):
    rand_idx = random.randint(low, high)
    a[rand_idx], a[high] = a[high], a[rand_idx]
    pivot = a[high]
    i = low - 1
    for j in range(low, high):
        comparisons[0] += 1
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i+1], a[high] = a[high], a[i+1]
    return i + 1

# ─────────────────────────────────────────
# Quick Sort - Pivot 3: Median of Three
# ─────────────────────────────────────────
def quick_sort_median(arr):
    a = arr[:]
    comparisons = [0]
    stack = [(0, len(a)-1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            pi = _partition_median(a, low, high, comparisons)
            stack.append((low, pi-1))
            stack.append((pi+1, high))
    return a, comparisons[0]

def _median_of_three(a, low, high, comparisons):
    mid = (low + high) // 2
    comparisons[0] += 3
    if a[low] > a[mid]:  a[low], a[mid]  = a[mid], a[low]
    if a[low] > a[high]: a[low], a[high] = a[high], a[low]
    if a[mid] > a[high]: a[mid], a[high] = a[high], a[mid]
    return mid

def _partition_median(a, low, high, comparisons):
    mid_idx = _median_of_three(a, low, high, comparisons)
    a[mid_idx], a[high] = a[high], a[mid_idx]
    pivot = a[high]
    i = low - 1
    for j in range(low, high):
        comparisons[0] += 1
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i+1], a[high] = a[high], a[i+1]
    return i + 1

# ─────────────────────────────────────────
# Timer (best of 5 runs)
# ─────────────────────────────────────────
RUNS = 5

def time_sort(func, arr):
    best_time  = float('inf')
    best_comps = 0
    for _ in range(RUNS):
        start = time.perf_counter()
        _, comps = func(arr)
        elapsed = time.perf_counter() - start
        if elapsed < best_time:
            best_time  = elapsed
            best_comps = comps
    return best_time * 1000, best_comps

# ─────────────────────────────────────────
# Main
# ─────────────────────────────────────────
BASE_DIR = "/workspaces/codespaces-blank"
TEST_DIR = os.path.join(BASE_DIR, "testcases")

sizes    = [100, 500, 1000, 5000, 10000, 20000]
prefixes = {"1": "Random", "2": "Sorted", "3": "Reverse_Sorted"}

sorts = [
    ("Quick_Sort_First",   quick_sort_first),
    ("Quick_Sort_Random",  quick_sort_random),
    ("Quick_Sort_Median3", quick_sort_median),
]

csv_rows = []

for prefix, input_type in prefixes.items():
    for n in sizes:
        filename = os.path.join(TEST_DIR, f"{prefix}_{n}.txt")
        if not os.path.exists(filename):
            print(f"  [SKIP] {filename} not found")
            continue
        arr = read_file(filename)
        print(f"Running {filename} ...")
        for sort_name, sort_func in sorts:
            t_ms, comps = time_sort(sort_func, arr)
            csv_rows.append({
                "file":        f"{prefix}_{n}",
                "input_type":  input_type,
                "n":           n,
                "algorithm":   sort_name,
                "time_ms":     round(t_ms, 4),
                "comparisons": comps,
            })

# ─────────────────────────────────────────
# Write CSV
# ─────────────────────────────────────────
output_file = os.path.join(BASE_DIR, "quick_results.csv")
fieldnames  = ["file", "input_type", "n", "algorithm", "time_ms", "comparisons"]

with open(output_file, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(csv_rows)

print(f"\nDone! Results saved to 'quick_results.csv'")