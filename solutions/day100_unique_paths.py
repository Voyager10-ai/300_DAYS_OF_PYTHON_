# Day 100: Unique Paths (LeetCode 62 & 63)
#
# Problem:
#   There is a robot on an m x n grid. The robot is initially located at the
#   top-left corner (i.e., grid[0][0]). The robot tries to move to the bottom-right
#   corner (i.e., grid[m - 1][n - 1]). The robot can only move either down or right
#   at any point in time.
#
#   Given the two integers m and n, return the number of possible unique paths
#   that the robot can take to reach the bottom-right corner.
#
# Mathematical Insight:
#   To reach (m - 1, n - 1) from (0, 0), the robot must make exactly:
#     - (m - 1) Down moves
#     - (n - 1) Right moves
#     - Total moves = (m - 1) + (n - 1) = m + n - 2
#   The number of distinct ways is the binomial coefficient:
#     C(m + n - 2, m - 1) = (m + n - 2)! / ((m - 1)! * (n - 1)!)
#   Time Complexity: O(min(m, n)) using combinatorics, or O(m * n) using DP.
#   Space Complexity: O(1) combinatorics, O(n) 1D DP, or O(m * n) 2D DP table.

import math
import time
import unittest
from typing import List, Dict, Any, Tuple, Optional


# ─── 1. Validation & Core Solvers (LeetCode 62) ───────────────────────────────


def _validate_grid_dimensions(m: int, n: int) -> None:
    """Validates that grid dimensions m and n are positive integers."""
    if not isinstance(m, int) or isinstance(m, bool) or m <= 0:
        raise ValueError(f"m must be a positive integer, got {m}")
    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        raise ValueError(f"n must be a positive integer, got {n}")


def unique_paths_combinatorics(m: int, n: int) -> int:
    """
    Computes unique paths using exact binomial combination C(m + n - 2, min(m - 1, n - 1)).

    Time Complexity: O(min(m, n))
    Space Complexity: O(1)
    """
    _validate_grid_dimensions(m, n)
    k = min(m - 1, n - 1)
    total_steps = m + n - 2

    ans = 1
    for i in range(1, k + 1):
        ans = ans * (total_steps - i + 1) // i
    return ans


def unique_paths_dp_2d(m: int, n: int) -> int:
    """
    Computes unique paths using 2D dynamic programming grid.

    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    _validate_grid_dimensions(m, n)
    dp = [[1] * n for _ in range(m)]

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

    return dp[m - 1][n - 1]


def unique_paths_dp_1d(m: int, n: int) -> int:
    """
    Computes unique paths using space-optimized 1D rolling array.

    Time Complexity: O(m * n)
    Space Complexity: O(n)
    """
    _validate_grid_dimensions(m, n)
    # Ensure n <= m to minimize space
    if m < n:
        m, n = n, m

    row = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            row[j] += row[j - 1]

    return row[-1]


def unique_paths_with_metrics(m: int, n: int) -> Dict[str, Any]:
    """
    Calculates unique paths and captures geometric and algorithmic metrics.

    Returns:
        Dictionary containing paths count, total moves, down moves, right moves, and runtime.
    """
    start_time = time.perf_counter()
    _validate_grid_dimensions(m, n)

    paths = unique_paths_combinatorics(m, n)
    elapsed_us = (time.perf_counter() - start_time) * 1_000_000

    return {
        "m": m,
        "n": n,
        "unique_paths": paths,
        "total_moves": m + n - 2,
        "down_moves": m - 1,
        "right_moves": n - 1,
        "elapsed_us": round(elapsed_us, 3),
    }


class Solution:
    """LeetCode 62: Unique Paths."""

    def uniquePaths(self, m: int, n: int) -> int:
        return unique_paths_combinatorics(m, n)
