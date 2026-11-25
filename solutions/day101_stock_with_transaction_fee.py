# Day 101: Best Time to Buy and Sell Stock with Transaction Fee (LeetCode 714)
#
# Problem:
#   You are given an array prices where prices[i] is the price of a given stock
#   on the i-th day, and an integer fee representing a transaction fee.
#
#   Find the maximum profit you can achieve. You may complete as many transactions
#   as you like, but you need to pay the transaction fee for each transaction.
#   Note: You may not engage in multiple transactions simultaneously
#   (i.e., you must sell the stock before you buy again).
#
# Mathematical Insight:
#   Two-State Dynamic Programming (Finite State Machine):
#     - hold[i]: maximum profit on day i holding 1 share of stock.
#     - cash[i]: maximum profit on day i holding 0 shares of stock (in cash).
#   Transitions:
#     - hold[i] = max(hold[i - 1], cash[i - 1] - prices[i])
#     - cash[i] = max(cash[i - 1], hold[i - 1] + prices[i] - fee)
#   Base cases on day 0:
#     - hold = -prices[0]
#     - cash = 0
#   Time Complexity: O(n) single pass
#   Space Complexity: O(1) auxiliary space (using two scalar variables)

import time
import unittest
from typing import List, Dict, Any, Tuple, Optional


# ─── 1. Validation & Core State Machine DP Solver (LeetCode 714) ─────────────


def _validate_inputs(prices: List[int], fee: int) -> None:
    """Validates prices list and transaction fee."""
    if not isinstance(prices, list):
        raise TypeError(f"prices must be a list, got {type(prices).__name__}")
    if not prices:
        raise ValueError("prices list must not be empty")
    if not isinstance(fee, int) or isinstance(fee, bool):
        raise TypeError(f"fee must be an integer, got {type(fee).__name__}")
    if fee < 0:
        raise ValueError(f"fee must be non-negative, got {fee}")

    for idx, p in enumerate(prices):
        if not isinstance(p, int) or isinstance(p, bool):
            raise TypeError(f"prices[{idx}] must be an integer, got {type(p).__name__}")
        if p < 0:
            raise ValueError(f"prices[{idx}] cannot be negative, got {p}")


def max_profit_dp(prices: List[int], fee: int) -> int:
    """
    Computes maximum profit achievable with a per-transaction fee in O(n) time and O(1) space.

    Args:
        prices: Daily stock prices.
        fee: Transaction fee applied per complete sell.

    Returns:
        Maximum profit achieved.
    """
    _validate_inputs(prices, fee)

    # Initial states on day 0
    hold = -prices[0]
    cash = 0

    for p in prices[1:]:
        # Can either keep holding or buy today using previous cash balance
        new_hold = hold if hold > cash - p else cash - p
        # Can either keep cash or sell today's holding minus fee
        new_cash = cash if cash > hold + p - fee else hold + p - fee

        hold = new_hold
        cash = new_cash

    return cash


def max_profit_with_metrics(prices: List[int], fee: int) -> Dict[str, Any]:
    """
    Calculates max profit and captures daily state transitions and execution metrics.

    Returns:
        Dictionary with max_profit, num_days, fee, hold_history, and elapsed_us.
    """
    start_time = time.perf_counter()
    _validate_inputs(prices, fee)

    hold = -prices[0]
    cash = 0
    state_history: List[Tuple[int, int, int]] = [(prices[0], hold, cash)]

    for p in prices[1:]:
        new_hold = max(hold, cash - p)
        new_cash = max(cash, hold + p - fee)
        hold = new_hold
        cash = new_cash
        state_history.append((p, hold, cash))

    elapsed_us = (time.perf_counter() - start_time) * 1_000_000

    return {
        "max_profit": cash,
        "total_days": len(prices),
        "transaction_fee": fee,
        "final_hold_state": hold,
        "final_cash_state": cash,
        "elapsed_us": round(elapsed_us, 3),
    }


class Solution:
    """LeetCode 714: Best Time to Buy and Sell Stock with Transaction Fee."""

    def maxProfit(self, prices: List[int], fee: int) -> int:
        return max_profit_dp(prices, fee)



# ─── 2. Greedy Minimum-Tracking & Trade Ledger Reconstructor ─────────────────


def max_profit_greedy(prices: List[int], fee: int) -> int:
    """
    Greedy tracking of optimal buy price with transaction fee offset.

    When price drops below effective buy price, we reset buy = price.
    When price exceeds buy + fee, we realize partial/full profit and set
    buy = price - fee (enabling continuation of the position without double-charging fee).

    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    _validate_inputs(prices, fee)

    buy = prices[0]
    total_profit = 0

    for p in prices[1:]:
        if p < buy:
            buy = p
        elif p > buy + fee:
            total_profit += p - buy - fee
            buy = p - fee

    return total_profit


def reconstruct_trade_history(prices: List[int], fee: int) -> List[Dict[str, Any]]:
    """
    Reconstructs complete trade ledger with buy days, sell days, and net profits.

    Args:
        prices: Daily stock prices.
        fee: Transaction fee.

    Returns:
        List of transaction records.
    """
    _validate_inputs(prices, fee)
    trades: List[Dict[str, Any]] = []

    buy_day = 0
    buy_price = prices[0]
    in_position = False
    peak_day = 0
    peak_price = 0

    for day, p in enumerate(prices):
        if not in_position:
            if p < buy_price:
                buy_day = day
                buy_price = p
            elif p > buy_price + fee:
                in_position = True
                peak_day = day
                peak_price = p
        else:
            if p > peak_price:
                peak_day = day
                peak_price = p
            elif p < peak_price - fee:
                # Sell at peak
                net_profit = peak_price - buy_price - fee
                trades.append({
                    "buy_day": buy_day,
                    "buy_price": buy_price,
                    "sell_day": peak_day,
                    "sell_price": peak_price,
                    "fee": fee,
                    "gross_profit": peak_price - buy_price,
                    "net_profit": net_profit,
                })
                # Reset for next transaction
                buy_day = day
                buy_price = p
                in_position = False

    # Close any open profitable position at the end
    if in_position:
        net_profit = peak_price - buy_price - fee
        trades.append({
            "buy_day": buy_day,
            "buy_price": buy_price,
            "sell_day": peak_day,
            "sell_price": peak_price,
            "fee": fee,
            "gross_profit": peak_price - buy_price,
            "net_profit": net_profit,
        })

    return trades



# ─── 3. ASCII Trade Chart Visualizer & Benchmark Suite ───────────────────────


def visualize_stock_trades(prices: List[int], fee: int) -> str:
    """
    Renders an ASCII chart tracing daily stock prices, transitions, and trade points.

    Args:
        prices: Daily stock prices.
        fee: Transaction fee.

    Returns:
        Formatted ASCII multi-line visualization.
    """
    _validate_inputs(prices, fee)
    total_profit = max_profit_dp(prices, fee)
    trades = reconstruct_trade_history(prices, fee)

    lines: List[str] = []
    lines.append("=" * 76)
    lines.append(f"STOCK TRADING WITH TRANSACTION FEE VISUALIZER (Fee: ${fee})")
    lines.append(f"Prices: {prices} | Total Realized Net Profit: ${total_profit}")
    lines.append("=" * 76)

    # Map buy and sell days for tagging
    buy_days = {t["buy_day"]: t for t in trades}
    sell_days = {t["sell_day"]: t for t in trades}

    header = f"{'Day':<5} | {'Price':<8} | {'Signal / Action':<22} | {'Trade Details'}"
    lines.append(header)
    lines.append("-" * 76)

    for day, p in enumerate(prices):
        if day in buy_days:
            t = buy_days[day]
            action = "🟢 BUY STOCK"
            detail = f"Enter long @ ${p} (Target exit day {t['sell_day']})"
        elif day in sell_days:
            t = sell_days[day]
            action = "🔴 SELL STOCK"
            detail = f"Exit @ ${p} (Gross +${t['gross_profit']}, Net +${t['net_profit']})"
        else:
            action = "⚪ HOLD / PASS"
            detail = f"No trade action (Market @ ${p})"

        lines.append(f"Day {day:<2d} | ${p:<7d} | {action:<22} | {detail}")

    lines.append("-" * 76)
    lines.append(f"SUMMARY: {len(trades)} completed trade(s) yielding ${total_profit} net profit after fees.")
    lines.append("=" * 76)
    return "\n".join(lines)


def benchmark_stock_algorithms(
    sizes: Optional[List[int]] = None,
    iterations: int = 100,
) -> List[Dict[str, Any]]:
    """
    Benchmarks DP vs Greedy algorithms across various price series lengths.

    Args:
        sizes: Array lengths to benchmark.
        iterations: Number of test iterations per size.

    Returns:
        List of benchmark metric dictionaries.
    """
    import random

    if sizes is None:
        sizes = [1_000, 10_000, 50_000, 100_000]

    fee = 2
    results: List[Dict[str, Any]] = []

    for n in sizes:
        # Generate random walk price series
        prices = [100]
        for _ in range(n - 1):
            delta = random.randint(-5, 6)
            prices.append(max(1, prices[-1] + delta))

        # 1. DP State Machine
        t0 = time.perf_counter()
        for _ in range(iterations):
            max_profit_dp(prices, fee)
        dp_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 2. Greedy Minimum Tracking
        t0 = time.perf_counter()
        for _ in range(iterations):
            max_profit_greedy(prices, fee)
        greedy_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        results.append({
            "num_days": n,
            "max_profit": max_profit_dp(prices, fee),
            "dp_us": round(dp_us, 2),
            "greedy_us": round(greedy_us, 2),
            "days_per_ms": round(n / max(dp_us / 1000, 1e-6)),
        })

    return results


def format_benchmark_table(results: List[Dict[str, Any]]) -> str:
    """Formats benchmark results into an ASCII table."""
    lines: List[str] = []
    lines.append("+" + "-" * 14 + "+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 16 + "+")
    lines.append(f"| {'Days (n)':^12} | {'Max Profit ($)':^14} | {'DP (µs)':^14} | {'Greedy (µs)':^14} | {'Days / ms':^14} |")
    lines.append("+" + "-" * 14 + "+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 16 + "+")

    for r in results:
        lines.append(
            f"| {r['num_days']:>12,d} | {r['max_profit']:>14,d} | "
            f"{r['dp_us']:>14.2f} | {r['greedy_us']:>14.2f} | {r['days_per_ms']:>14,d} |"
        )
    lines.append("+" + "-" * 14 + "+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 16 + "+")
    return "\n".join(lines)



# ─── 4. Unit Test Suite (Embedded) ───────────────────────────────────────────


class TestStockWithFee(unittest.TestCase):
    """Comprehensive test suite for stock trading with fee solvers."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.maxProfit([1, 3, 2, 8, 4, 9], 2), 8)
        self.assertEqual(sol.maxProfit([1, 3, 7, 5, 10, 3], 3), 6)

    def test_dp_and_greedy_equivalence(self):
        test_cases = [
            ([1, 3, 2, 8, 4, 9], 2),
            ([1, 3, 7, 5, 10, 3], 3),
            ([1, 4, 6, 2, 8, 3, 10, 14], 2),
            ([10, 20, 30, 40], 5),
            ([50, 40, 30, 20, 10], 2),
            ([5, 5, 5, 5], 1),
            ([1, 2], 0),
            ([1, 2], 5),
        ]
        for prices, fee in test_cases:
            dp_res = max_profit_dp(prices, fee)
            greedy_res = max_profit_greedy(prices, fee)
            self.assertEqual(dp_res, greedy_res, f"Mismatch on prices={prices}, fee={fee}")

    def test_zero_profit_scenarios(self):
        # Strictly decreasing
        self.assertEqual(max_profit_dp([10, 8, 6, 4, 2], 1), 0)
        # All equal
        self.assertEqual(max_profit_dp([7, 7, 7, 7], 1), 0)
        # Fee too high
        self.assertEqual(max_profit_dp([1, 5, 2, 6], 10), 0)

    def test_single_day(self):
        self.assertEqual(max_profit_dp([100], 2), 0)
        self.assertEqual(max_profit_greedy([100], 2), 0)

    def test_zero_fee(self):
        # Best Time to Buy and Sell Stock II equivalent
        self.assertEqual(max_profit_dp([1, 2, 3, 4, 5], 0), 4)
        self.assertEqual(max_profit_dp([7, 1, 5, 3, 6, 4], 0), 7)

    def test_trade_ledger_reconstruction(self):
        prices = [1, 3, 2, 8, 4, 9]
        fee = 2
        trades = reconstruct_trade_history(prices, fee)
        self.assertEqual(len(trades), 2)
        total_trade_profit = sum(t["net_profit"] for t in trades)
        self.assertEqual(total_trade_profit, max_profit_dp(prices, fee))

    def test_metrics_collection(self):
        metrics = max_profit_with_metrics([1, 3, 2, 8, 4, 9], 2)
        self.assertEqual(metrics["max_profit"], 8)
        self.assertEqual(metrics["total_days"], 6)
        self.assertEqual(metrics["transaction_fee"], 2)
        self.assertIn("elapsed_us", metrics)

    def test_validation_errors(self):
        with self.assertRaises(ValueError):
            max_profit_dp([], 2)
        with self.assertRaises(ValueError):
            max_profit_dp([1, 2], -1)
        with self.assertRaises(TypeError):
            max_profit_dp("invalid", 2)  # type: ignore
        with self.assertRaises(TypeError):
            max_profit_dp([1, 2], "2")  # type: ignore
        with self.assertRaises(ValueError):
            max_profit_dp([1, -5, 3], 2)

    def test_visualizer_and_benchmark(self):
        chart = visualize_stock_trades([1, 3, 2, 8, 4, 9], 2)
        self.assertIn("STOCK TRADING WITH TRANSACTION FEE", chart)
        self.assertIn("🟢 BUY STOCK", chart)
        self.assertIn("🔴 SELL STOCK", chart)

        bench = benchmark_stock_algorithms([50], iterations=5)
        table = format_benchmark_table(bench)
        self.assertIn("Days (n)", table)



# ─── 5. Demonstration CLI Runner ──────────────────────────────────────────────


def main() -> None:
    """Demonstration CLI entrypoint for Day 101."""
    prices = [1, 3, 2, 8, 4, 9]
    fee = 2

    print("\n" + "=" * 76)
    print("DAY 101: STOCK TRADING WITH TRANSACTION FEE (LEETCODE 714)")
    print("=" * 76)

    print("\n[1] Trade Decision Chart:")
    print(visualize_stock_trades(prices, fee))

    print("\n[2] Detailed Trade Ledger Reconstructed:")
    trades = reconstruct_trade_history(prices, fee)
    for i, t in enumerate(trades, 1):
        print(f"    Trade #{i}: Buy Day {t['buy_day']} (${t['buy_price']}) -> "
              f"Sell Day {t['sell_day']} (${t['sell_price']}) | Fee ${t['fee']} -> "
              f"Net Profit: ${t['net_profit']}")

    print("\n[3] Execution Performance Benchmark:")
    bench_results = benchmark_stock_algorithms([1_000, 10_000, 50_000, 100_000], iterations=50)
    print(format_benchmark_table(bench_results))
    print("\nDone.")


if __name__ == "__main__":
    main()
