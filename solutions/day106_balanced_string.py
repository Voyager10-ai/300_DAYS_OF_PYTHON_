# Day 106: Replace the Substring for Balanced String (LeetCode 1234)
#
# Problem:
#   You are given a string s of length n containing only four kinds of characters:
#   'Q', 'W', 'E', and 'R'. A string is said to be balanced if each of its characters
#   appears n / 4 times where n is the length of the string.
#   Return the minimum length of the substring that can be replaced with any other
#   string of the same length to make s balanced. If s is already balanced, return 0.
#
# Mathematical / Algorithmic Insight:
#   A window s[left..right] can be replaced to balance the entire string iff every
#   character *outside* the window appears at most target = n // 4 times.
#   Because inside the window we can freely choose replacement characters to top up
#   whichever characters are below target.
#   Sliding Window:
#     - Count total frequencies of Q, W, E, R.
#     - Expand right, decrementing count[s[right]] (removing it from outside counts).
#     - While all outside counts <= target, record window length and shrink left
#       (incrementing count[s[left]] back into outside counts).
#
#   Time Complexity: O(n) single pass sliding window
#   Space Complexity: O(1) fixed alphabet of 4 characters

import time
import unittest
from collections import Counter
from typing import List, Dict, Any, Tuple, Optional


VALID_CHARS = ("Q", "W", "E", "R")


# ─── 1. Validation & Core Sliding Window Solver (LeetCode 1234) ──────────────


def _validate_balanced_input(s: str) -> int:
    """Validates that s is a string of Q/W/E/R with length divisible by 4."""
    if not isinstance(s, str):
        raise TypeError(f"s must be a string, got {type(s).__name__}")
    n = len(s)
    if n == 0 or n % 4 != 0:
        raise ValueError(f"String length must be a positive multiple of 4, got {n}")
    for idx, ch in enumerate(s):
        if ch not in VALID_CHARS:
            raise ValueError(f"Invalid character '{ch}' at index {idx}; allowed: Q, W, E, R")
    return n // 4


def balanced_string_min_length(s: str) -> int:
    """
    Finds the minimum substring length to replace so Q/W/E/R each occur n // 4 times.

    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    target = _validate_balanced_input(s)
    n = len(s)
    counts = Counter(s)

    # Already balanced?
    if all(counts[ch] == target for ch in VALID_CHARS):
        return 0

    best = n
    left = 0

    for right, ch in enumerate(s):
        counts[ch] -= 1
        while (
            left < n
            and counts["Q"] <= target
            and counts["W"] <= target
            and counts["E"] <= target
            and counts["R"] <= target
        ):
            best = min(best, right - left + 1)
            counts[s[left]] += 1
            left += 1

    return best


def balanced_string_with_metrics(s: str) -> Dict[str, Any]:
    """
    Computes minimum replacement window length with frequency surplus/deficit metrics.
    """
    start_time = time.perf_counter()
    target = _validate_balanced_input(s)
    counts = Counter(s)
    surplus = {ch: max(0, counts.get(ch, 0) - target) for ch in VALID_CHARS}
    deficit = {ch: max(0, target - counts.get(ch, 0)) for ch in VALID_CHARS}

    min_len = balanced_string_min_length(s)
    elapsed_us = (time.perf_counter() - start_time) * 1_000_000

    return {
        "length": len(s),
        "target_per_char": target,
        "frequencies": {ch: counts.get(ch, 0) for ch in VALID_CHARS},
        "surplus": surplus,
        "deficit": deficit,
        "min_replace_length": min_len,
        "already_balanced": min_len == 0,
        "elapsed_us": round(elapsed_us, 3),
    }


class Solution:
    """LeetCode 1234: Replace the Substring for Balanced String."""

    def balancedString(self, s: str) -> int:
        return balanced_string_min_length(s)
