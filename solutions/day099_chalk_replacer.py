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
