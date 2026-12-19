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
