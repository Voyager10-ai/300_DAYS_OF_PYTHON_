# Day 104: Intersection of Two Arrays II (LeetCode 350)
#
# Problem:
#   Given two integer arrays nums1 and nums2, return an array of their intersection.
#   Each element in the result must appear as many times as it shows in both arrays
#   and you may return the result in any order.
#
# Follow-up Questions:
#   1. What if the given array is already sorted? How would you optimize your algorithm?
#      -> Two-pointer linear scan in O(N + M) time and O(1) auxiliary space.
#   2. What if nums1's size is small compared to nums2's size? Which algorithm is better?
#      -> Hash map on smaller array O(min(N, M)) space or binary search in sorted larger array.
#   3. What if elements of nums2 are stored on disk and memory is limited?
#      -> External stream simulation: load frequencies of nums1 in memory, stream nums2 chunks.
#
# Mathematical Insight:
#   Multi-set intersection: for each unique value x,
#     count_in_intersection(x) = min(count_in_nums1(x), count_in_nums2(x)).
#   Time Complexity: O(N + M) hash map or two pointers; O(M log M + N log M) binary search.
#   Space Complexity: O(min(N, M)) hash map.

import time
import unittest
from collections import Counter
from typing import List, Dict, Any, Tuple, Optional, Iterable


# ─── 1. Validation & Core Solvers (LeetCode 350) ──────────────────────────────


def _validate_arrays(nums1: List[int], nums2: List[int]) -> None:
    """Validates that nums1 and nums2 are lists of integers."""
    if not isinstance(nums1, list):
        raise TypeError(f"nums1 must be a list, got {type(nums1).__name__}")
    if not isinstance(nums2, list):
        raise TypeError(f"nums2 must be a list, got {type(nums2).__name__}")

    for idx, x in enumerate(nums1):
        if not isinstance(x, int) or isinstance(x, bool):
            raise TypeError(f"nums1[{idx}] must be an integer, got {type(x).__name__}")

    for idx, x in enumerate(nums2):
        if not isinstance(x, int) or isinstance(x, bool):
            raise TypeError(f"nums2[{idx}] must be an integer, got {type(x).__name__}")


def intersect_hash_map(nums1: List[int], nums2: List[int]) -> List[int]:
    """
    Computes multiset intersection using hash map frequency counter.

    Optimizes memory by building frequency table on the smaller array.
    Time Complexity: O(N + M)
    Space Complexity: O(min(N, M))
    """
    _validate_arrays(nums1, nums2)

    # Ensure nums1 is smaller to minimize space
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    counts = Counter(nums1)
    intersection: List[int] = []

    for num in nums2:
        if counts.get(num, 0) > 0:
            intersection.append(num)
            counts[num] -= 1

    return intersection


def intersect_two_pointers(nums1: List[int], nums2: List[int], is_sorted: bool = False) -> List[int]:
    """
    Computes multiset intersection using two pointers.

    Ideal if inputs are already sorted (O(1) aux space).
    Time Complexity: O(N log N + M log M) if unsorted, O(N + M) if sorted.
    Space Complexity: O(1) auxiliary space (excluding output).
    """
    _validate_arrays(nums1, nums2)

    a1 = nums1 if is_sorted else sorted(nums1)
    a2 = nums2 if is_sorted else sorted(nums2)

    i = 0
    j = 0
    n1 = len(a1)
    n2 = len(a2)
    intersection: List[int] = []

    while i < n1 and j < n2:
        if a1[i] == a2[j]:
            intersection.append(a1[i])
            i += 1
            j += 1
        elif a1[i] < a2[j]:
            i += 1
        else:
            j += 1

    return intersection


def intersect_with_metrics(nums1: List[int], nums2: List[int]) -> Dict[str, Any]:
    """
    Computes intersection and returns multi-set frequency metrics and execution time.

    Returns:
        Dictionary containing result list, overlap count, frequency summary, and elapsed_us.
    """
    start_time = time.perf_counter()
    _validate_arrays(nums1, nums2)

    result = intersect_hash_map(nums1, nums2)
    elapsed_us = (time.perf_counter() - start_time) * 1_000_000

    c1 = Counter(nums1)
    c2 = Counter(nums2)
    common_keys = set(c1.keys()) & set(c2.keys())

    freq_summary = {
        k: {"nums1_freq": c1[k], "nums2_freq": c2[k], "intersect_freq": min(c1[k], c2[k])}
        for k in common_keys
    }

    return {
        "intersection": result,
        "intersection_size": len(result),
        "len_nums1": len(nums1),
        "len_nums2": len(nums2),
        "common_unique_elements": len(common_keys),
        "frequency_breakdown": freq_summary,
        "elapsed_us": round(elapsed_us, 3),
    }


class Solution:
    """LeetCode 350: Intersection of Two Arrays II."""

    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        return intersect_hash_map(nums1, nums2)



# ─── 2. Binary Search Intersection & External Stream Simulator ───────────────


def intersect_binary_search(nums1: List[int], nums2: List[int]) -> List[int]:
    """
    Computes multiset intersection using binary search on the sorted larger array.

    Ideal when one array is vastly smaller than the other (N << M).
    Time Complexity: O(M log M + N log M) where M >= N.
    Space Complexity: O(1) auxiliary space (beyond output).
    """
    _validate_arrays(nums1, nums2)

    # Sort the smaller array into nums1 and larger array into nums2
    s1 = sorted(nums1)
    s2 = sorted(nums2)
    if len(s1) > len(s2):
        s1, s2 = s2, s1

    intersection: List[int] = []
    start_idx = 0
    n2 = len(s2)

    for target in s1:
        # Binary search for first occurrence >= target starting at start_idx
        lo = start_idx
        hi = n2 - 1
        found_idx = -1

        while lo <= hi:
            mid = lo + (hi - lo) // 2
            if s2[mid] >= target:
                if s2[mid] == target:
                    found_idx = mid
                hi = mid - 1
            else:
                lo = mid + 1

        if found_idx != -1:
            intersection.append(target)
            start_idx = found_idx + 1
            if start_idx >= n2:
                break

    return intersection


def simulate_external_stream_intersection(
    nums1: List[int],
    nums2_chunks: Iterable[List[int]],
) -> List[int]:
    """
    Simulates external disk/stream intersection when nums2 is too large to fit in memory.

    Follow-up 3: nums1 frequencies are held in memory. Chunks of nums2 are streamed
    from disk sequentially and matched against the in-memory frequency map.
    Terminates early as soon as all elements of nums1 are satisfied.

    Args:
        nums1: Small array held in memory.
        nums2_chunks: Iterable generator yielding chunks of nums2 from disk.

    Returns:
        List of intersected values.
    """
    if not isinstance(nums1, list):
        raise TypeError(f"nums1 must be a list, got {type(nums1).__name__}")

    counts = Counter(nums1)
    remaining_to_find = len(nums1)
    intersection: List[int] = []

    for chunk in nums2_chunks:
        if not isinstance(chunk, list):
            raise TypeError("Stream chunk must be a list of integers")
        for num in chunk:
            if counts.get(num, 0) > 0:
                intersection.append(num)
                counts[num] -= 1
                remaining_to_find -= 1
                if remaining_to_find == 0:
                    return intersection

    return intersection



# ─── 3. ASCII Overlap Histogram Visualizer & Benchmark Suite ─────────────────


def visualize_array_intersection(nums1: List[int], nums2: List[int]) -> str:
    """
    Renders an ASCII frequency overlap diagram showing element distributions across arrays.

    Args:
        nums1: First array.
        nums2: Second array.

    Returns:
        Formatted ASCII multi-line diagram.
    """
    _validate_arrays(nums1, nums2)
    c1 = Counter(nums1)
    c2 = Counter(nums2)
    all_keys = sorted(set(c1.keys()) | set(c2.keys()))
    inter = sorted(intersect_hash_map(nums1, nums2))

    lines: List[str] = []
    lines.append("=" * 76)
    lines.append("ARRAY MULTISET INTERSECTION HISTOGRAM")
    lines.append(f"nums1 size: {len(nums1)} | nums2 size: {len(nums2)} | Intersection size: {len(inter)}")
    lines.append("=" * 76)

    header = f"{'Value':<8} | {'nums1 Freq':<14} | {'nums2 Freq':<14} | {'Overlap (min)':<14} | {'Visual Overlap'}"
    lines.append(header)
    lines.append("-" * 76)

    for k in all_keys:
        f1 = c1.get(k, 0)
        f2 = c2.get(k, 0)
        overlap = min(f1, f2)

        bar1 = "■" * min(f1, 10)
        bar2 = "▲" * min(f2, 10)
        bar_over = "★" * min(overlap, 10)

        lines.append(
            f"{k:<8d} | {f1:<3d} {bar1:<10} | {f2:<3d} {bar2:<10} | "
            f"{overlap:<3d} {bar_over:<10} | min({f1}, {f2}) = {overlap}"
        )

    lines.append("-" * 76)
    lines.append(f"RESULTING INTERSECTION: {inter}")
    lines.append("=" * 76)
    return "\n".join(lines)


def benchmark_intersection_algorithms(
    sizes: Optional[List[Tuple[int, int]]] = None,
    iterations: int = 100,
) -> List[Dict[str, Any]]:
    """
    Benchmarks Hash Map vs Two Pointers vs Binary Search across varying array scales.

    Args:
        sizes: List of (len(nums1), len(nums2)) pairs.
        iterations: Number of test iterations.

    Returns:
        List of benchmark metric dictionaries.
    """
    import random

    if sizes is None:
        sizes = [(100, 100), (100, 1_000), (100, 10_000), (1_000, 10_000)]

    results: List[Dict[str, Any]] = []

    for n1, n2 in sizes:
        nums1 = [random.randint(1, 100) for _ in range(n1)]
        nums2 = [random.randint(1, 100) for _ in range(n2)]

        # 1. Hash Map
        t0 = time.perf_counter()
        for _ in range(iterations):
            intersect_hash_map(nums1, nums2)
        hash_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 2. Two Pointers (Unsorted)
        t0 = time.perf_counter()
        for _ in range(iterations):
            intersect_two_pointers(nums1, nums2, is_sorted=False)
        two_ptr_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 3. Two Pointers (Pre-sorted)
        s1 = sorted(nums1)
        s2 = sorted(nums2)
        t0 = time.perf_counter()
        for _ in range(iterations):
            intersect_two_pointers(s1, s2, is_sorted=True)
        presorted_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 4. Binary Search
        t0 = time.perf_counter()
        for _ in range(iterations):
            intersect_binary_search(nums1, nums2)
        bs_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        results.append({
            "size": f"{n1}x{n2}",
            "hash_map_us": round(hash_us, 2),
            "two_pointer_us": round(two_ptr_us, 2),
            "presorted_us": round(presorted_us, 2),
            "binary_search_us": round(bs_us, 2),
            "speedup_hash_vs_2ptr": round(two_ptr_us / max(hash_us, 1e-6), 2),
        })

    return results


def format_benchmark_table(results: List[Dict[str, Any]]) -> str:
    """Formats benchmark results into an ASCII table."""
    lines: List[str] = []
    lines.append("+" + "-" * 14 + "+" + "-" * 16 + "+" + "-" * 18 + "+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 12 + "+")
    lines.append(f"| {'Scale (N x M)':^12} | {'Hash Map (µs)':^14} | {'Two Pointer (µs)':^16} | {'Pre-sorted(µs)':^14} | {'Binary Src(µs)':^14} | {'Speedup':^10} |")
    lines.append("+" + "-" * 14 + "+" + "-" * 16 + "+" + "-" * 18 + "+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 12 + "+")

    for r in results:
        lines.append(
            f"| {r['size']:^12} | {r['hash_map_us']:>14.2f} | "
            f"{r['two_pointer_us']:>16.2f} | {r['presorted_us']:>14.2f} | "
            f"{r['binary_search_us']:>14.2f} | {r['speedup_hash_vs_2ptr']:>9.2f}x |"
        )
    lines.append("+" + "-" * 14 + "+" + "-" * 16 + "+" + "-" * 18 + "+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 12 + "+")
    return "\n".join(lines)



# ─── 4. Unit Test Suite (Embedded) ───────────────────────────────────────────


class TestIntersectionOfTwoArraysII(unittest.TestCase):
    """Comprehensive test suite for multiset intersection solvers."""

    def test_leetcode_examples(self):
        sol = Solution()
        res1 = sol.intersect([1, 2, 2, 1], [2, 2])
        self.assertEqual(sorted(res1), [2, 2])

        res2 = sol.intersect([4, 9, 5], [9, 4, 9, 8, 4])
        self.assertEqual(sorted(res2), [4, 9])

    def test_algorithm_equivalence(self):
        test_pairs = [
            ([1, 2, 2, 1], [2, 2]),
            ([4, 9, 5], [9, 4, 9, 8, 4]),
            ([1, 2, 3, 4], [5, 6, 7, 8]),
            ([3, 1, 2], [1, 1, 1]),
            ([-1, -2, 0, 5, 5], [-2, -2, 5, 0]),
            ([7, 7, 7, 7], [7, 7]),
            ([], [1, 2, 3]),
        ]
        for a, b in test_pairs:
            h_res = sorted(intersect_hash_map(a, b))
            tp_res = sorted(intersect_two_pointers(a, b))
            bs_res = sorted(intersect_binary_search(a, b))
            self.assertEqual(h_res, tp_res, f"Mismatch HM vs 2P on {a}, {b}")
            self.assertEqual(h_res, bs_res, f"Mismatch HM vs BS on {a}, {b}")

    def test_presorted_flag(self):
        s1 = [1, 2, 2, 4, 9]
        s2 = [2, 2, 5, 9, 10]
        res = intersect_two_pointers(s1, s2, is_sorted=True)
        self.assertEqual(res, [2, 2, 9])

    def test_external_stream_simulation(self):
        nums1 = [4, 9, 5]
        chunks = [[9, 1], [4, 8], [9, 5]]
        res = simulate_external_stream_intersection(nums1, chunks)
        self.assertEqual(sorted(res), [4, 5, 9])

    def test_metrics_collection(self):
        m = intersect_with_metrics([1, 2, 2, 1], [2, 2])
        self.assertEqual(sorted(m["intersection"]), [2, 2])
        self.assertEqual(m["intersection_size"], 2)
        self.assertEqual(m["len_nums1"], 4)
        self.assertEqual(m["len_nums2"], 2)
        self.assertIn(2, m["frequency_breakdown"])
        self.assertEqual(m["frequency_breakdown"][2]["intersect_freq"], 2)
        self.assertIn("elapsed_us", m)

    def test_validation_errors(self):
        with self.assertRaises(TypeError):
            intersect_hash_map("invalid", [1, 2])  # type: ignore
        with self.assertRaises(TypeError):
            intersect_hash_map([1, 2], "invalid")  # type: ignore
        with self.assertRaises(TypeError):
            intersect_hash_map([1, "2"], [1, 2])  # type: ignore
        with self.assertRaises(TypeError):
            intersect_hash_map([1, 2], [1, True])  # type: ignore

    def test_visualizer_and_benchmark(self):
        diag = visualize_array_intersection([1, 2, 2], [2, 3])
        self.assertIn("ARRAY MULTISET INTERSECTION HISTOGRAM", diag)
        self.assertIn("RESULTING INTERSECTION", diag)

        bench = benchmark_intersection_algorithms([(20, 20)], iterations=5)
        tbl = format_benchmark_table(bench)
        self.assertIn("Scale (N x M)", tbl)



# ─── 5. Demonstration CLI Runner ──────────────────────────────────────────────


def main() -> None:
    """Demonstration CLI entrypoint for Day 104."""
    nums1 = [4, 9, 5, 4, 4]
    nums2 = [9, 4, 9, 8, 4]

    print("\n" + "=" * 76)
    print("DAY 104: INTERSECTION OF TWO ARRAYS II (LEETCODE 350)")
    print("=" * 76)

    print("\n[1] Frequency Overlap Histogram:")
    print(visualize_array_intersection(nums1, nums2))

    print("\n[2] Detailed Overlap Metrics:")
    metrics = intersect_with_metrics(nums1, nums2)
    for key, val in metrics.items():
        if key != "frequency_breakdown":
            print(f"    {key:<25}: {val}")
    print("    Frequency Breakdown:")
    for num, details in metrics["frequency_breakdown"].items():
        print(f"       Value {num}: nums1={details['nums1_freq']}, nums2={details['nums2_freq']} -> Overlap={details['intersect_freq']}")

    print("\n[3] Execution Performance Benchmark:")
    bench_results = benchmark_intersection_algorithms([(100, 100), (100, 1_000), (100, 10_000)], iterations=50)
    print(format_benchmark_table(bench_results))
    print("\nDone.")


if __name__ == "__main__":
    main()
