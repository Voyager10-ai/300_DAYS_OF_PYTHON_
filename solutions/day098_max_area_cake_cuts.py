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



# ─── 2. Piece Dimensions Extractor & K-Largest Pieces ─────────────────────────


def get_cake_slice_intervals(dimension: int, cuts: List[int]) -> List[int]:
    """
    Computes consecutive segment lengths along a cake dimension.

    Args:
        dimension: Length of dimension (height or width).
        cuts: List of cut coordinates along this dimension.

    Returns:
        List of interval lengths sorted by coordinate.
    """
    sorted_cuts = sorted(set(c for c in cuts if 0 < c < dimension))
    intervals: List[int] = []
    prev = 0
    for c in sorted_cuts:
        intervals.append(c - prev)
        prev = c
    intervals.append(dimension - prev)
    return intervals


def get_all_cake_piece_dimensions(
    h: int,
    w: int,
    horizontalCuts: List[int],
    verticalCuts: List[int],
) -> List[Tuple[int, int, int]]:
    """
    Extracts all individual cake pieces as (piece_height, piece_width, piece_area).

    Args:
        h: Cake height.
        w: Cake width.
        horizontalCuts: Horizontal cuts.
        verticalCuts: Vertical cuts.

    Returns:
        List of tuples (height, width, area) for each piece.
    """
    _validate_inputs(h, w, horizontalCuts, verticalCuts)
    h_intervals = get_cake_slice_intervals(h, horizontalCuts)
    v_intervals = get_cake_slice_intervals(w, verticalCuts)

    pieces: List[Tuple[int, int, int]] = []
    for dh in h_intervals:
        for dw in v_intervals:
            pieces.append((dh, dw, dh * dw))
    return pieces


def get_k_largest_pieces(
    h: int,
    w: int,
    horizontalCuts: List[int],
    verticalCuts: List[int],
    k: int,
) -> List[Tuple[int, int, int]]:
    """
    Returns the k largest cake pieces sorted descending by area.

    Args:
        h: Cake height.
        w: Cake width.
        horizontalCuts: Horizontal cuts.
        verticalCuts: Vertical cuts.
        k: Number of largest pieces to return.

    Returns:
        List of at most k tuples: (piece_height, piece_width, piece_area).
    """
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        raise ValueError(f"k must be a positive integer, got {k}")

    _validate_inputs(h, w, horizontalCuts, verticalCuts)
    h_intervals = sorted(get_cake_slice_intervals(h, horizontalCuts), reverse=True)
    v_intervals = sorted(get_cake_slice_intervals(w, verticalCuts), reverse=True)

    # Use max-heap style generation or bounded exploration
    import heapq

    # Store (-area, i, j)
    heap: List[Tuple[int, int, int]] = [(-h_intervals[0] * v_intervals[0], 0, 0)]
    visited = {(0, 0)}
    result: List[Tuple[int, int, int]] = []

    total_pieces = len(h_intervals) * len(v_intervals)
    k = min(k, total_pieces)

    while heap and len(result) < k:
        neg_area, i, j = heapq.heappop(heap)
        dh, dw = h_intervals[i], v_intervals[j]
        result.append((dh, dw, -neg_area))

        # Push neighbor (i + 1, j)
        if i + 1 < len(h_intervals) and (i + 1, j) not in visited:
            visited.add((i + 1, j))
            heap.append((-h_intervals[i + 1] * v_intervals[j], i + 1, j))
            heapq.heapify(heap)

        # Push neighbor (i, j + 1)
        if j + 1 < len(v_intervals) and (i, j + 1) not in visited:
            visited.add((i, j + 1))
            heap.append((-h_intervals[i] * v_intervals[j + 1], i, j + 1))
            heapq.heapify(heap)

    return result
