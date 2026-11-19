import unittest
import sys
import os

# Add root project directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from solutions.day097_search_in_rotated_sorted_array import (
    Solution,
    Solution81,
    search_rotated_sorted_one_pass,
    search_rotated_two_pass,
    find_rotation_pivot,
    search_rotated_with_duplicates,
    search_rotated_with_metrics,
)


class TestDay097SearchInRotatedSortedArray(unittest.TestCase):
    """Unit tests for Day 97: Search in Rotated Sorted Array."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.search([4, 5, 6, 7, 0, 1, 2], 0), 4)
        self.assertEqual(sol.search([4, 5, 6, 7, 0, 1, 2], 3), -1)
        self.assertEqual(sol.search([1], 0), -1)
        self.assertEqual(sol.search([1], 1), 0)

    def test_exhaustive_rotations(self):
        arr = [10, 20, 30, 40, 50, 60]
        for r in range(len(arr)):
            rot = arr[r:] + arr[:r]
            for val in arr:
                expected = rot.index(val)
                self.assertEqual(search_rotated_sorted_one_pass(rot, val), expected)
                self.assertEqual(search_rotated_two_pass(rot, val), expected)
            self.assertEqual(search_rotated_sorted_one_pass(rot, 99), -1)

    def test_pivot_finding(self):
        self.assertEqual(find_rotation_pivot([4, 5, 6, 7, 0, 1, 2]), 4)
        self.assertEqual(find_rotation_pivot([1, 2, 3, 4, 5]), 0)
        self.assertEqual(find_rotation_pivot([2, 1]), 1)
        self.assertEqual(find_rotation_pivot([1, 2]), 0)

    def test_leetcode_81_duplicates(self):
        sol81 = Solution81()
        self.assertTrue(sol81.search([2, 5, 6, 0, 0, 1, 2], 0))
        self.assertFalse(sol81.search([2, 5, 6, 0, 0, 1, 2], 3))
        self.assertTrue(search_rotated_with_duplicates([1, 0, 1, 1, 1], 0))
        self.assertTrue(search_rotated_with_duplicates([1, 1, 1, 0, 1], 0))
        self.assertFalse(search_rotated_with_duplicates([1, 1, 1, 1, 1], 0))

    def test_metrics(self):
        m = search_rotated_with_metrics([4, 5, 6, 7, 0, 1, 2], 0)
        self.assertEqual(m["index"], 4)
        self.assertTrue(m["found"])


if __name__ == "__main__":
    unittest.main()
