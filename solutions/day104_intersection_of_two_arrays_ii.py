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
