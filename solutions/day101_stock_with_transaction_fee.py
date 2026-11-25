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
