import unittest
import sys
import os

# Add root project directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from solutions.day104_intersection_of_two_arrays_ii import (
    Solution,
    intersect_hash_map,
    intersect_two_pointers,
    intersect_binary_search,
    simulate_external_stream_intersection,
    intersect_with_metrics,
)


class TestDay104IntersectionOfTwoArraysII(unittest.TestCase):
    """Unit tests for Day 104: Intersection of Two Arrays II."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sorted(sol.intersect([1, 2, 2, 1], [2, 2])), [2, 2])
        self.assertEqual(sorted(sol.intersect([4, 9, 5], [9, 4, 9, 8, 4])), [4, 9])

    def test_algorithms_match(self):
        a = [1, 2, 2, 3, 4]
        b = [2, 2, 4, 5]
        h = sorted(intersect_hash_map(a, b))
        tp = sorted(intersect_two_pointers(a, b))
        bs = sorted(intersect_binary_search(a, b))
        self.assertEqual(h, [2, 2, 4])
        self.assertEqual(h, tp)
        self.assertEqual(h, bs)

    def test_disjoint_and_empty(self):
        self.assertEqual(intersect_hash_map([1, 2], [3, 4]), [])
        self.assertEqual(intersect_hash_map([], [1, 2]), [])

    def test_stream_chunks(self):
        nums1 = [1, 2, 2, 3]
        chunks = [[5, 2], [2, 1, 9]]
        res = simulate_external_stream_intersection(nums1, chunks)
        self.assertEqual(sorted(res), [1, 2, 2])

    def test_metrics(self):
        m = intersect_with_metrics([1, 2, 2], [2, 2, 3])
        self.assertEqual(m["intersection_size"], 2)
        self.assertEqual(m["common_unique_elements"], 1)


if __name__ == "__main__":
    unittest.main()
