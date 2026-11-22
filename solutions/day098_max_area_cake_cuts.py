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



# ─── 3. ASCII Cake Grid Visualizer & Benchmark Suite ─────────────────────────


def visualize_cake_cuts(
    h: int,
    w: int,
    horizontalCuts: List[int],
    verticalCuts: List[int],
) -> str:
    """
    Renders an ASCII visualization of the cake, showing horizontal & vertical cuts
    and highlighting the maximum area slice.

    Args:
        h: Cake height.
        w: Cake width.
        horizontalCuts: List of horizontal cuts.
        verticalCuts: List of vertical cuts.

    Returns:
        Formatted ASCII diagram string.
    """
    _validate_inputs(h, w, horizontalCuts, verticalCuts)
    h_intervals = get_cake_slice_intervals(h, horizontalCuts)
    v_intervals = get_cake_slice_intervals(w, verticalCuts)
    max_h = max(h_intervals)
    max_w = max(v_intervals)
    max_area = (max_h * max_w) % MOD_DEFAULT

    lines: List[str] = []
    lines.append("=" * 76)
    lines.append(f"CAKE CUTS GRID VISUALIZER ({h} x {w})")
    lines.append(f"Horizontal cuts: {sorted(set(horizontalCuts))} | Vertical cuts: {sorted(set(verticalCuts))}")
    lines.append("=" * 76)

    lines.append(f"Horizontal intervals (heights): {h_intervals} -> max Δh = {max_h}")
    lines.append(f"Vertical intervals (widths):    {v_intervals} -> max Δw = {max_w}")
    lines.append(f"Maximum Piece Area: {max_h} x {max_w} = {max_h * max_w} (mod 10^9+7: {max_area})")
    lines.append("-" * 76)

    # Build ASCII 2D representation of intervals
    col_width = 10
    top_border = "+" + ("-" * col_width + "+") * len(v_intervals)
    lines.append("Top of cake (y=0):")
    lines.append(top_border)

    for row_idx, dh in enumerate(h_intervals):
        # Row content
        cell_strs = []
        for col_idx, dw in enumerate(v_intervals):
            area = dh * dw
            is_max = (dh == max_h and dw == max_w)
            tag = "★ MAX" if is_max else f"{area}"
            cell_strs.append(f"{tag:^10}")
        lines.append("|" + "|".join(cell_strs) + f"| Δh={dh}")

        # Dimension details row
        dim_strs = [f"{dh}x{dw}".center(col_width) for dw in v_intervals]
        lines.append("|" + "|".join(dim_strs) + "|")

        # Bottom border for row
        lines.append(top_border)

    # Column widths at bottom
    bot_widths = [f"Δw={dw}".center(col_width) for dw in v_intervals]
    lines.append(" " + " ".join(bot_widths) + "  (Bottom of cake)")
    lines.append("=" * 76)

    return "\n".join(lines)


def benchmark_cake_cut_algorithms(
    cut_counts: Optional[List[int]] = None,
    iterations: int = 100,
) -> List[Dict[str, Any]]:
    """
    Benchmarks greedy sorting algorithm across varying numbers of cuts.

    Args:
        cut_counts: List of cut sizes to test.
        iterations: Number of test iterations per size.

    Returns:
        List of dictionaries with timing benchmarks.
    """
    import random

    if cut_counts is None:
        cut_counts = [100, 1_000, 10_000, 50_000]

    h_cake = 1_000_000_000
    w_cake = 1_000_000_000
    results: List[Dict[str, Any]] = []

    for n_cuts in cut_counts:
        # Generate random cuts
        h_cuts = random.sample(range(1, h_cake), min(n_cuts, h_cake - 1))
        v_cuts = random.sample(range(1, w_cake), min(n_cuts, w_cake - 1))

        t0 = time.perf_counter()
        for _ in range(iterations):
            max_area_cake_cuts(h_cake, w_cake, h_cuts, v_cuts)
        avg_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        results.append({
            "num_cuts": n_cuts,
            "total_pieces": (n_cuts + 1) ** 2,
            "avg_us": round(avg_us, 2),
            "pieces_per_ms": round(((n_cuts + 1) ** 2) / max(avg_us / 1000, 1e-6)),
        })

    return results


def format_benchmark_table(results: List[Dict[str, Any]]) -> str:
    """Formats benchmark results into an ASCII table."""
    lines: List[str] = []
    lines.append("+" + "-" * 14 + "+" + "-" * 20 + "+" + "-" * 16 + "+" + "-" * 20 + "+")
    lines.append(f"| {'Cuts Per Axis':^12} | {'Total Pieces':^18} | {'Latency (µs)':^14} | {'Pieces / ms':^18} |")
    lines.append("+" + "-" * 14 + "+" + "-" * 20 + "+" + "-" * 16 + "+" + "-" * 20 + "+")

    for r in results:
        lines.append(
            f"| {r['num_cuts']:>12,d} | {r['total_pieces']:>18,d} | "
            f"{r['avg_us']:>14.2f} | {r['pieces_per_ms']:>18,d} |"
        )
    lines.append("+" + "-" * 14 + "+" + "-" * 20 + "+" + "-" * 16 + "+" + "-" * 20 + "+")
    return "\n".join(lines)



# ─── 4. Unit Test Suite (Embedded) ───────────────────────────────────────────


class TestMaxAreaCakeCuts(unittest.TestCase):
    """Comprehensive test suite for cake cuts maximum area."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.maxArea(5, 4, [1, 2, 4], [1, 3]), 4)
        self.assertEqual(sol.maxArea(5, 4, [3, 1], [1]), 6)
        self.assertEqual(sol.maxArea(5, 4, [3], [3]), 9)

    def test_no_cuts_full_cake(self):
        self.assertEqual(max_area_cake_cuts(10, 20, [], []), 200)
        self.assertEqual(max_area_cake_cuts(5, 5, [], [2]), 15)

    def test_duplicate_cuts(self):
        self.assertEqual(max_area_cake_cuts(5, 4, [1, 2, 2, 4], [1, 3, 3]), 4)

    def test_large_dimensions_modulo(self):
        h = 1_000_000_000
        w = 1_000_000_000
        # No cuts, answer is (10^9 * 10^9) % 1000000007
        expected = (h * w) % MOD_DEFAULT
        self.assertEqual(max_area_cake_cuts(h, w, [], []), expected)

    def test_piece_extraction_and_k_largest(self):
        pieces = get_all_cake_piece_dimensions(5, 4, [1, 2, 4], [1, 3])
        self.assertEqual(len(pieces), 12)  # 4 vertical slices x 3 horizontal slices

        top3 = get_k_largest_pieces(5, 4, [1, 2, 4], [1, 3], 3)
        self.assertEqual(len(top3), 3)
        self.assertEqual(top3[0], (2, 2, 4))
        # Test k exceeding total pieces
        all_k = get_k_largest_pieces(5, 4, [1, 2, 4], [1, 3], 50)
        self.assertEqual(len(all_k), 12)

    def test_metrics_collection(self):
        res = max_area_cake_with_metrics(5, 4, [1, 2, 4], [1, 3])
        self.assertEqual(res["max_area"], 4)
        self.assertEqual(res["raw_max_area"], 4)
        self.assertEqual(res["max_h_gap"], 2)
        self.assertEqual(res["max_w_gap"], 2)
        self.assertEqual(res["total_pieces"], 12)
        self.assertIn("elapsed_us", res)

    def test_validation_errors(self):
        with self.assertRaises(ValueError):
            max_area_cake_cuts(1, 5, [1], [1])
        with self.assertRaises(ValueError):
            max_area_cake_cuts(5, 1, [1], [1])
        with self.assertRaises(TypeError):
            max_area_cake_cuts(5, 5, "invalid", [1])  # type: ignore
        with self.assertRaises(TypeError):
            max_area_cake_cuts(5, 5, [1], "invalid")  # type: ignore
        with self.assertRaises(ValueError):
            max_area_cake_cuts(5, 5, [10], [1])
        with self.assertRaises(ValueError):
            get_k_largest_pieces(5, 5, [1], [1], 0)

    def test_visualizer_and_benchmark(self):
        output = visualize_cake_cuts(5, 4, [1, 2, 4], [1, 3])
        self.assertIn("CAKE CUTS GRID VISUALIZER", output)
        self.assertIn("★ MAX", output)

        bench = benchmark_cake_cut_algorithms([10], iterations=5)
        table = format_benchmark_table(bench)
        self.assertIn("Cuts Per Axis", table)



# ─── 5. Demonstration CLI Runner ──────────────────────────────────────────────


def main() -> None:
    """Demonstration CLI entrypoint for Day 98."""
    h = 5
    w = 4
    horizontalCuts = [1, 2, 4]
    verticalCuts = [1, 3]

    print("\n" + "=" * 76)
    print("DAY 98: MAXIMUM AREA OF A PIECE OF CAKE AFTER CUTS (LEETCODE 1465)")
    print("=" * 76)

    print("\n[1] Cake Cuts Grid Visualization:")
    print(visualize_cake_cuts(h, w, horizontalCuts, verticalCuts))

    print("\n[2] Top 3 Largest Pieces:")
    top_pieces = get_k_largest_pieces(h, w, horizontalCuts, verticalCuts, 3)
    for rank, (dh, dw, area) in enumerate(top_pieces, 1):
        print(f"    Rank #{rank}: Height {dh} x Width {dw} = Area {area}")

    print("\n[3] Execution Performance Benchmark:")
    bench_results = benchmark_cake_cut_algorithms([100, 1_000, 10_000, 50_000], iterations=50)
    print(format_benchmark_table(bench_results))
    print("\nDone.")


if __name__ == "__main__":
    main()
