# Day 105: Subarray Sum Equals K (LeetCode 560)
#
# Problem:
#   Given an array of integers nums and an integer k, return the total number of
#   contiguous subarrays whose sum equals k.
#
# Mathematical Insight:
#   Let prefix[i] = nums[0] + nums[1] + ... + nums[i - 1].
#   The sum of subarray nums[l..r] is prefix[r + 1] - prefix[l].
#   Therefore, nums[l..r] sums to k iff prefix[l] = prefix[r + 1] - k.
#   By maintaining a hash map of prefix sum frequencies seen so far (initialized
#   with {0: 1} for subarrays starting at index 0), we count all valid subarrays
#   in a single linear pass — even with negative numbers and zeros.
#
#   Time Complexity: O(n) single pass with hash map
#   Space Complexity: O(n) for prefix sum frequency dictionary

import time
import unittest
from collections import defaultdict
from typing import List, Dict, Any, Tuple, Optional


# ─── 1. Validation & Core Prefix-Sum Hash Map Solver (LeetCode 560) ──────────


def _validate_inputs(nums: List[int], k: int) -> None:
    """Validates that nums is a list of integers and k is an integer."""
    if not isinstance(nums, list):
        raise TypeError(f"nums must be a list, got {type(nums).__name__}")
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError(f"k must be an integer, got {type(k).__name__}")
    for idx, val in enumerate(nums):
        if not isinstance(val, int) or isinstance(val, bool):
            raise TypeError(f"nums[{idx}] must be an integer, got {type(val).__name__}")


def subarray_sum_equals_k(nums: List[int], k: int) -> int:
    """
    Counts contiguous subarrays whose sum equals k using prefix sum hash map.

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    _validate_inputs(nums, k)

    count = 0
    current_sum = 0
    prefix_counts: Dict[int, int] = defaultdict(int)
    prefix_counts[0] = 1

    for num in nums:
        current_sum += num
        target = current_sum - k
        if target in prefix_counts:
            count += prefix_counts[target]
        prefix_counts[current_sum] += 1

    return count


def subarray_sum_with_metrics(nums: List[int], k: int) -> Dict[str, Any]:
    """
    Counts subarrays summing to k and records detailed execution metrics.

    Returns:
        Dictionary containing count, array_size, target_k, unique_prefix_sums,
        max_prefix_sum, min_prefix_sum, and elapsed_us.
    """
    start_time = time.perf_counter()
    _validate_inputs(nums, k)

    count = 0
    current_sum = 0
    prefix_counts: Dict[int, int] = defaultdict(int)
    prefix_counts[0] = 1
    min_prefix = 0
    max_prefix = 0

    for num in nums:
        current_sum += num
        if current_sum < min_prefix:
            min_prefix = current_sum
        if current_sum > max_prefix:
            max_prefix = current_sum
        target = current_sum - k
        if target in prefix_counts:
            count += prefix_counts[target]
        prefix_counts[current_sum] += 1

    elapsed_us = (time.perf_counter() - start_time) * 1_000_000

    return {
        "count": count,
        "array_size": len(nums),
        "target_k": k,
        "unique_prefix_sums": len(prefix_counts),
        "min_prefix_sum": min_prefix,
        "max_prefix_sum": max_prefix,
        "elapsed_us": round(elapsed_us, 3),
    }


class Solution:
    """LeetCode 560: Subarray Sum Equals K."""

    def subarraySum(self, nums: List[int], k: int) -> int:
        return subarray_sum_equals_k(nums, k)



# ─── 2. Brute-Force Baseline, Subarray Extractor & Longest Subarray ──────────


def subarray_sum_brute_force(nums: List[int], k: int) -> int:
    """
    Counts subarrays summing to k using nested loops in O(n^2) time, O(1) space.
    Useful as a ground-truth reference baseline for testing and benchmarking.
    """
    _validate_inputs(nums, k)
    n = len(nums)
    count = 0
    for i in range(n):
        running = 0
        for j in range(i, n):
            running += nums[j]
            if running == k:
                count += 1
    return count


def find_all_subarrays_with_sum_k(nums: List[int], k: int) -> List[Tuple[int, int, List[int]]]:
    """
    Returns all contiguous subarrays summing to k as (start_idx, end_idx, slice).

    Args:
        nums: List of integers.
        k: Target sum.

    Returns:
        List of tuples (start, end_inclusive, subarray_values).
    """
    _validate_inputs(nums, k)
    results: List[Tuple[int, int, List[int]]] = []
    prefix_indices: Dict[int, List[int]] = defaultdict(list)
    prefix_indices[0].append(-1)

    current_sum = 0
    for idx, num in enumerate(nums):
        current_sum += num
        target = current_sum - k
        if target in prefix_indices:
            for start_prev in prefix_indices[target]:
                start = start_prev + 1
                results.append((start, idx, nums[start:idx + 1]))
        prefix_indices[current_sum].append(idx)

    return results


def longest_subarray_with_sum_k(nums: List[int], k: int) -> int:
    """
    Finds the length of the longest contiguous subarray summing to k (LeetCode 325).

    Stores only the EARLIEST index where each prefix sum occurs.
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    _validate_inputs(nums, k)
    first_seen: Dict[int, int] = {0: -1}
    current_sum = 0
    max_len = 0

    for idx, num in enumerate(nums):
        current_sum += num
        target = current_sum - k
        if target in first_seen:
            length = idx - first_seen[target]
            if length > max_len:
                max_len = length
        if current_sum not in first_seen:
            first_seen[current_sum] = idx

    return max_len



# ─── 3. ASCII Prefix-Sum Trace Visualizer & Benchmark Suite ──────────────────


def visualize_prefix_sum_trace(nums: List[int], k: int) -> str:
    """
    Renders an ASCII table tracing running prefix sums, target lookups, and matches.

    Args:
        nums: List of integers.
        k: Target subarray sum.

    Returns:
        Formatted multi-line ASCII trace string.
    """
    _validate_inputs(nums, k)
    lines: List[str] = []
    lines.append("=" * 78)
    lines.append(f"SUBARRAY SUM EQUALS K TRACE (Target k = {k}, Size = {len(nums)})")
    lines.append(f"Array: {nums}")
    lines.append("=" * 78)

    header = f"{'Idx':<4} | {'Val':<6} | {'Prefix':<8} | {'Need(P-k)':<10} | {'Hits':<5} | {'Total':<6} | {'Matched Subarrays'}"
    lines.append(header)
    lines.append("-" * 78)

    prefix_indices: Dict[int, List[int]] = defaultdict(list)
    prefix_indices[0].append(-1)
    current_sum = 0
    total_hits = 0

    for idx, num in enumerate(nums):
        current_sum += num
        target = current_sum - k
        prev_list = prefix_indices.get(target, [])
        hits = len(prev_list)
        total_hits += hits

        if hits:
            slices = [f"[{p + 1}..{idx}]={nums[p + 1:idx + 1]}" for p in prev_list]
            match_str = ", ".join(slices)
        else:
            match_str = "-"

        lines.append(
            f"{idx:<4d} | {num:<6d} | {current_sum:<8d} | {target:<10d} | "
            f"{hits:<5d} | {total_hits:<6d} | {match_str}"
        )
        prefix_indices[current_sum].append(idx)

    lines.append("-" * 78)
    lines.append(f"RESULT: {total_hits} contiguous subarray(s) sum to {k}.")
    lines.append("=" * 78)
    return "\n".join(lines)


def benchmark_subarray_sum_algorithms(
    sizes: Optional[List[int]] = None,
    iterations: int = 50,
) -> List[Dict[str, Any]]:
    """
    Benchmarks O(n) prefix-sum hash map against O(n^2) brute-force baseline.
    """
    import random

    if sizes is None:
        sizes = [50, 200, 500, 1_000]

    results: List[Dict[str, Any]] = []
    for n in sizes:
        nums = [random.randint(-10, 10) for _ in range(n)]
        k = 5

        t0 = time.perf_counter()
        for _ in range(iterations):
            subarray_sum_equals_k(nums, k)
        hash_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        brute_iters = max(1, iterations // 5)
        t0 = time.perf_counter()
        for _ in range(brute_iters):
            subarray_sum_brute_force(nums, k)
        brute_us = ((time.perf_counter() - t0) / brute_iters) * 1_000_000

        results.append({
            "size": n,
            "hash_map_us": round(hash_us, 2),
            "brute_force_us": round(brute_us, 2),
            "speedup": round(brute_us / max(hash_us, 1e-6), 1),
        })

    return results


def format_benchmark_table(results: List[Dict[str, Any]]) -> str:
    """Formats benchmark results into an ASCII table."""
    lines: List[str] = []
    lines.append("+" + "-" * 10 + "+" + "-" * 17 + "+" + "-" * 18 + "+" + "-" * 13 + "+")
    lines.append(f"| {'Size (n)':^8} | {'Hash Map (µs)':^15} | {'Brute Force (µs)':^16} | {'Speedup':^11} |")
    lines.append("+" + "-" * 10 + "+" + "-" * 17 + "+" + "-" * 18 + "+" + "-" * 13 + "+")

    for r in results:
        lines.append(
            f"| {r['size']:>8,d} | {r['hash_map_us']:>15.2f} | "
            f"{r['brute_force_us']:>16.2f} | {r['speedup']:>10.1f}x |"
        )
    lines.append("+" + "-" * 10 + "+" + "-" * 17 + "+" + "-" * 18 + "+" + "-" * 13 + "+")
    return "\n".join(lines)



# ─── 4. Unit Test Suite (Embedded) ───────────────────────────────────────────


class TestSubarraySumEqualsK(unittest.TestCase):
    """Comprehensive test suite for Subarray Sum Equals K."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.subarraySum([1, 1, 1], 2), 2)
        self.assertEqual(sol.subarraySum([1, 2, 3], 3), 2)

    def test_negatives_and_zeros(self):
        self.assertEqual(subarray_sum_equals_k([0, 0, 0], 0), 6)
        self.assertEqual(subarray_sum_equals_k([1, -1, 0], 0), 3)
        self.assertEqual(subarray_sum_equals_k([3, 4, 7, 2, -3, 1, 4, 2], 7), 4)
        self.assertEqual(subarray_sum_equals_k([-1, -1, 1], 0), 1)

    def test_hash_map_matches_brute_force(self):
        cases = [
            ([1, 1, 1], 2),
            ([1, 2, 3], 3),
            ([0, 0, 0, 0], 0),
            ([3, 4, 7, 2, -3, 1, 4, 2], 7),
            ([], 0),
            ([5], 5),
            ([5], 3),
            ([-5, 5, -5, 5], 0),
        ]
        for nums, k in cases:
            self.assertEqual(
                subarray_sum_equals_k(nums, k),
                subarray_sum_brute_force(nums, k),
                f"Mismatch for nums={nums}, k={k}",
            )

    def test_extract_all_subarrays(self):
        found = find_all_subarrays_with_sum_k([1, 2, 3], 3)
        self.assertEqual(len(found), 2)
        for start, end, sub in found:
            self.assertEqual(sum(sub), 3)
            self.assertEqual(end - start + 1, len(sub))

    def test_longest_subarray(self):
        self.assertEqual(longest_subarray_with_sum_k([1, -1, 5, -2, 3], 3), 4)
        self.assertEqual(longest_subarray_with_sum_k([-2, -1, 2, 1], 1), 2)
        self.assertEqual(longest_subarray_with_sum_k([1, 2, 3], 100), 0)

    def test_metrics_collection(self):
        m = subarray_sum_with_metrics([3, 4, 7, 2, -3, 1, 4, 2], 7)
        self.assertEqual(m["count"], 4)
        self.assertEqual(m["array_size"], 8)
        self.assertEqual(m["target_k"], 7)
        self.assertIn("elapsed_us", m)

    def test_validation_errors(self):
        with self.assertRaises(TypeError):
            subarray_sum_equals_k("invalid", 3)  # type: ignore
        with self.assertRaises(TypeError):
            subarray_sum_equals_k([1, 2, 3], "3")  # type: ignore
        with self.assertRaises(TypeError):
            subarray_sum_equals_k([1, "2", 3], 3)  # type: ignore
        with self.assertRaises(TypeError):
            subarray_sum_equals_k([1, True, 3], 3)  # type: ignore

    def test_visualizer_and_benchmark(self):
        trace = visualize_prefix_sum_trace([1, 1, 1], 2)
        self.assertIn("SUBARRAY SUM EQUALS K TRACE", trace)
        self.assertIn("RESULT: 2 contiguous subarray(s) sum to 2.", trace)

        bench = benchmark_subarray_sum_algorithms([30], iterations=5)
        tbl = format_benchmark_table(bench)
        self.assertIn("Hash Map (µs)", tbl)



# ─── 5. Demonstration CLI Runner ──────────────────────────────────────────────


def main() -> None:
    """Demonstration CLI entrypoint for Day 105."""
    nums = [3, 4, 7, 2, -3, 1, 4, 2]
    k = 7

    print("\n" + "=" * 78)
    print("DAY 105: SUBARRAY SUM EQUALS K (LEETCODE 560 & 325)")
    print("=" * 78)

    print("\n[1] Prefix-Sum Trace:")
    print(visualize_prefix_sum_trace(nums, k))

    print("\n[2] All Matching Subarrays & Longest Length:")
    matches = find_all_subarrays_with_sum_k(nums, k)
    for start, end, sub in matches:
        print(f"    [{start}..{end}] -> {sub} (sum = {sum(sub)})")
    print(f"    Longest subarray length summing to {k}: {longest_subarray_with_sum_k(nums, k)}")

    print("\n[3] Execution Performance Benchmark:")
    bench_results = benchmark_subarray_sum_algorithms([50, 200, 500, 1_000], iterations=40)
    print(format_benchmark_table(bench_results))
    print("\nDone.")


if __name__ == "__main__":
    main()
