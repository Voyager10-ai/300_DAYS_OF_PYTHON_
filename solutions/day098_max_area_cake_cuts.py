# Day 98: Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts (LeetCode 1465)
#
# Problem:
#   You are given a rectangular cake of size h x w and two arrays of integers
#   horizontalCuts and verticalCuts where:
#     - horizontalCuts[i] is the distance from the top of the cake to the i-th horizontal cut
#     - verticalCuts[j] is the distance from the left of the cake to the j-th vertical cut
#
#   Return the maximum area of a piece of cake after you make all the cuts at the
#   given coordinates. Since the answer can be large, return it modulo 10^9 + 7.
#
# Mathematical Insight:
#   Horizontal cuts partition height h into consecutive intervals:
#     [0, h_1, h_2, ..., h_k, h]  -> max vertical interval = max(h_{i+1} - h_i)
#   Vertical cuts partition width w into consecutive intervals:
#     [0, v_1, v_2, ..., v_m, w]  -> max horizontal interval = max(v_{j+1} - v_j)
#   Because cuts are orthogonal and span the entire cake, the maximum piece area is:
#     max_area = (max_h_gap * max_w_gap) % (10^9 + 7)
#   Time Complexity: O(H log H + W log W) due to sorting cuts.
#   Space Complexity: O(1) auxiliary (or O(H + W) for sorted arrays).

import time
import unittest
from typing import List, Dict, Any, Tuple, Optional


MOD_DEFAULT = 1_000_000_007


# ─── 1. Validation & Core Maximum Area Calculation (LeetCode 1465) ───────────


def _validate_inputs(h: int, w: int, horizontalCuts: List[int], verticalCuts: List[int]) -> None:
    """Validates cake dimensions and cut coordinates."""
    if not isinstance(h, int) or isinstance(h, bool) or h < 2:
        raise ValueError(f"Cake height h must be an integer >= 2, got {h}")
    if not isinstance(w, int) or isinstance(w, bool) or w < 2:
        raise ValueError(f"Cake width w must be an integer >= 2, got {w}")

    if not isinstance(horizontalCuts, list):
        raise TypeError(f"horizontalCuts must be a list, got {type(horizontalCuts).__name__}")
    if not isinstance(verticalCuts, list):
        raise TypeError(f"verticalCuts must be a list, got {type(verticalCuts).__name__}")

    for idx, c in enumerate(horizontalCuts):
        if not isinstance(c, int) or isinstance(c, bool):
            raise TypeError(f"horizontalCuts[{idx}] must be an integer, got {type(c).__name__}")
        if not (0 <= c <= h):
            raise ValueError(f"horizontalCuts[{idx}] = {c} out of cake height bounds [0, {h}]")

    for idx, c in enumerate(verticalCuts):
        if not isinstance(c, int) or isinstance(c, bool):
            raise TypeError(f"verticalCuts[{idx}] must be an integer, got {type(c).__name__}")
        if not (0 <= c <= w):
            raise ValueError(f"verticalCuts[{idx}] = {c} out of cake width bounds [0, {w}]")


def max_area_cake_cuts(
    h: int,
    w: int,
    horizontalCuts: List[int],
    verticalCuts: List[int],
    mod: int = MOD_DEFAULT,
) -> int:
    """
    Computes maximum area of a piece of cake after horizontal and vertical cuts.

    Args:
        h: Cake height.
        w: Cake width.
        horizontalCuts: List of horizontal cut positions.
        verticalCuts: List of vertical cut positions.
        mod: Modulo factor (default 10^9 + 7).

    Returns:
        Maximum piece area modulo mod.
    """
    _validate_inputs(h, w, horizontalCuts, verticalCuts)

    # Sort cuts and include boundaries
    h_cuts = sorted(set(horizontalCuts))
    v_cuts = sorted(set(verticalCuts))

    # Find maximum gap between consecutive horizontal cuts (including edges 0 and h)
    max_h = h_cuts[0] if h_cuts else h
    for i in range(1, len(h_cuts)):
        gap = h_cuts[i] - h_cuts[i - 1]
        if gap > max_h:
            max_h = gap
    if h_cuts:
        edge_gap = h - h_cuts[-1]
        if edge_gap > max_h:
            max_h = edge_gap

    # Find maximum gap between consecutive vertical cuts (including edges 0 and w)
    max_w = v_cuts[0] if v_cuts else w
    for i in range(1, len(v_cuts)):
        gap = v_cuts[i] - v_cuts[i - 1]
        if gap > max_w:
            max_w = gap
    if v_cuts:
        edge_gap = w - v_cuts[-1]
        if edge_gap > max_w:
            max_w = edge_gap

    return (max_h * max_w) % mod


def max_area_cake_with_metrics(
    h: int,
    w: int,
    horizontalCuts: List[int],
    verticalCuts: List[int],
    mod: int = MOD_DEFAULT,
) -> Dict[str, Any]:
    """
    Computes maximum area along with detailed geometric and execution metrics.

    Returns:
        Dictionary containing max_area, max_h_gap, max_w_gap, total_pieces, and elapsed_us.
    """
    start_time = time.perf_counter()
    _validate_inputs(h, w, horizontalCuts, verticalCuts)

    h_cuts = sorted(set(horizontalCuts))
    v_cuts = sorted(set(verticalCuts))

    # Calculate intervals
    h_intervals = []
    prev_h = 0
    for cut in h_cuts:
        if cut > prev_h:
            h_intervals.append(cut - prev_h)
            prev_h = cut
    if h > prev_h:
        h_intervals.append(h - prev_h)

    v_intervals = []
    prev_v = 0
    for cut in v_cuts:
        if cut > prev_v:
            v_intervals.append(cut - prev_v)
            prev_v = cut
    if w > prev_v:
        v_intervals.append(w - prev_v)

    max_h_gap = max(h_intervals) if h_intervals else h
    max_w_gap = max(v_intervals) if v_intervals else w
    raw_max_area = max_h_gap * max_w_gap
    max_area_mod = raw_max_area % mod
    total_pieces = len(h_intervals) * len(v_intervals)

    elapsed_us = (time.perf_counter() - start_time) * 1_000_000

    return {
        "max_area": max_area_mod,
        "raw_max_area": raw_max_area,
        "max_h_gap": max_h_gap,
        "max_w_gap": max_w_gap,
        "total_pieces": total_pieces,
        "num_horizontal_intervals": len(h_intervals),
        "num_vertical_intervals": len(v_intervals),
        "elapsed_us": round(elapsed_us, 3),
    }


class Solution:
    """LeetCode 1465: Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts."""

    def maxArea(self, h: int, w: int, horizontalCuts: List[int], verticalCuts: List[int]) -> int:
        return max_area_cake_cuts(h, w, horizontalCuts, verticalCuts)
