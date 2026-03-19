import time
import os
import csv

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
# Sorting Algorithms (with comparison counter)
# ─────────────────────────────────────────
def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    comparisons = 0
    for i in range(n):
        for j in range(0, n-i-1):
            comparisons += 1
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
    return a, comparisons

def selection_sort(arr):
    a = arr[:]
    n = len(a)
    comparisons = 0
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            comparisons += 1
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
    return a, comparisons

def insertion_sort(arr):
    a = arr[:]
    comparisons = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j+1] = a[j]
                j -= 1
            else:
                break
        a[j+1] = key
    return a, comparisons

def merge_sort(arr):
    a = arr[:]
    comparisons = [0]
    result = _merge_sort(a, comparisons)
    return result, comparisons[0]

def _merge_sort(a, comparisons):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left  = _merge_sort(a[:mid], comparisons)
    right = _merge_sort(a[mid:], comparisons)
    return _merge(left, right, comparisons)

def _merge(left, right, comparisons):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        comparisons[0] += 1
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def heapify(a, n, i, comparisons):
    largest = i
    l, r = 2*i+1, 2*i+2
    if l < n:
        comparisons[0] += 1
        if a[l] > a[largest]:
            largest = l
    if r < n:
        comparisons[0] += 1
        if a[r] > a[largest]:
            largest = r
    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest, comparisons)

def heap_sort(arr):
    a = arr[:]
    n = len(a)
    comparisons = [0]
    for i in range(n//2 - 1, -1, -1):
        heapify(a, n, i, comparisons)
    for i in range(n-1, 0, -1):
        a[0], a[i] = a[i], a[0]
        heapify(a, i, 0, comparisons)
    return a, comparisons[0]

def radix_sort(arr):
    a = arr[:]
    comparisons = [0]
    max_val = max(a)
    exp = 1
    while max_val // exp > 0:
        _counting_sort_radix(a, exp, comparisons)
        exp *= 10
    return a, comparisons[0]

def _counting_sort_radix(a, exp, comparisons):
    n = len(a)
    output = [0] * n
    count  = [0] * 10
    for i in range(n):
        comparisons[0] += 1          # digit extraction = one "comparison"
        index = (a[i] // exp) % 10
        count[index] += 1
    for i in range(1, 10):
        count[i] += count[i-1]
    for i in range(n-1, -1, -1):
        index = (a[i] // exp) % 10
        output[count[index]-1] = a[i]
        count[index] -= 1
    for i in range(n):
        a[i] = output[i]

def median_of_three(a, low, high, comparisons):
    mid = (low + high) // 2
    comparisons[0] += 3
    if a[low] > a[mid]:  a[low], a[mid]  = a[mid], a[low]
    if a[low] > a[high]: a[low], a[high] = a[high], a[low]
    if a[mid] > a[high]: a[mid], a[high] = a[high], a[mid]
    return mid

def quick_sort_median(arr):
    a = arr[:]
    comparisons = [0]
    _quick_sort_median(a, 0, len(a)-1, comparisons)
    return a, comparisons[0]

def _quick_sort_median(a, low, high, comparisons):
    if low < high:
        pi = _partition_median(a, low, high, comparisons)
        _quick_sort_median(a, low, pi-1, comparisons)
        _quick_sort_median(a, pi+1, high, comparisons)

def _partition_median(a, low, high, comparisons):
    mid_idx = median_of_three(a, low, high, comparisons)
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
# Timer  (best of RUNS runs)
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
    return best_time * 1000, best_comps   # ms, comparisons

# ─────────────────────────────────────────
# Main
# ─────────────────────────────────────────
sizes    = [100, 500, 1000, 5000, 10000, 20000]
prefixes = {"1": "Random", "2": "Sorted", "3": "Reverse_Sorted"}

sorts = [
    ("Bubble_Sort",          bubble_sort),
    ("Selection_Sort",       selection_sort),
    ("Insertion_Sort",       insertion_sort),
    ("Merge_Sort",           merge_sort),
    ("Heap_Sort",            heap_sort),
    ("Radix_Sort",           radix_sort),
    ("Quick_Sort_Median3",   quick_sort_median),
]

csv_rows = []

for prefix, input_type in prefixes.items():
    for n in sizes:
        filename = f"{prefix}_{n}.txt"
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
output_file = "results.csv"
fieldnames  = ["file", "input_type", "n", "algorithm", "time_ms", "comparisons"]

with open(output_file, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(csv_rows)

print(f"\nDone! Results saved to '{output_file}'")