import unittest
import sys
import os

# Add root project directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from solutions.day101_stock_with_transaction_fee import (
    Solution,
    max_profit_dp,
    max_profit_greedy,
    max_profit_with_metrics,
    reconstruct_trade_history,
)


class TestDay101StockWithFee(unittest.TestCase):
    """Unit tests for Day 101: Stock Trading with Transaction Fee."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.maxProfit([1, 3, 2, 8, 4, 9], 2), 8)
        self.assertEqual(sol.maxProfit([1, 3, 7, 5, 10, 3], 3), 6)

    def test_dp_greedy_match(self):
        self.assertEqual(max_profit_dp([1, 3, 2, 8, 4, 9], 2), max_profit_greedy([1, 3, 2, 8, 4, 9], 2))

    def test_decreasing_zero(self):
        self.assertEqual(max_profit_dp([9, 7, 5, 3], 2), 0)

    def test_reconstruction_ledger(self):
        trades = reconstruct_trade_history([1, 3, 2, 8, 4, 9], 2)
        self.assertEqual(sum(t["net_profit"] for t in trades), 8)

    def test_metrics(self):
        m = max_profit_with_metrics([1, 3, 2, 8, 4, 9], 2)
        self.assertEqual(m["max_profit"], 8)
        self.assertEqual(m["total_days"], 6)


if __name__ == "__main__":
    unittest.main()
