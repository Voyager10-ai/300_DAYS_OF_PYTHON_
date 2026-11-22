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
