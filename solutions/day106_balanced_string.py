# Day 106: Replace the Substring for Balanced String (LeetCode 1234)
#
# Problem:
#   You are given a string s of length n containing only four kinds of characters:
#   'Q', 'W', 'E', and 'R'. A string is said to be balanced if each of its characters
#   appears n / 4 times where n is the length of the string.
#   Return the minimum length of the substring that can be replaced with any other
#   string of the same length to make s balanced. If s is already balanced, return 0.
#
# Mathematical / Algorithmic Insight:
#   A window s[left..right] can be replaced to balance the entire string iff every
#   character *outside* the window appears at most target = n // 4 times.
#   Because inside the window we can freely choose replacement characters to top up
#   whichever characters are below target.
#   Sliding Window:
#     - Count total frequencies of Q, W, E, R.
#     - Expand right, decrementing count[s[right]] (removing it from outside counts).
#     - While all outside counts <= target, record window length and shrink left
#       (incrementing count[s[left]] back into outside counts).
#
#   Time Complexity: O(n) single pass sliding window
#   Space Complexity: O(1) fixed alphabet of 4 characters

import time
import unittest
from collections import Counter
from typing import List, Dict, Any, Tuple, Optional


VALID_CHARS = ("Q", "W", "E", "R")


# ─── 1. Validation & Core Sliding Window Solver (LeetCode 1234) ──────────────


def _validate_balanced_input(s: str) -> int:
    """Validates that s is a string of Q/W/E/R with length divisible by 4."""
    if not isinstance(s, str):
        raise TypeError(f"s must be a string, got {type(s).__name__}")
    n = len(s)
    if n == 0 or n % 4 != 0:
        raise ValueError(f"String length must be a positive multiple of 4, got {n}")
    for idx, ch in enumerate(s):
        if ch not in VALID_CHARS:
            raise ValueError(f"Invalid character '{ch}' at index {idx}; allowed: Q, W, E, R")
    return n // 4


def balanced_string_min_length(s: str) -> int:
    """
    Finds the minimum substring length to replace so Q/W/E/R each occur n // 4 times.

    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    target = _validate_balanced_input(s)
    n = len(s)
    counts = Counter(s)

    # Already balanced?
    if all(counts[ch] == target for ch in VALID_CHARS):
        return 0

    best = n
    left = 0

    for right, ch in enumerate(s):
        counts[ch] -= 1
        while (
            left < n
            and counts["Q"] <= target
            and counts["W"] <= target
            and counts["E"] <= target
            and counts["R"] <= target
        ):
            best = min(best, right - left + 1)
            counts[s[left]] += 1
            left += 1

    return best


def balanced_string_with_metrics(s: str) -> Dict[str, Any]:
    """
    Computes minimum replacement window length with frequency surplus/deficit metrics.
    """
    start_time = time.perf_counter()
    target = _validate_balanced_input(s)
    counts = Counter(s)
    surplus = {ch: max(0, counts.get(ch, 0) - target) for ch in VALID_CHARS}
    deficit = {ch: max(0, target - counts.get(ch, 0)) for ch in VALID_CHARS}

    min_len = balanced_string_min_length(s)
    elapsed_us = (time.perf_counter() - start_time) * 1_000_000

    return {
        "length": len(s),
        "target_per_char": target,
        "frequencies": {ch: counts.get(ch, 0) for ch in VALID_CHARS},
        "surplus": surplus,
        "deficit": deficit,
        "min_replace_length": min_len,
        "already_balanced": min_len == 0,
        "elapsed_us": round(elapsed_us, 3),
    }


class Solution:
    """LeetCode 1234: Replace the Substring for Balanced String."""

    def balancedString(self, s: str) -> int:
        return balanced_string_min_length(s)



# ─── 2. Window Locator, Replacement Builder & Brute-Force Baseline ───────────


def find_optimal_replacement_window(s: str) -> Optional[Tuple[int, int, str]]:
    """
    Returns (start, end_inclusive, substring) of a shortest valid replacement window,
    or None if the string is already balanced.
    """
    target = _validate_balanced_input(s)
    n = len(s)
    counts = Counter(s)

    if all(counts[ch] == target for ch in VALID_CHARS):
        return None

    best_len = n + 1
    best_range: Optional[Tuple[int, int]] = None
    left = 0

    for right, ch in enumerate(s):
        counts[ch] -= 1
        while (
            left < n
            and counts["Q"] <= target
            and counts["W"] <= target
            and counts["E"] <= target
            and counts["R"] <= target
        ):
            cur_len = right - left + 1
            if cur_len < best_len:
                best_len = cur_len
                best_range = (left, right)
            counts[s[left]] += 1
            left += 1

    if best_range is None:
        return None
    l_idx, r_idx = best_range
    return (l_idx, r_idx, s[l_idx:r_idx + 1])


def construct_balanced_string(s: str) -> str:
    """
    Produces a valid balanced string by replacing one shortest optimal window.
    """
    target = _validate_balanced_input(s)
    window = find_optimal_replacement_window(s)
    if window is None:
        return s

    left, right, _ = window
    outside = s[:left] + s[right + 1:]
    outside_counts = Counter(outside)

    replacement_chars: List[str] = []
    for ch in VALID_CHARS:
        need = target - outside_counts.get(ch, 0)
        if need > 0:
            replacement_chars.extend([ch] * need)

    return s[:left] + "".join(replacement_chars) + s[right + 1:]


def balanced_string_brute_force(s: str) -> int:
    """
    O(n^2) brute-force baseline checking all candidate replacement windows.
    """
    target = _validate_balanced_input(s)
    n = len(s)
    total = Counter(s)
    if all(total[ch] == target for ch in VALID_CHARS):
        return 0

    best = n
    for i in range(n):
        outside = dict(total)
        for j in range(i, n):
            outside[s[j]] -= 1
            if all(outside.get(ch, 0) <= target for ch in VALID_CHARS):
                best = min(best, j - i + 1)
                break
    return best



# ─── 3. ASCII Window Visualizer & Benchmark Suite ────────────────────────────


def visualize_balanced_window(s: str) -> str:
    """
    Renders an ASCII diagram highlighting the shortest replacement window,
    character surplus/deficit breakdown, and a concrete balanced output.
    """
    target = _validate_balanced_input(s)
    counts = Counter(s)
    window = find_optimal_replacement_window(s)

    lines: List[str] = []
    lines.append("=" * 76)
    lines.append(f"BALANCED STRING REPLACEMENT VISUALIZER (n = {len(s)}, target = {target}/char)")
    lines.append("=" * 76)

    freq_line = "  ".join(
        f"{ch}: {counts.get(ch, 0)} (Δ={counts.get(ch, 0) - target:+d})"
        for ch in VALID_CHARS
    )
    lines.append(f"Frequencies: {freq_line}")
    lines.append("-" * 76)

    if window is None:
        lines.append(f"String:  {s}")
        lines.append("STATUS: Already balanced! Minimum replacement length = 0.")
    else:
        left, right, sub = window
        balanced = construct_balanced_string(s)
        marker = " " * left + "^" * (right - left + 1)
        lines.append(f"Original: {s}")
        lines.append(f"Window:   {marker}  (indices [{left}..{right}], len={len(sub)}, sub='{sub}')")
        lines.append(f"Balanced: {balanced}")
        lines.append(f"RESULT: Replace substring of minimum length {len(sub)}.")

    lines.append("=" * 76)
    return "\n".join(lines)


def benchmark_balanced_string_algorithms(
    sizes: Optional[List[int]] = None,
    iterations: int = 50,
) -> List[Dict[str, Any]]:
    """
    Benchmarks O(n) sliding window against O(n^2) brute-force baseline.
    """
    import random

    if sizes is None:
        sizes = [40, 120, 400, 1_000]

    results: List[Dict[str, Any]] = []
    for n in sizes:
        s = "".join(random.choice(VALID_CHARS) for _ in range(n))

        t0 = time.perf_counter()
        for _ in range(iterations):
            balanced_string_min_length(s)
        win_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        brute_iters = max(1, iterations // 5)
        t0 = time.perf_counter()
        for _ in range(brute_iters):
            balanced_string_brute_force(s)
        brute_us = ((time.perf_counter() - t0) / brute_iters) * 1_000_000

        results.append({
            "length": n,
            "window_us": round(win_us, 2),
            "brute_us": round(brute_us, 2),
            "speedup": round(brute_us / max(win_us, 1e-6), 1),
        })

    return results


def format_benchmark_table(results: List[Dict[str, Any]]) -> str:
    """Formats benchmark results into an ASCII table."""
    lines: List[str] = []
    lines.append("+" + "-" * 12 + "+" + "-" * 18 + "+" + "-" * 18 + "+" + "-" * 13 + "+")
    lines.append(f"| {'Length (n)':^10} | {'Window (µs)':^16} | {'Brute Force (µs)':^16} | {'Speedup':^11} |")
    lines.append("+" + "-" * 12 + "+" + "-" * 18 + "+" + "-" * 18 + "+" + "-" * 13 + "+")

    for r in results:
        lines.append(
            f"| {r['length']:>10,d} | {r['window_us']:>16.2f} | "
            f"{r['brute_us']:>16.2f} | {r['speedup']:>10.1f}x |"
        )
    lines.append("+" + "-" * 12 + "+" + "-" * 18 + "+" + "-" * 18 + "+" + "-" * 13 + "+")
    return "\n".join(lines)



# ─── 4. Unit Test Suite (Embedded) ───────────────────────────────────────────


class TestBalancedString(unittest.TestCase):
    """Comprehensive test suite for Replace the Substring for Balanced String."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.balancedString("QWER"), 0)
        self.assertEqual(sol.balancedString("QQWE"), 1)
        self.assertEqual(sol.balancedString("QQQW"), 2)
        self.assertEqual(sol.balancedString("QQQQ"), 3)

    def test_sliding_window_matches_brute_force(self):
        cases = [
            "QWER",
            "QQWE",
            "QQQW",
            "QQQQ",
            "WQWRQQQW",
            "WWEQERQWQWWRWWERQWEQ",
            "QQQQWWWWEEEERRRR",
            "QERWQERWQQWW",
        ]
        for s in cases:
            self.assertEqual(
                balanced_string_min_length(s),
                balanced_string_brute_force(s),
                f"Mismatch for s='{s}'",
            )

    def test_construct_balanced_string(self):
        for s in ("QWER", "QQWE", "QQQW", "QQQQ", "WQWRQQQW"):
            out = construct_balanced_string(s)
            self.assertEqual(len(out), len(s))
            counts = Counter(out)
            target = len(s) // 4
            for ch in VALID_CHARS:
                self.assertEqual(counts[ch], target)

    def test_optimal_window_locator(self):
        self.assertIsNone(find_optimal_replacement_window("QWER"))
        win = find_optimal_replacement_window("QQQW")
        self.assertIsNotNone(win)
        left, right, sub = win  # type: ignore
        self.assertEqual(right - left + 1, 2)
        self.assertEqual(len(sub), 2)

    def test_metrics_collection(self):
        m = balanced_string_with_metrics("QQQW")
        self.assertEqual(m["length"], 4)
        self.assertEqual(m["target_per_char"], 1)
        self.assertEqual(m["min_replace_length"], 2)
        self.assertFalse(m["already_balanced"])
        self.assertIn("elapsed_us", m)

    def test_validation_errors(self):
        with self.assertRaises(TypeError):
            balanced_string_min_length(1234)  # type: ignore
        with self.assertRaises(ValueError):
            balanced_string_min_length("")
        with self.assertRaises(ValueError):
            balanced_string_min_length("QWE")
        with self.assertRaises(ValueError):
            balanced_string_min_length("QWEX")

    def test_visualizer_and_benchmark(self):
        vis = visualize_balanced_window("QQQW")
        self.assertIn("BALANCED STRING REPLACEMENT VISUALIZER", vis)
        self.assertIn("Balanced:", vis)

        bench = benchmark_balanced_string_algorithms([40], iterations=5)
        tbl = format_benchmark_table(bench)
        self.assertIn("Window (µs)", tbl)



# ─── 5. Demonstration CLI Runner ──────────────────────────────────────────────


def main() -> None:
    """Demonstration CLI entrypoint for Day 106."""
    samples = ["QWER", "QQWE", "QQQW", "WQWRQQQW"]

    print("\n" + "=" * 76)
    print("DAY 106: REPLACE THE SUBSTRING FOR BALANCED STRING (LEETCODE 1234)")
    print("=" * 76)

    for s in samples:
        print("\n" + visualize_balanced_window(s))

    print("\n[Execution Performance Benchmark]")
    bench_results = benchmark_balanced_string_algorithms([40, 120, 400, 1_000], iterations=40)
    print(format_benchmark_table(bench_results))
    print("\nDone.")


if __name__ == "__main__":
    main()
