# Day 97: Search in Rotated Sorted Array (LeetCode 33 & 81)
#
# Problem:
#   There is an integer array nums sorted in ascending order (with distinct values).
#   Prior to being passed to your function, nums is possibly rotated at an unknown
#   pivot index k (1 <= k < nums.length) such that the resulting array is
#   [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]].
#
#   Given the array nums after the possible rotation and an integer target,
#   return the index of target if it is in nums, or -1 if it is not in nums.
#   You must write an algorithm with O(log n) runtime complexity.
#
#   LeetCode 81 extension: nums may contain duplicates, return True if target is in nums.

import time
import unittest
from typing import List, Dict, Any, Optional, Tuple


# ─── 1. Validation & Core One-Pass Binary Search (LeetCode 33) ──────────────


def _validate_input(nums: List[int], target: int) -> None:
    """Validates that nums is a list of integers and target is an integer."""
    if not isinstance(nums, list):
        raise TypeError(f"nums must be a list, got {type(nums).__name__}")
    if not isinstance(target, int) or isinstance(target, bool):
        raise TypeError(f"target must be an integer, got {type(target).__name__}")
    for idx, val in enumerate(nums):
        if not isinstance(val, int) or isinstance(val, bool):
            raise TypeError(f"Element at index {idx} must be an integer, got {type(val).__name__}")


def search_rotated_sorted_one_pass(nums: List[int], target: int) -> int:
    """
    Searches for target in a rotated sorted array with distinct values in O(log n) time.

    Key Observation:
      In any rotated sorted array split at mid, at least one of the two halves
      [lo..mid] or [mid..hi] is strictly sorted.
      - If nums[lo] <= nums[mid], the left half is sorted.
        Target lies in left half if nums[lo] <= target < nums[mid].
      - Otherwise, the right half must be sorted.
        Target lies in right half if nums[mid] < target <= nums[hi].

    Args:
        nums: Rotated sorted list of distinct integers.
        target: Value to search for.

    Returns:
        Index of target if found, else -1.
    """
    _validate_input(nums, target)
    if not nums:
        return -1

    lo, hi = 0, len(nums) - 1

    while lo <= hi:
        mid = lo + (hi - lo) // 2
        mid_val = nums[mid]

        if mid_val == target:
            return mid

        # Check if left half [lo..mid] is sorted
        if nums[lo] <= mid_val:
            if nums[lo] <= target < mid_val:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            # Right half [mid..hi] is sorted
            if mid_val < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1

    return -1


def search_rotated_with_metrics(nums: List[int], target: int) -> Dict[str, Any]:
    """
    Executes one-pass rotated binary search and captures search metrics.

    Returns:
        Dictionary containing index, iterations, elements_inspected, and elapsed_us.
    """
    _validate_input(nums, target)
    start_time = time.perf_counter()

    iterations = 0
    elements_inspected = 0
    lo, hi = 0, len(nums) - 1
    found_idx = -1

    while lo <= hi:
        iterations += 1
        mid = lo + (hi - lo) // 2
        elements_inspected += 1

        if nums[mid] == target:
            found_idx = mid
            break

        if nums[lo] <= nums[mid]:
            elements_inspected += 2
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            elements_inspected += 2
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1

    elapsed_us = (time.perf_counter() - start_time) * 1_000_000

    return {
        "index": found_idx,
        "found": found_idx != -1,
        "iterations": iterations,
        "elements_inspected": elements_inspected,
        "elapsed_us": round(elapsed_us, 3),
        "array_size": len(nums),
    }


class Solution:
    """LeetCode 33: Search in Rotated Sorted Array."""

    def search(self, nums: List[int], target: int) -> int:
        return search_rotated_sorted_one_pass(nums, target)



# ─── 2. Pivot-Finding Two-Pass Search & Duplicates Solver (LeetCode 81) ───────


def find_rotation_pivot(nums: List[int]) -> int:
    """
    Finds the index of the minimum element (the rotation pivot) in O(log n) time.

    In a rotated sorted array of distinct values:
      - If nums[mid] > nums[hi], the minimum must lie strictly to the right of mid.
      - Otherwise, the minimum lies at mid or to the left of mid.

    Args:
        nums: Rotated sorted list of distinct integers.

    Returns:
        Index of the smallest element (0 if unrotated).
    """
    if not isinstance(nums, list):
        raise TypeError(f"nums must be a list, got {type(nums).__name__}")
    if not nums:
        raise ValueError("Cannot find pivot in an empty list")
    for idx, val in enumerate(nums):
        if not isinstance(val, int) or isinstance(val, bool):
            raise TypeError(f"Element at index {idx} must be an integer, got {type(val).__name__}")

    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return lo


def binary_search_range(nums: List[int], target: int, lo: int, hi: int) -> int:
    """Standard binary search within [lo, hi] inclusive. Returns index or -1."""
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def search_rotated_two_pass(nums: List[int], target: int) -> int:
    """
    Searches for target in two passes:
      1. Find rotation pivot (index of minimum element) via binary search.
      2. Perform standard binary search on whichever subarray could contain target.

    Args:
        nums: Rotated sorted list of distinct integers.
        target: Value to search for.

    Returns:
        Index of target if found, else -1.
    """
    _validate_input(nums, target)
    if not nums:
        return -1

    pivot = find_rotation_pivot(nums)
    n = len(nums)

    if nums[pivot] == target:
        return pivot

    # If unrotated, search the whole array
    if pivot == 0:
        return binary_search_range(nums, target, 0, n - 1)

    # If target is >= nums[0], it must reside in the left sorted segment [0..pivot - 1]
    if target >= nums[0]:
        return binary_search_range(nums, target, 0, pivot - 1)
    else:
        # Otherwise target resides in right sorted segment [pivot..n - 1]
        return binary_search_range(nums, target, pivot, n - 1)


def search_rotated_with_duplicates(nums: List[int], target: int) -> bool:
    """
    Searches for target in a rotated sorted array that may contain duplicates (LeetCode 81).

    When duplicates exist, nums[lo] == nums[mid] == nums[hi] makes it impossible
    to deduce which half is strictly sorted in O(1) checks.
    In that ambiguous case, we shrink search boundaries: lo += 1, hi -= 1.

    Time Complexity:
      - Average case: O(log n)
      - Worst case (all elements identical): O(n)
    Space Complexity: O(1)

    Args:
        nums: List of integers (possibly rotated, possibly with duplicates).
        target: Target value.

    Returns:
        True if target is in nums, False otherwise.
    """
    _validate_input(nums, target)
    if not nums:
        return False

    lo, hi = 0, len(nums) - 1

    while lo <= hi:
        mid = lo + (hi - lo) // 2

        if nums[mid] == target:
            return True

        # Ambiguous boundary due to duplicates
        if nums[lo] == nums[mid] == nums[hi]:
            lo += 1
            hi -= 1
        elif nums[lo] <= nums[mid]:
            # Left half [lo..mid] is sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            # Right half [mid..hi] is sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1

    return False


class Solution81:
    """LeetCode 81: Search in Rotated Sorted Array II (with duplicates)."""

    def search(self, nums: List[int], target: int) -> bool:
        return search_rotated_with_duplicates(nums, target)



# ─── 3. ASCII Search Trace Visualizer & Benchmark Suite ──────────────────────


def visualize_rotated_search_trace(nums: List[int], target: int) -> str:
    """
    Generates an ASCII step-by-step visual trace of the one-pass binary search.

    Shows pointers lo, mid, hi, sorted half determination, and boundary updates.

    Args:
        nums: Rotated sorted list of integers.
        target: Target value to search.

    Returns:
        Formatted multi-line ASCII string.
    """
    _validate_input(nums, target)
    lines: List[str] = []
    lines.append("=" * 78)
    lines.append(f"ROTATED ARRAY BINARY SEARCH TRACE (Target: {target}, Size: {len(nums)})")
    lines.append("=" * 78)

    if not nums:
        lines.append("Array is empty: returns -1 immediately.")
        lines.append("=" * 78)
        return "\n".join(lines)

    # Display array with indices
    idx_str = "Index:  " + "  ".join(f"{i:3d}" for i in range(len(nums)))
    val_str = "Array:  " + "  ".join(f"{v:3d}" for v in nums)
    lines.append(idx_str)
    lines.append(val_str)
    lines.append("-" * 78)

    header = f"{'Step':<5} | {'lo':<4} | {'mid':<4} | {'hi':<4} | {'nums[mid]':<9} | {'Sorted Half':<12} | {'Decision / Next Bound'}"
    lines.append(header)
    lines.append("-" * 78)

    lo, hi = 0, len(nums) - 1
    step = 1
    found_idx = -1

    while lo <= hi:
        mid = lo + (hi - lo) // 2
        mid_val = nums[mid]

        if mid_val == target:
            lines.append(
                f"{step:<5} | {lo:<4} | {mid:<4} | {hi:<4} | {mid_val:<9} | {'FOUND':<12} | "
                f"nums[{mid}] == {target} -> target found at index {mid}!"
            )
            found_idx = mid
            break

        if nums[lo] <= mid_val:
            sorted_half = "Left [lo..mid]"
            if nums[lo] <= target < mid_val:
                action = f"{nums[lo]} <= {target} < {mid_val} -> hi = mid - 1 ({mid - 1})"
                hi = mid - 1
            else:
                action = f"{target} outside left sorted -> lo = mid + 1 ({mid + 1})"
                lo = mid + 1
        else:
            sorted_half = "Right [mid..hi]"
            if mid_val < target <= nums[hi]:
                action = f"{mid_val} < {target} <= {nums[hi]} -> lo = mid + 1 ({mid + 1})"
                lo = mid + 1
            else:
                action = f"{target} outside right sorted -> hi = mid - 1 ({mid - 1})"
                hi = mid - 1

        lines.append(f"{step:<5} | {lo:<4} | {mid:<4} | {hi:<4} | {mid_val:<9} | {sorted_half:<12} | {action}")
        step += 1

    lines.append("-" * 78)
    if found_idx != -1:
        lines.append(f"RESULT: Found target {target} at index {found_idx} in {step} step(s).")
    else:
        lines.append(f"RESULT: Target {target} NOT FOUND in array (returned -1).")
    lines.append("=" * 78)

    return "\n".join(lines)


def benchmark_rotated_search_algorithms(
    sizes: Optional[List[int]] = None, iterations: int = 200
) -> List[Dict[str, Any]]:
    """
    Benchmarks one-pass, two-pass, linear search, and duplicates search.

    Args:
        sizes: Array sizes to benchmark.
        iterations: Repetitions per size.

    Returns:
        List of result dictionaries.
    """
    if sizes is None:
        sizes = [100, 1_000, 10_000, 50_000]

    results: List[Dict[str, Any]] = []

    for n in sizes:
        # Create rotated sorted array of size n with pivot at n // 3
        pivot = n // 3
        unrotated = list(range(n))
        rotated = unrotated[pivot:] + unrotated[:pivot]
        target = rotated[n // 2]  # guaranteed target

        # 1. One-pass search
        t0 = time.perf_counter()
        for _ in range(iterations):
            search_rotated_sorted_one_pass(rotated, target)
        one_pass_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 2. Two-pass search
        t0 = time.perf_counter()
        for _ in range(iterations):
            search_rotated_two_pass(rotated, target)
        two_pass_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 3. Linear search
        t0 = time.perf_counter()
        for _ in range(iterations):
            _ = rotated.index(target) if target in rotated else -1
        linear_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 4. Duplicates search
        t0 = time.perf_counter()
        for _ in range(iterations):
            search_rotated_with_duplicates(rotated, target)
        dup_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        results.append({
            "size": n,
            "one_pass_us": round(one_pass_us, 3),
            "two_pass_us": round(two_pass_us, 3),
            "linear_us": round(linear_us, 3),
            "dup_us": round(dup_us, 3),
            "speedup_vs_linear": round(linear_us / max(one_pass_us, 1e-9), 1),
        })

    return results


def format_benchmark_table(results: List[Dict[str, Any]]) -> str:
    """Formats benchmark results as an ASCII table."""
    lines: List[str] = []
    lines.append("+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 16 + "+" + "-" * 13 + "+")
    lines.append(f"| {'Size':^8} | {'One-Pass (µs)':^13} | {'Two-Pass (µs)':^13} | {'Linear (µs)':^13} | {'Duplicates (µs)':^14} | {'Speedup':^11} |")
    lines.append("+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 16 + "+" + "-" * 13 + "+")

    for r in results:
        lines.append(
            f"| {r['size']:>8d} | {r['one_pass_us']:>13.3f} | {r['two_pass_us']:>13.3f} | "
            f"{r['linear_us']:>13.3f} | {r['dup_us']:>14.3f} | {r['speedup_vs_linear']:>10.1f}x |"
        )
    lines.append("+" + "-" * 10 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 16 + "+" + "-" * 13 + "+")
    return "\n".join(lines)



# ─── 4. Unit Test Suite (Embedded) ───────────────────────────────────────────


class TestSearchRotatedSortedArray(unittest.TestCase):
    """Comprehensive test suite for rotated sorted array search."""

    def test_leetcode_examples_33(self):
        sol = Solution()
        self.assertEqual(sol.search([4, 5, 6, 7, 0, 1, 2], 0), 4)
        self.assertEqual(sol.search([4, 5, 6, 7, 0, 1, 2], 3), -1)
        self.assertEqual(sol.search([1], 0), -1)
        self.assertEqual(sol.search([1], 1), 0)

    def test_all_rotations_exhaustive(self):
        base = [10, 20, 30, 40, 50, 60, 70]
        n = len(base)
        for rot in range(n):
            rotated = base[rot:] + base[:rot]
            # Verify pivot finding
            expected_pivot = (n - rot) % n
            self.assertEqual(find_rotation_pivot(rotated), expected_pivot)

            # Test finding every element in both algorithms
            for target in base:
                expected_idx = rotated.index(target)
                self.assertEqual(search_rotated_sorted_one_pass(rotated, target), expected_idx)
                self.assertEqual(search_rotated_two_pass(rotated, target), expected_idx)

            # Test missing elements
            self.assertEqual(search_rotated_sorted_one_pass(rotated, 999), -1)
            self.assertEqual(search_rotated_two_pass(rotated, 999), -1)

    def test_two_element_arrays(self):
        self.assertEqual(search_rotated_sorted_one_pass([3, 1], 1), 1)
        self.assertEqual(search_rotated_sorted_one_pass([3, 1], 3), 0)
        self.assertEqual(search_rotated_sorted_one_pass([3, 1], 2), -1)
        self.assertEqual(search_rotated_two_pass([3, 1], 1), 1)
        self.assertEqual(search_rotated_two_pass([3, 1], 3), 0)
        self.assertEqual(search_rotated_two_pass([3, 1], 2), -1)

    def test_unrotated_array(self):
        arr = [1, 3, 5, 7, 9]
        self.assertEqual(find_rotation_pivot(arr), 0)
        self.assertEqual(search_rotated_sorted_one_pass(arr, 5), 2)
        self.assertEqual(search_rotated_two_pass(arr, 5), 2)
        self.assertEqual(search_rotated_sorted_one_pass(arr, 4), -1)

    def test_leetcode_81_duplicates(self):
        sol81 = Solution81()
        self.assertTrue(sol81.search([2, 5, 6, 0, 0, 1, 2], 0))
        self.assertFalse(sol81.search([2, 5, 6, 0, 0, 1, 2], 3))

        # Ambiguous pivot cases where lo == mid == hi
        self.assertTrue(search_rotated_with_duplicates([1, 0, 1, 1, 1], 0))
        self.assertTrue(search_rotated_with_duplicates([1, 1, 1, 0, 1], 0))
        self.assertTrue(search_rotated_with_duplicates([2, 2, 2, 0, 2, 2, 2, 2, 2], 0))
        self.assertFalse(search_rotated_with_duplicates([2, 2, 2, 2, 2], 3))
        self.assertTrue(search_rotated_with_duplicates([1, 3, 1, 1, 1], 3))

    def test_empty_and_single(self):
        self.assertEqual(search_rotated_sorted_one_pass([], 5), -1)
        self.assertEqual(search_rotated_two_pass([], 5), -1)
        self.assertFalse(search_rotated_with_duplicates([], 5))
        self.assertEqual(find_rotation_pivot([42]), 0)

    def test_metrics_collection(self):
        nums = [4, 5, 6, 7, 0, 1, 2]
        metrics = search_rotated_with_metrics(nums, 0)
        self.assertEqual(metrics["index"], 4)
        self.assertTrue(metrics["found"])
        self.assertGreater(metrics["iterations"], 0)
        self.assertGreater(metrics["elements_inspected"], 0)
        self.assertIn("elapsed_us", metrics)

    def test_type_and_value_validation(self):
        with self.assertRaises(TypeError):
            search_rotated_sorted_one_pass("not a list", 1)  # type: ignore
        with self.assertRaises(TypeError):
            search_rotated_sorted_one_pass([1, 2, 3], "1")  # type: ignore
        with self.assertRaises(TypeError):
            search_rotated_sorted_one_pass([1, "2", 3], 2)  # type: ignore
        with self.assertRaises(ValueError):
            find_rotation_pivot([])

    def test_visualizer_and_benchmark(self):
        trace = visualize_rotated_search_trace([4, 5, 6, 7, 0, 1, 2], 0)
        self.assertIn("ROTATED ARRAY BINARY SEARCH TRACE", trace)
        self.assertIn("RESULT: Found target 0", trace)

        bench = benchmark_rotated_search_algorithms([50], iterations=5)
        table = format_benchmark_table(bench)
        self.assertIn("One-Pass (µs)", table)



# ─── 5. Demonstration CLI Runner ──────────────────────────────────────────────


def main() -> None:
    """Demonstration CLI entrypoint for Day 97."""
    demo_nums = [4, 5, 6, 7, 0, 1, 2]
    demo_target = 0

    print("\n" + "=" * 78)
    print("DAY 97: SEARCH IN ROTATED SORTED ARRAY (LEETCODE 33 & 81)")
    print("=" * 78)

    print("\n[1] Trace of One-Pass Binary Search:")
    print(visualize_rotated_search_trace(demo_nums, demo_target))

    print("\n[2] Rotation Pivot Detection:")
    pivot = find_rotation_pivot(demo_nums)
    print(f"    Array: {demo_nums}")
    print(f"    Detected pivot index: {pivot} (Value: {demo_nums[pivot]})")

    print("\n[3] LeetCode 81 (Search with Duplicates):")
    dup_array = [2, 5, 6, 0, 0, 1, 2]
    for target in [0, 3, 5]:
        found = search_rotated_with_duplicates(dup_array, target)
        print(f"    Array: {dup_array} | Target: {target} -> Found: {found}")

    print("\n[4] Execution Performance Benchmark:")
    bench_results = benchmark_rotated_search_algorithms([100, 1_000, 10_000, 50_000], iterations=100)
    print(format_benchmark_table(bench_results))
    print("\nDone.")


if __name__ == "__main__":
    main()
