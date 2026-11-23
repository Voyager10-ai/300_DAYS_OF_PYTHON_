# Day 99: Find the Student that Will Replace the Chalk (LeetCode 1894)
#
# Problem:
#   There are n students numbered 0 to n - 1. The teacher gives each student a problem
#   starting with student 0, then 1, ..., up to n - 1. After student n - 1, the teacher
#   starts over with student 0.
#
#   You are given an integer array chalk and an integer k. The i-th student uses
#   chalk[i] pieces of chalk. Initially there are k pieces of chalk.
#   If the chalk available is strictly less than what student i needs, the student
#   cannot answer and must replace the chalk.
#
#   Return the index of the student that will replace the chalk.
#
# Mathematical Insight:
#   Each complete round uses total_chalk = sum(chalk) pieces.
#   Full rounds do not change the relative position of who runs out of chalk.
#   Hence: k = k % total_chalk reduces k to strictly within [0, total_chalk - 1].
#   Then a single pass through chalk finds the first i where k < chalk[i].
#   Time Complexity: O(n) linear scan or O(n + log n) with prefix binary search.
#   Space Complexity: O(1) auxiliary space.

import time
import unittest
from typing import List, Dict, Any, Tuple, Optional


# ─── 1. Validation & Core Linear Chalk Replacer (LeetCode 1894) ───────────────


def _validate_inputs(chalk: List[int], k: int) -> None:
    """Validates chalk array and initial chalk count k."""
    if not isinstance(chalk, list):
        raise TypeError(f"chalk must be a list, got {type(chalk).__name__}")
    if not chalk:
        raise ValueError("chalk array must not be empty")
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError(f"k must be an integer, got {type(k).__name__}")
    if k < 0:
        raise ValueError(f"k must be non-negative, got {k}")

    for idx, c in enumerate(chalk):
        if not isinstance(c, int) or isinstance(c, bool):
            raise TypeError(f"chalk[{idx}] must be an integer, got {type(c).__name__}")
        if c <= 0:
            raise ValueError(f"chalk[{idx}] must be strictly positive, got {c}")


def chalk_replacer_linear(chalk: List[int], k: int) -> int:
    """
    Finds index of student who replaces chalk using O(n) sum and linear scan.

    Args:
        chalk: Positive pieces of chalk required per student.
        k: Initial pieces of chalk.

    Returns:
        Index of the student who must replace the chalk.
    """
    _validate_inputs(chalk, k)

    total_chalk = sum(chalk)
    rem_k = k % total_chalk

    for i, pieces in enumerate(chalk):
        if rem_k < pieces:
            return i
        rem_k -= pieces

    return 0


def chalk_replacer_with_metrics(chalk: List[int], k: int) -> Dict[str, Any]:
    """
    Finds the chalk replacer and captures execution and round-cycle metrics.

    Returns:
        Dictionary with index, full_rounds, remaining_k, total_chalk, and elapsed_us.
    """
    start_time = time.perf_counter()
    _validate_inputs(chalk, k)

    total_chalk = sum(chalk)
    full_rounds = k // total_chalk
    rem_k = k % total_chalk
    inspected_students = 0
    replacer_idx = -1

    curr = rem_k
    for i, pieces in enumerate(chalk):
        inspected_students += 1
        if curr < pieces:
            replacer_idx = i
            break
        curr -= pieces

    elapsed_us = (time.perf_counter() - start_time) * 1_000_000

    return {
        "replacer_student_index": replacer_idx,
        "full_rounds_completed": full_rounds,
        "initial_chalk_k": k,
        "total_chalk_per_round": total_chalk,
        "remaining_chalk_last_round": rem_k,
        "students_inspected_last_round": inspected_students,
        "elapsed_us": round(elapsed_us, 3),
    }


class Solution:
    """LeetCode 1894: Find the Student that Will Replace the Chalk."""

    def chalkReplacer(self, chalk: List[int], k: int) -> int:
        return chalk_replacer_linear(chalk, k)



# ─── 2. Prefix Sums Binary Search & Step Simulation Tracker ──────────────────


def build_prefix_sums(chalk: List[int]) -> List[int]:
    """
    Computes running prefix sums of chalk requirements.

    Args:
        chalk: List of chalk required per student.

    Returns:
        prefix: prefix[i] = chalk[0] + ... + chalk[i].
    """
    prefix: List[int] = []
    curr = 0
    for c in chalk:
        curr += c
        prefix.append(curr)
    return prefix


def chalk_replacer_binary_search(chalk: List[int], k: int) -> int:
    """
    Finds the student who replaces chalk using prefix sums + binary search in O(log n).

    Args:
        chalk: Positive pieces of chalk required per student.
        k: Initial pieces of chalk.

    Returns:
        Index of the student who replaces chalk.
    """
    _validate_inputs(chalk, k)
    prefix = build_prefix_sums(chalk)
    rem_k = k % prefix[-1]

    # Binary search for the first index where prefix[mid] > rem_k
    lo, hi = 0, len(prefix) - 1
    ans = hi

    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if prefix[mid] > rem_k:
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1

    return ans


def simulate_chalk_rounds(
    chalk: List[int],
    k: int,
    max_steps: int = 20,
) -> List[Dict[str, Any]]:
    """
    Simulates chalk consumption turn-by-turn.

    Args:
        chalk: List of chalk required per student.
        k: Initial pieces of chalk.
        max_steps: Maximum turns to record in simulation history.

    Returns:
        List of turn events.
    """
    _validate_inputs(chalk, k)
    total_chalk = sum(chalk)
    rem_k = k % total_chalk  # Fast-forward complete rounds

    steps: List[Dict[str, Any]] = []
    curr_chalk = rem_k
    n = len(chalk)

    for step_num in range(1, max_steps + 1):
        student_idx = (step_num - 1) % n
        req = chalk[student_idx]

        if curr_chalk < req:
            steps.append({
                "step": step_num,
                "student": student_idx,
                "chalk_available": curr_chalk,
                "chalk_required": req,
                "status": "REPLACE_CHALK",
                "chalk_after": curr_chalk,
            })
            break
        else:
            curr_chalk -= req
            steps.append({
                "step": step_num,
                "student": student_idx,
                "chalk_available": curr_chalk + req,
                "chalk_required": req,
                "status": "SERVED",
                "chalk_after": curr_chalk,
            })

    return steps



# ─── 3. ASCII Chalk Consumption Visualizer & Benchmark Suite ─────────────────


def visualize_chalk_consumption(chalk: List[int], k: int) -> str:
    """
    Renders an ASCII diagram depicting chalk consumption across students,
    fast-forwarded rounds, and highlighting who replaces the chalk.

    Args:
        chalk: List of chalk required per student.
        k: Initial chalk amount.

    Returns:
        Formatted ASCII multi-line string.
    """
    _validate_inputs(chalk, k)
    total_chalk = sum(chalk)
    full_rounds = k // total_chalk
    rem_k = k % total_chalk
    replacer_idx = chalk_replacer_linear(chalk, k)

    lines: List[str] = []
    lines.append("=" * 76)
    lines.append(f"CHALK CONSUMPTION TIMELINE (k = {k:,d}, Students = {len(chalk)})")
    lines.append("=" * 76)
    lines.append(f"Total chalk consumed per round: {total_chalk:,d}")
    lines.append(f"Full cycles completed:         {full_rounds:,d} round(s) ({full_rounds * total_chalk:,d} chalk used)")
    lines.append(f"Chalk remaining at final lap:   {rem_k:,d}")
    lines.append("-" * 76)

    header = f"{'Student':<9} | {'Required':<10} | {'Chalk Before':<14} | {'Chalk After':<13} | {'Outcome'}"
    lines.append(header)
    lines.append("-" * 76)

    curr = rem_k
    for i, pieces in enumerate(chalk):
        if curr < pieces:
            outcome = f"🔴 MUST REPLACE CHALK (needs {pieces}, has {curr})"
            lines.append(f"Student {i:<2d} | {pieces:<10d} | {curr:<14d} | {curr:<13d} | {outcome}")
            break
        else:
            outcome = f"🟢 Answered (used {pieces})"
            lines.append(f"Student {i:<2d} | {pieces:<10d} | {curr:<14d} | {curr - pieces:<13d} | {outcome}")
            curr -= pieces

    lines.append("-" * 76)
    lines.append(f"RESULT: Student {replacer_idx} must replace the chalk.")
    lines.append("=" * 76)
    return "\n".join(lines)


def benchmark_chalk_replacer_algorithms(
    sizes: Optional[List[int]] = None,
    iterations: int = 200,
) -> List[Dict[str, Any]]:
    """
    Benchmarks linear scan vs binary search prefix solver across varying class sizes.

    Args:
        sizes: Student count sizes.
        iterations: Number of test executions per size.

    Returns:
        List of benchmark metric dictionaries.
    """
    import random

    if sizes is None:
        sizes = [100, 1_000, 10_000, 100_000]

    results: List[Dict[str, Any]] = []

    for n in sizes:
        chalk = [random.randint(1, 20) for _ in range(n)]
        total = sum(chalk)
        k = total * 10 + (total // 2)

        # 1. Linear scan
        t0 = time.perf_counter()
        for _ in range(iterations):
            chalk_replacer_linear(chalk, k)
        linear_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 2. Binary search (including prefix sum build)
        t0 = time.perf_counter()
        for _ in range(iterations):
            chalk_replacer_binary_search(chalk, k)
        bs_total_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        # 3. Binary search on precomputed prefix sum
        prefix = build_prefix_sums(chalk)
        rem_k = k % prefix[-1]
        t0 = time.perf_counter()
        for _ in range(iterations):
            import bisect
            bisect.bisect_right(prefix, rem_k)
        bs_query_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

        results.append({
            "students": n,
            "linear_us": round(linear_us, 2),
            "bs_total_us": round(bs_total_us, 2),
            "bs_query_us": round(bs_query_us, 4),
        })

    return results


def format_benchmark_table(results: List[Dict[str, Any]]) -> str:
    """Formats benchmark results into an ASCII table."""
    lines: List[str] = []
    lines.append("+" + "-" * 14 + "+" + "-" * 18 + "+" + "-" * 20 + "+" + "-" * 18 + "+")
    lines.append(f"| {'Students (n)':^12} | {'Linear Scan (µs)':^16} | {'Prefix+BS (µs)':^18} | {'BS Query (µs)':^16} |")
    lines.append("+" + "-" * 14 + "+" + "-" * 18 + "+" + "-" * 20 + "+" + "-" * 18 + "+")

    for r in results:
        lines.append(
            f"| {r['students']:>12,d} | {r['linear_us']:>16.2f} | "
            f"{r['bs_total_us']:>18.2f} | {r['bs_query_us']:>16.4f} |"
        )
    lines.append("+" + "-" * 14 + "+" + "-" * 18 + "+" + "-" * 20 + "+" + "-" * 18 + "+")
    return "\n".join(lines)



# ─── 4. Unit Test Suite (Embedded) ───────────────────────────────────────────


class TestChalkReplacer(unittest.TestCase):
    """Comprehensive test suite for chalk replacer solvers."""

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertEqual(sol.chalkReplacer([5, 1, 5], 22), 0)
        self.assertEqual(sol.chalkReplacer([3, 4, 1, 2], 25), 1)

    def test_linear_and_binary_search_equivalence(self):
        test_cases = [
            ([5, 1, 5], 22),
            ([3, 4, 1, 2], 25),
            ([1], 100),
            ([7, 2, 8, 3, 5], 0),
            ([7, 2, 8, 3, 5], 7),
            ([7, 2, 8, 3, 5], 9),
            ([7, 2, 8, 3, 5], 24),
            ([7, 2, 8, 3, 5], 25),
            ([1, 2, 3], 10**12),
        ]
        for chalk, k in test_cases:
            lin = chalk_replacer_linear(chalk, k)
            bs = chalk_replacer_binary_search(chalk, k)
            self.assertEqual(lin, bs, f"Mismatch on chalk={chalk}, k={k}: linear={lin}, bs={bs}")

    def test_single_student(self):
        self.assertEqual(chalk_replacer_linear([42], 0), 0)
        self.assertEqual(chalk_replacer_linear([42], 41), 0)
        self.assertEqual(chalk_replacer_linear([42], 42), 0)
        self.assertEqual(chalk_replacer_linear([42], 1000), 0)

    def test_exact_multiples_of_total(self):
        chalk = [2, 3, 5]  # sum = 10
        self.assertEqual(chalk_replacer_linear(chalk, 10), 0)
        self.assertEqual(chalk_replacer_linear(chalk, 20), 0)
        self.assertEqual(chalk_replacer_linear(chalk, 30), 0)

    def test_simulation_tracker(self):
        steps = simulate_chalk_rounds([3, 4, 1, 2], 25)
        self.assertTrue(len(steps) > 0)
        self.assertEqual(steps[-1]["status"], "REPLACE_CHALK")
        self.assertEqual(steps[-1]["student"], 1)

    def test_metrics_collection(self):
        metrics = chalk_replacer_with_metrics([3, 4, 1, 2], 25)
        self.assertEqual(metrics["replacer_student_index"], 1)
        self.assertEqual(metrics["full_rounds_completed"], 2)
        self.assertEqual(metrics["remaining_chalk_last_round"], 5)
        self.assertIn("elapsed_us", metrics)

    def test_validation_errors(self):
        with self.assertRaises(TypeError):
            chalk_replacer_linear("invalid", 10)  # type: ignore
        with self.assertRaises(ValueError):
            chalk_replacer_linear([], 10)
        with self.assertRaises(TypeError):
            chalk_replacer_linear([1, 2], "10")  # type: ignore
        with self.assertRaises(ValueError):
            chalk_replacer_linear([1, 2], -5)
        with self.assertRaises(ValueError):
            chalk_replacer_linear([1, 0, 3], 10)
        with self.assertRaises(ValueError):
            chalk_replacer_linear([1, -2, 3], 10)

    def test_visualizer_and_benchmark(self):
        vis = visualize_chalk_consumption([3, 4, 1, 2], 25)
        self.assertIn("CHALK CONSUMPTION TIMELINE", vis)
        self.assertIn("Student 1 must replace the chalk", vis)

        bench = benchmark_chalk_replacer_algorithms([50], iterations=5)
        tbl = format_benchmark_table(bench)
        self.assertIn("Students (n)", tbl)



# ─── 5. Demonstration CLI Runner ──────────────────────────────────────────────


def main() -> None:
    """Demonstration CLI entrypoint for Day 99."""
    chalk = [3, 4, 1, 2]
    k = 25

    print("\n" + "=" * 76)
    print("DAY 99: FIND THE STUDENT THAT WILL REPLACE THE CHALK (LEETCODE 1894)")
    print("=" * 76)

    print("\n[1] Chalk Consumption Timeline:")
    print(visualize_chalk_consumption(chalk, k))

    print("\n[2] Execution Metrics:")
    metrics = chalk_replacer_with_metrics(chalk, k)
    for key, val in metrics.items():
        print(f"    {key:<30}: {val}")

    print("\n[3] Execution Performance Benchmark:")
    bench_results = benchmark_chalk_replacer_algorithms([100, 1_000, 10_000, 50_000], iterations=50)
    print(format_benchmark_table(bench_results))
    print("\nDone.")


if __name__ == "__main__":
    main()
