import unittest
import sys
import os

# Add root project directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from solutions.day105_subarray_sum_equals_k import (
    Solution,
    subarray_sum_equals_k,
    subarray_sum_brute_force,
    find_all_subarrays_with_sum_k,
    longest_subarray_with_sum_k,
    subarray_sum_with_metrics,
)


class TestDay105SubarraySumEqualsK(unittest.TestCase):
    """Unit tests for Day 105: Subarray Sum Equals K."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.subarraySum([1, 1, 1], 2), 2)
        self.assertEqual(sol.subarraySum([1, 2, 3], 3), 2)

    def test_negatives_and_zeros(self):
        self.assertEqual(subarray_sum_equals_k([0, 0, 0], 0), 6)
        self.assertEqual(subarray_sum_equals_k([1, -1, 0], 0), 3)
        self.assertEqual(
            subarray_sum_equals_k([3, 4, 7, 2, -3, 1, 4, 2], 7),
            subarray_sum_brute_force([3, 4, 7, 2, -3, 1, 4, 2], 7),
        )

    def test_extractor_and_longest(self):
        subs = find_all_subarrays_with_sum_k([1, 2, 3], 3)
        self.assertEqual(len(subs), 2)
        self.assertEqual(longest_subarray_with_sum_k([1, -1, 5, -2, 3], 3), 4)

    def test_metrics(self):
        m = subarray_sum_with_metrics([1, 2, 3], 3)
        self.assertEqual(m["count"], 2)
        self.assertEqual(m["array_size"], 3)


if __name__ == "__main__":
    unittest.main()
