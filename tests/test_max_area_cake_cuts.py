import unittest
import sys
import os

# Add root project directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from solutions.day098_max_area_cake_cuts import (
    Solution,
    max_area_cake_cuts,
    max_area_cake_with_metrics,
    get_all_cake_piece_dimensions,
    get_k_largest_pieces,
)


class TestDay098MaxAreaCakeCuts(unittest.TestCase):
    """Unit tests for Day 98: Maximum Area of a Piece of Cake After Cuts."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.maxArea(5, 4, [1, 2, 4], [1, 3]), 4)
        self.assertEqual(sol.maxArea(5, 4, [3, 1], [1]), 6)
        self.assertEqual(sol.maxArea(5, 4, [3], [3]), 9)

    def test_no_cuts_boundary(self):
        self.assertEqual(max_area_cake_cuts(10, 10, [], []), 100)

    def test_large_cake_modulo(self):
        h, w = 1_000_000_000, 1_000_000_000
        expected = (h * w) % 1_000_000_007
        self.assertEqual(max_area_cake_cuts(h, w, [], []), expected)

    def test_k_largest(self):
        top = get_k_largest_pieces(5, 4, [1, 2, 4], [1, 3], 1)
        self.assertEqual(top, [(2, 2, 4)])

    def test_metrics(self):
        res = max_area_cake_with_metrics(5, 4, [1, 2, 4], [1, 3])
        self.assertEqual(res["max_area"], 4)
        self.assertEqual(res["total_pieces"], 12)


if __name__ == "__main__":
    unittest.main()
