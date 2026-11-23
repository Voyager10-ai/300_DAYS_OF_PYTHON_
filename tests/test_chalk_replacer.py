import unittest
import sys
import os

# Add root project directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from solutions.day099_chalk_replacer import (
    Solution,
    chalk_replacer_linear,
    chalk_replacer_binary_search,
    chalk_replacer_with_metrics,
    simulate_chalk_rounds,
)


class TestDay099ChalkReplacer(unittest.TestCase):
    """Unit tests for Day 99: Find the Student that Will Replace the Chalk."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.chalkReplacer([5, 1, 5], 22), 0)
        self.assertEqual(sol.chalkReplacer([3, 4, 1, 2], 25), 1)

    def test_linear_and_bs_consistency(self):
        self.assertEqual(chalk_replacer_linear([1, 2, 3], 10), chalk_replacer_binary_search([1, 2, 3], 10))
        self.assertEqual(chalk_replacer_linear([5, 1, 5], 22), chalk_replacer_binary_search([5, 1, 5], 22))

    def test_single_student(self):
        self.assertEqual(chalk_replacer_linear([7], 100), 0)

    def test_simulation(self):
        steps = simulate_chalk_rounds([3, 4, 1, 2], 25)
        self.assertEqual(steps[-1]["status"], "REPLACE_CHALK")
        self.assertEqual(steps[-1]["student"], 1)

    def test_metrics(self):
        res = chalk_replacer_with_metrics([3, 4, 1, 2], 25)
        self.assertEqual(res["replacer_student_index"], 1)
        self.assertEqual(res["full_rounds_completed"], 2)


if __name__ == "__main__":
    unittest.main()
