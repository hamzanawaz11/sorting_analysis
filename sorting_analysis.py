# ============================================================
# EMPIRICAL ANALYSIS OF SORTING ALGORITHMS
# Course: Analysis of Algorithms
# Algorithms:
# 1. Selection Sort
# 2. Bubble Sort
# 3. Quick Sort
# 4. Merge Sort
# ============================================================

import time
import random
import sys

# ------------------------------------------------------------
# Selection Sort
# ------------------------------------------------------------
def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# ------------------------------------------------------------
# Bubble Sort
# ------------------------------------------------------------
def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


# ------------------------------------------------------------
# Quick Sort
# ------------------------------------------------------------
def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


# ------------------------------------------------------------
# Merge Sort
# ------------------------------------------------------------
def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ------------------------------------------------------------
# Function to calculate average time
# ------------------------------------------------------------
def calculate_time(sort_function, arr):

    runs = 3
    total_time = 0

    for _ in range(runs):

        start = time.time()
        sort_function(arr)
        end = time.time()

        total_time += (end - start)

    avg_time = total_time / runs

    return avg_time


# ------------------------------------------------------------
# Input Arrays
# ------------------------------------------------------------
sorted_5 = [1, 2, 3, 4, 5]
reverse_5 = [5, 4, 3, 2, 1]

sorted_100 = list(range(1, 101))
reverse_100 = list(range(100, 0, -1))


test_cases = {
    "Size 5 Sorted": sorted_5,
    "Size 5 Reverse": reverse_5,
    "Size 100 Sorted": sorted_100,
    "Size 100 Reverse": reverse_100
}


algorithms = {
    "Selection Sort": selection_sort,
    "Bubble Sort": bubble_sort,
    "Quick Sort": quick_sort,
    "Merge Sort": merge_sort
}


# ------------------------------------------------------------
# Run Experiments
# ------------------------------------------------------------
print("\nEMPIRICAL ANALYSIS RESULTS\n")

for algo_name, algo_function in algorithms.items():

    print("=================================================")
    print(f"{algo_name}")
    print("=================================================")

    for case_name, arr in test_cases.items():

        avg_time = calculate_time(algo_function, arr)

        print(f"{case_name}")
        print(f"Average Time: {avg_time:.8f} seconds")
        print()
