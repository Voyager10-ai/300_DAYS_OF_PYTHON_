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
