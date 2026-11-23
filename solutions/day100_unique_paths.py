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



# ─── 3. ASCII Grid Visualizer & Multi-Algorithm Benchmark Suite ──────────────


def visualize_unique_paths_grid(m: int, n: int) -> str:
    """
    Renders an ASCII grid showing DP path counts for every cell.

    Args:
        m: Row count.
        n: Column count.

    Returns:
        Formatted multi-line ASCII diagram.
    """
    _validate_grid_dimensions(m, n)

    # Compute DP table for visualization
    dp = [[1] * n for _ in range(m)]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

    col_width = max(8, len(str(dp[m - 1][n - 1])) + 2)
    border = "+" + ("-" * col_width + "+") * n

    lines: List[str] = []
    lines.append("=" * ((col_width + 1) * n + 1))
    lines.append(f"UNIQUE PATHS DP GRID ({m} x {n}) — TOTAL PATHS: {dp[m - 1][n - 1]:,d}")
    lines.append("=" * ((col_width + 1) * n + 1))

    for i in range(m):
        lines.append(border)
        cell_contents = []
        for j in range(n):
            val = dp[i][j]
            if i == 0 and j == 0:
                tag = f"S:{val}"
            elif i == m - 1 and j == n - 1:
                tag = f"★:{val}"
            else:
                tag = f"{val:,d}"
            cell_contents.append(f"{tag:^{col_width}}")
        lines.append("|" + "|".join(cell_contents) + f"| Row {i}")

    lines.append(border)
    lines.append("Legend: S = Start (0,0), ★ = Target (m-1, n-1)")
    lines.append("=" * ((col_width + 1) * n + 1))
    return "\n".join(lines)


def benchmark_unique_paths_algorithms(
    dimensions: Optional[List[Tuple[int, int]]] = None,
    iterations: int = 500,
) -> List[Dict[str, Any]]:
    """
    Benchmarks Combinatorics vs 1D DP vs 2D DP algorithms.

    Args:
        dimensions: List of (m, n) grid dimensions to benchmark.
        iterations: Number of executions per test.

    Returns:
        List of benchmark metric dictionaries.
    """
    if dimensions is None:
        dimensions = [(5, 5), (10, 10), (20, 20), (50, 50)]

    results: List[Dict[str, Any]] = []

    for m, n in dimensions:
        # 1. Combinatorics
        t0 = time.perf_counter()
        for _ in range(iterations):
            unique_paths_combinatorics(m, n)
        comb_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 2. 1D DP
        t0 = time.perf_counter()
        for _ in range(iterations):
            unique_paths_dp_1d(m, n)
        dp1_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 3. 2D DP
        t0 = time.perf_counter()
        for _ in range(iterations):
            unique_paths_dp_2d(m, n)
        dp2_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        results.append({
            "dimension": f"{m}x{n}",
            "paths": unique_paths_combinatorics(m, n),
            "comb_us": round(comb_us, 3),
            "dp1_us": round(dp1_us, 3),
            "dp2_us": round(dp2_us, 3),
            "speedup_comb_vs_2d": round(dp2_us / max(comb_us, 1e-6), 1),
        })

    return results


def format_benchmark_table(results: List[Dict[str, Any]]) -> str:
    """Formats benchmark results into an ASCII table."""
    lines: List[str] = []
    lines.append("+" + "-" * 12 + "+" + "-" * 18 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 12 + "+")
    lines.append(f"| {'Grid (mxn)':^10} | {'Total Paths':^16} | {'Combinatorics':^13} | {'1D DP (µs)':^13} | {'2D DP (µs)':^13} | {'Speedup':^10} |")
    lines.append("+" + "-" * 12 + "+" + "-" * 18 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 12 + "+")

    for r in results:
        paths_str = f"{r['paths']:,d}" if r['paths'] < 10**14 else f"{r['paths']:.2e}"
        lines.append(
            f"| {r['dimension']:^10} | {paths_str:>16} | "
            f"{r['comb_us']:>13.3f} | {r['dp1_us']:>13.3f} | {r['dp2_us']:>13.3f} | {r['speedup_comb_vs_2d']:>9.1f}x |"
        )
    lines.append("+" + "-" * 12 + "+" + "-" * 18 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 15 + "+" + "-" * 12 + "+")
    return "\n".join(lines)



# ─── 4. Unit Test Suite (Embedded) ───────────────────────────────────────────


class TestUniquePaths(unittest.TestCase):
    """Comprehensive test suite for Unique Paths and Unique Paths II."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.uniquePaths(3, 7), 28)
        self.assertEqual(sol.uniquePaths(3, 2), 3)
        self.assertEqual(sol.uniquePaths(3, 3), 6)

    def test_single_row_or_col_and_1x1(self):
        self.assertEqual(unique_paths_combinatorics(1, 1), 1)
        self.assertEqual(unique_paths_dp_1d(1, 1), 1)
        self.assertEqual(unique_paths_dp_2d(1, 1), 1)

        self.assertEqual(unique_paths_combinatorics(1, 10), 1)
        self.assertEqual(unique_paths_combinatorics(10, 1), 1)

    def test_algorithms_consistency(self):
        for m in range(1, 10):
            for n in range(1, 10):
                c = unique_paths_combinatorics(m, n)
                d1 = unique_paths_dp_1d(m, n)
                d2 = unique_paths_dp_2d(m, n)
                self.assertEqual(c, d1, f"Mismatch at m={m}, n={n}")
                self.assertEqual(c, d2, f"Mismatch at m={m}, n={n}")

    def test_unique_paths_with_obstacles(self):
        sol63 = Solution63()
        self.assertEqual(sol63.uniquePathsWithObstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]), 2)
        self.assertEqual(sol63.uniquePathsWithObstacles([[0, 1], [0, 0]]), 1)
        # Blocked start or target
        self.assertEqual(unique_paths_with_obstacles([[1, 0], [0, 0]]), 0)
        self.assertEqual(unique_paths_with_obstacles([[0, 0], [0, 1]]), 0)
        # Complete wall
        self.assertEqual(unique_paths_with_obstacles([[0, 0], [1, 1], [0, 0]]), 0)

    def test_sample_paths_generator(self):
        paths = generate_sample_paths(2, 2, limit=5)
        self.assertEqual(len(paths), 2)
        self.assertIn("Right -> Down", paths)
        self.assertIn("Down -> Right", paths)

        p1 = generate_sample_paths(1, 1)
        self.assertEqual(p1, ["Start/End At Same Cell"])

    def test_metrics_collection(self):
        res = unique_paths_with_metrics(3, 7)
        self.assertEqual(res["unique_paths"], 28)
        self.assertEqual(res["total_moves"], 8)
        self.assertEqual(res["down_moves"], 2)
        self.assertEqual(res["right_moves"], 6)
        self.assertIn("elapsed_us", res)

    def test_validation_errors(self):
        with self.assertRaises(ValueError):
            unique_paths_combinatorics(0, 5)
        with self.assertRaises(ValueError):
            unique_paths_combinatorics(5, -1)
        with self.assertRaises(ValueError):
            unique_paths_combinatorics("3", 5)  # type: ignore
        with self.assertRaises(TypeError):
            unique_paths_with_obstacles("not a list")  # type: ignore
        with self.assertRaises(ValueError):
            unique_paths_with_obstacles([[0, 0], [0]])

    def test_visualizer_and_benchmark(self):
        grid_vis = visualize_unique_paths_grid(3, 4)
        self.assertIn("UNIQUE PATHS DP GRID", grid_vis)
        self.assertIn("★:10", grid_vis)

        bench = benchmark_unique_paths_algorithms([(3, 3)], iterations=5)
        tbl = format_benchmark_table(bench)
        self.assertIn("Combinatorics", tbl)



# ─── 5. Demonstration CLI Runner ──────────────────────────────────────────────


def main() -> None:
    """Demonstration CLI entrypoint for Day 100."""
    m, n = 3, 7

    print("\n" + "=" * 76)
    print("DAY 100: UNIQUE PATHS (LEETCODE 62 & 63)")
    print("=" * 76)

    print(f"\n[1] DP Grid Visualization ({m} x {n}):")
    print(visualize_unique_paths_grid(m, n))

    print("\n[2] Sample Generated Trajectories:")
    for path in generate_sample_paths(3, 3, limit=4):
        print(f"    Path: {path}")

    print("\n[3] LeetCode 63 Obstacle Grid Example:")
    obs_grid = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
    print(f"    Grid: {obs_grid} -> Unique paths avoiding obstacles: {unique_paths_with_obstacles(obs_grid)}")

    print("\n[4] Execution Performance Benchmark:")
    bench_results = benchmark_unique_paths_algorithms([(5, 5), (10, 10), (20, 20), (50, 50)], iterations=100)
    print(format_benchmark_table(bench_results))
    print("\nDone.")


if __name__ == "__main__":
    main()
