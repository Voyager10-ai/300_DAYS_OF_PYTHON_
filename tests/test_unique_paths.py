import unittest
import sys
import os

# Add root project directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from solutions.day100_unique_paths import (
    Solution,
    Solution63,
    unique_paths_combinatorics,
    unique_paths_dp_1d,
    unique_paths_dp_2d,
    unique_paths_with_obstacles,
    unique_paths_with_metrics,
)


class TestDay100UniquePaths(unittest.TestCase):
    """Unit tests for Day 100: Unique Paths."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.uniquePaths(3, 7), 28)
        self.assertEqual(sol.uniquePaths(3, 2), 3)

    def test_dp_combinatorics_equality(self):
        self.assertEqual(unique_paths_combinatorics(7, 3), unique_paths_dp_1d(7, 3))
        self.assertEqual(unique_paths_dp_1d(7, 3), unique_paths_dp_2d(7, 3))

    def test_base_cases(self):
        self.assertEqual(unique_paths_combinatorics(1, 1), 1)

    def test_obstacles(self):
        sol63 = Solution63()
        self.assertEqual(sol63.uniquePathsWithObstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]), 2)
        self.assertEqual(sol63.uniquePathsWithObstacles([[0, 1], [0, 0]]), 1)

    def test_metrics(self):
        res = unique_paths_with_metrics(3, 7)
        self.assertEqual(res["unique_paths"], 28)
        self.assertEqual(res["total_moves"], 8)


if __name__ == "__main__":
    unittest.main()
