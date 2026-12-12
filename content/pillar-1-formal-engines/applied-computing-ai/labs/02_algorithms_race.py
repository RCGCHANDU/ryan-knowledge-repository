"""
Lab 02: The Algorithms Race -- Why Big-O Matters in Real Life!
==============================================================
Welcome, Ryan!

Two programs can solve the EXACT SAME problem and give the EXACT SAME answer,
yet one finishes in a blink while the other gets stuck for hours on big data.
That difference is what computer scientists measure with Big-O notation.

In this lab, you will run two live races and count the EXACT number of steps:
  Race 1: Linear Search O(n)  vs.  Binary Search O(log n)
  Race 2: Bubble Sort O(n^2)  vs.  Merge Sort O(n log n)

Run me with:
    python labs/02_algorithms_race.py
"""

import random
import time


# ---------------------------------------------------------------------------
# RACE 1: Searching a Sorted List -- Linear Search vs Binary Search
# ---------------------------------------------------------------------------

def linear_search(items: list[int], target: int) -> tuple[int, int]:
    """
    Check every item one by one from left to right.
    Simple, works on unsorted lists, but slow on huge lists: O(n).
    Returns (found_index_or_-1, comparison_steps).
    """
    steps = 0
    for index, value in enumerate(items):
        steps += 1
        if value == target:
            return index, steps
    return -1, steps


def binary_search(sorted_items: list[int], target: int) -> tuple[int, int]:
    """
    Look at the MIDDLE item. Too small? Throw away the entire left half!
    Too big? Throw away the entire right half!
    Cutting the problem in half every step gives O(log2 n) speed.
    Returns (found_index_or_-1, comparison_steps).
    """
    low = 0
    high = len(sorted_items) - 1
    steps = 0

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        guess = sorted_items[mid]
        if guess == target:
            return mid, steps
        elif guess < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, steps


def run_search_race() -> None:
    print("=" * 74)
    print("RACE 1: LINEAR SEARCH O(n)  vs.  BINARY SEARCH O(log n)")
    print("=" * 74)
    print("Task: Find a number near the very end of a sorted list.\n")
    print(f"{'List Size (N)':>13} | {'Linear Steps':>14} | {'Binary Steps':>14} | {'Speedup':>14}")
    print("-" * 74)

    for size in (10, 100, 1_000, 10_000, 100_000):
        # Sorted list: [0, 1, 2, ..., size - 1]
        data = list(range(size))
        target = size - 2  # Near the very end -- tough case for linear search!

        lin_idx, lin_steps = linear_search(data, target)
        bin_idx, bin_steps = binary_search(data, target)

        assert lin_idx == target and bin_idx == target, "Search returned wrong index!"
        assert bin_steps <= lin_steps, "Binary search should not lose to linear on large N!"

        speedup = lin_steps / bin_steps
        print(f"{size:>13,} | {lin_steps:>14,} | {bin_steps:>14,} | {speedup:>12.1f}x")

    # Also test a missing value (worst case for both!)
    big_data = list(range(100_000))
    miss_lin, miss_lin_steps = linear_search(big_data, 999_999)
    miss_bin, miss_bin_steps = binary_search(big_data, 999_999)
    assert miss_lin == -1 and miss_bin == -1
    print("-" * 74)
    print(
        f"Missing item in 100,000 items: Linear took {miss_lin_steps:,} steps, "
        f"Binary took ONLY {miss_bin_steps} steps! [PASS]\n"
    )


# ---------------------------------------------------------------------------
# RACE 2: Sorting Random Numbers -- Bubble Sort vs Merge Sort
# ---------------------------------------------------------------------------

def bubble_sort(items: list[int]) -> tuple[list[int], int]:
    """
    Repeatedly walk across the list and swap neighbors that are out of order.
    Easy to understand, but nested loops mean work grows as O(n^2)!
    Returns (sorted_copy, comparisons).
    """
    arr = list(items)  # Work on a copy so we don't mutate the caller's list
    n = len(arr)
    comparisons = 0

    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break  # Already sorted early!

    return arr, comparisons


def merge_sort(items: list[int]) -> tuple[list[int], int]:
    """
    Divide-and-Conquer! Split the list in half, sort each half, then zip
    (merge) the two sorted halves together cleanly. Runs in O(n log n)!
    Returns (sorted_copy, comparisons).
    """
    if len(items) <= 1:
        return list(items), 0

    mid = len(items) // 2
    left_sorted, left_comps = merge_sort(items[:mid])
    right_sorted, right_comps = merge_sort(items[mid:])

    merged = []
    i = 0
    j = 0
    comps = left_comps + right_comps

    while i < len(left_sorted) and j < len(right_sorted):
        comps += 1
        if left_sorted[i] <= right_sorted[j]:
            merged.append(left_sorted[i])
            i += 1
        else:
            merged.append(right_sorted[j])
            j += 1

    # Append any leftover items from either half
    merged.extend(left_sorted[i:])
    merged.extend(right_sorted[j:])
    return merged, comps


def ascii_bar(value: int, max_value: int, width: int = 36) -> str:
    """Draw a simple ASCII progress bar proportional to value / max_value."""
    filled = max(1, int((value / max_value) * width)) if value > 0 else 0
    return "#" * filled


def run_sort_race() -> None:
    print("=" * 74)
    print("RACE 2: BUBBLE SORT O(n^2)  vs.  MERGE SORT O(n log n)")
    print("=" * 74)
    print("Task: Sort identical shuffled lists of random integers.\n")
    print(
        f"{'Size (N)':>8} | {'Bubble Comps':>13} | {'Merge Comps':>12} | "
        f"{'Fewer Ops':>10} | {'Bubble ms':>9} | {'Merge ms':>8}"
    )
    print("-" * 74)

    rng = random.Random(42)  # Fixed seed so results are reproducible every time
    last_bubble_comps = 0
    last_merge_comps = 0

    for size in (20, 100, 400, 1_000, 2_000):
        unsorted = [rng.randint(1, 100_000) for _ in range(size)]
        expected = sorted(unsorted)

        t0 = time.perf_counter()
        b_sorted, b_comps = bubble_sort(unsorted)
        b_ms = (time.perf_counter() - t0) * 1000.0

        t1 = time.perf_counter()
        m_sorted, m_comps = merge_sort(unsorted)
        m_ms = (time.perf_counter() - t1) * 1000.0

        assert b_sorted == expected, "Bubble sort produced wrong order!"
        assert m_sorted == expected, "Merge sort produced wrong order!"

        ratio = b_comps / m_comps
        print(
            f"{size:>8,} | {b_comps:>13,} | {m_comps:>12,} | "
            f"{ratio:>8.1f}x | {b_ms:>8.1f}ms | {m_ms:>7.1f}ms"
        )
        last_bubble_comps = b_comps
        last_merge_comps = m_comps

    print("-" * 74)
    print("\nVisual Comparison of Comparisons Needed at N = 2,000:")
    print(f"  Bubble Sort ({last_bubble_comps:>9,} ops): [{ascii_bar(last_bubble_comps, last_bubble_comps)}]")
    print(f"  Merge Sort  ({last_merge_comps:>9,} ops): [{ascii_bar(last_merge_comps, last_bubble_comps)}]")
    print("\nNotice what happened when N grew 2x (from 1,000 to 2,000):")
    print("  * Bubble Sort work jumped ~4x! (Because 2^2 = 4 -> quadratic O(n^2))")
    print("  * Merge Sort work barely jumped ~2.2x! (Linearithmic O(n log n))")
    print("All search & sort correctness checks PASSED! [PASS]")
    print("\nTRY TWEAKING THIS:")
    print("  1. Change `unsorted` to an ALREADY sorted list and watch Bubble Sort's")
    print("     early-exit shortcut suddenly beat Merge Sort!")
    print("  2. Try adding 1_000_000 to the Search Race -- how many steps does Binary Search need?")


if __name__ == "__main__":
    run_search_race()
    run_sort_race()
