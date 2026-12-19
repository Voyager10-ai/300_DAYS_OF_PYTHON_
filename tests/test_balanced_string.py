import unittest
import sys
import os
from collections import Counter

# Add root project directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from solutions.day106_balanced_string import (
    Solution,
    balanced_string_min_length,
    balanced_string_brute_force,
    find_optimal_replacement_window,
    construct_balanced_string,
    balanced_string_with_metrics,
)


class TestDay106BalancedString(unittest.TestCase):
    """Unit tests for Day 106: Replace the Substring for Balanced String."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.balancedString("QWER"), 0)
        self.assertEqual(sol.balancedString("QQWE"), 1)
        self.assertEqual(sol.balancedString("QQQW"), 2)
        self.assertEqual(sol.balancedString("QQQQ"), 3)

    def test_matches_brute_force(self):
        for s in ("WQWRQQQW", "WWEQERQWQWWRWWERQWEQ", "QQWE"):
            self.assertEqual(
                balanced_string_min_length(s),
                balanced_string_brute_force(s),
            )

    def test_construct_valid(self):
        out = construct_balanced_string("QQQQ")
        counts = Counter(out)
        for ch in "QWER":
            self.assertEqual(counts[ch], 1)

    def test_window_and_metrics(self):
        self.assertIsNone(find_optimal_replacement_window("QWER"))
        m = balanced_string_with_metrics("QQQW")
        self.assertEqual(m["min_replace_length"], 2)


if __name__ == "__main__":
    unittest.main()
