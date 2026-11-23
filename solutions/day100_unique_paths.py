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



# ─── 2. Unique Paths with Obstacles (LeetCode 63) & Path Generator ───────────


def unique_paths_with_obstacles(obstacle_grid: List[List[int]]) -> int:
    """
    Computes unique paths in a grid with obstacles (1 = obstacle, 0 = space).

    LeetCode 63: Unique Paths II.

    Args:
        obstacle_grid: 2D matrix where 1 represents obstacle, 0 represents empty space.

    Returns:
        Number of unique paths from top-left to bottom-right avoiding obstacles.
    """
    if not isinstance(obstacle_grid, list) or not obstacle_grid or not isinstance(obstacle_grid[0], list):
        raise TypeError("obstacle_grid must be a non-empty 2D list")

    m = len(obstacle_grid)
    n = len(obstacle_grid[0])

    for row in obstacle_grid:
        if not isinstance(row, list) or len(row) != n:
            raise ValueError("All rows in obstacle_grid must have identical length")
        for val in row:
            if not isinstance(val, int) or isinstance(val, bool) or val not in (0, 1):
                raise TypeError("Grid values must be integers 0 or 1")

    # If start or destination is blocked, no path exists
    if obstacle_grid[0][0] == 1 or obstacle_grid[m - 1][n - 1] == 1:
        return 0

    dp = [0] * n
    dp[0] = 1

    for i in range(m):
        for j in range(n):
            if obstacle_grid[i][j] == 1:
                dp[j] = 0
            elif j > 0:
                dp[j] += dp[j - 1]

    return dp[-1]


class Solution63:
    """LeetCode 63: Unique Paths II."""

    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        return unique_paths_with_obstacles(obstacleGrid)


def generate_sample_paths(m: int, n: int, limit: int = 5) -> List[str]:
    """
    Generates up to `limit` sample path directions from (0,0) to (m-1, n-1).

    Args:
        m: Row count.
        n: Column count.
        limit: Maximum number of sample path representations to return.

    Returns:
        List of path strings formatted as e.g. "R -> R -> D -> D".
    """
    _validate_grid_dimensions(m, n)
    paths: List[str] = []

    def backtrack(r: int, c: int, current_path: List[str]) -> None:
        if len(paths) >= limit:
            return
        if r == m - 1 and c == n - 1:
            paths.append(" -> ".join(current_path) if current_path else "Start/End At Same Cell")
            return

        # Move Right
        if c + 1 < n:
            current_path.append("Right")
            backtrack(r, c + 1, current_path)
            current_path.pop()

        # Move Down
        if r + 1 < m:
            current_path.append("Down")
            backtrack(r + 1, c, current_path)
            current_path.pop()

    backtrack(0, 0, [])
    return paths
