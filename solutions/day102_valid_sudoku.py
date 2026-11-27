# Day 102: Valid Sudoku (LeetCode 36)
#
# Problem:
#   Determine if a 9 x 9 Sudoku board is valid. Only the filled cells need to be
#   validated according to the following rules:
#     1. Each row must contain the digits 1-9 without repetition.
#     2. Each column must contain the digits 1-9 without repetition.
#     3. Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9
#        without repetition.
#
#   Note:
#     - A Sudoku board (partially filled) could be valid but is not necessarily solvable.
#     - Only the filled cells need to be validated according to the mentioned rules.
#
# Mathematical Insight:
#   For every cell (r, c) with digit d:
#     - Row index: r (0 <= r < 9)
#     - Column index: c (0 <= c < 9)
#     - 3x3 Box index: (r // 3) * 3 + (c // 3) (0 <= box < 9)
#   We can use HashSets or 9-bit bitmasks to track seen digits in O(1) time per cell.
#   Total board cells = 81 -> Constant Time Complexity O(1), Constant Space O(1).

import time
import unittest
from typing import List, Dict, Any, Set, Tuple, Optional


# ─── 1. Validation & Core Solvers (LeetCode 36) ───────────────────────────────


def _validate_board_format(board: List[List[str]]) -> None:
    """Validates that board is a 9x9 matrix containing '.' or digits '1'-'9'."""
    if not isinstance(board, list) or len(board) != 9:
        raise ValueError(f"Board must be a list of 9 rows, got {type(board).__name__} of length {len(board) if isinstance(board, list) else 'N/A'}")

    valid_chars = set("123456789.")
    for r_idx, row in enumerate(board):
        if not isinstance(row, list) or len(row) != 9:
            raise ValueError(f"Row {r_idx} must have exactly 9 columns")
        for c_idx, val in enumerate(row):
            if not isinstance(val, str) or val not in valid_chars:
                raise ValueError(f"Invalid cell value '{val}' at ({r_idx}, {c_idx}); must be '.' or '1'-'9'")


def is_valid_sudoku_hashset(board: List[List[str]]) -> bool:
    """
    Validates a 9x9 Sudoku board using sets in a single pass.

    Time Complexity: O(1) (fixed 81 operations)
    Space Complexity: O(1) (fixed sets bounded by 9 elements each)
    """
    _validate_board_format(board)

    rows: List[Set[str]] = [set() for _ in range(9)]
    cols: List[Set[str]] = [set() for _ in range(9)]
    boxes: List[Set[str]] = [set() for _ in range(9)]

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == ".":
                continue

            box_idx = (r // 3) * 3 + (c // 3)

            if val in rows[r] or val in cols[c] or val in boxes[box_idx]:
                return False

            rows[r].add(val)
            cols[c].add(val)
            boxes[box_idx].add(val)

    return True


def is_valid_sudoku_bitmask(board: List[List[str]]) -> bool:
    """
    Validates a 9x9 Sudoku board using bitwise integer bitmasks.

    Each row, col, and 3x3 box is represented by an integer bitmask where
    the digit d sets bit (1 << int(d)).

    Time Complexity: O(1)
    Space Complexity: O(1) (only 27 integer variables)
    """
    _validate_board_format(board)

    row_masks = [0] * 9
    col_masks = [0] * 9
    box_masks = [0] * 9

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == ".":
                continue

            d = ord(val) - ord('0')
            bit = 1 << d
            box_idx = (r // 3) * 3 + (c // 3)

            if (row_masks[r] & bit) or (col_masks[c] & bit) or (box_masks[box_idx] & bit):
                return False

            row_masks[r] |= bit
            col_masks[c] |= bit
            box_masks[box_idx] |= bit

    return True


def validate_sudoku_with_metrics(board: List[List[str]]) -> Dict[str, Any]:
    """
    Validates the Sudoku board and captures filled cell count and execution metrics.

    Returns:
        Dictionary containing is_valid, filled_cells, empty_cells, and elapsed_us.
    """
    start_time = time.perf_counter()
    _validate_board_format(board)

    filled_count = 0
    for r in range(9):
        for c in range(9):
            if board[r][c] != ".":
                filled_count += 1

    valid = is_valid_sudoku_bitmask(board)
    elapsed_us = (time.perf_counter() - start_time) * 1_000_000

    return {
        "is_valid": valid,
        "filled_cells": filled_count,
        "empty_cells": 81 - filled_count,
        "fill_percentage": round((filled_count / 81) * 100, 1),
        "elapsed_us": round(elapsed_us, 3),
    }


class Solution:
    """LeetCode 36: Valid Sudoku."""

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        return is_valid_sudoku_bitmask(board)



# ─── 2. Conflict Locator & Cell Candidate Generator ──────────────────────────


def find_sudoku_conflicts(board: List[List[str]]) -> List[Dict[str, Any]]:
    """
    Identifies all duplicate digit violations across rows, columns, and 3x3 boxes.

    Returns:
        List of conflict dictionaries detailing conflict type, index, digit, and cell coordinates.
    """
    _validate_board_format(board)
    conflicts: List[Dict[str, Any]] = []

    # 1. Check rows
    for r in range(9):
        seen: Dict[str, List[Tuple[int, int]]] = {}
        for c in range(9):
            val = board[r][c]
            if val != ".":
                seen.setdefault(val, []).append((r, c))
        for digit, pos in seen.items():
            if len(pos) > 1:
                conflicts.append({
                    "scope": "row",
                    "index": r,
                    "digit": digit,
                    "occurrences": len(pos),
                    "positions": pos,
                })

    # 2. Check columns
    for c in range(9):
        seen = {}
        for r in range(9):
            val = board[r][c]
            if val != ".":
                seen.setdefault(val, []).append((r, c))
        for digit, pos in seen.items():
            if len(pos) > 1:
                conflicts.append({
                    "scope": "column",
                    "index": c,
                    "digit": digit,
                    "occurrences": len(pos),
                    "positions": pos,
                })

    # 3. Check 3x3 boxes
    for b in range(9):
        seen = {}
        top_r = (b // 3) * 3
        left_c = (b % 3) * 3
        for dr in range(3):
            for dc in range(3):
                r = top_r + dr
                c = left_c + dc
                val = board[r][c]
                if val != ".":
                    seen.setdefault(val, []).append((r, c))
        for digit, pos in seen.items():
            if len(pos) > 1:
                conflicts.append({
                    "scope": "box",
                    "index": b,
                    "digit": digit,
                    "occurrences": len(pos),
                    "positions": pos,
                })

    return conflicts


def get_cell_candidates(board: List[List[str]], row: int, col: int) -> Set[str]:
    """
    Returns valid digits ('1'-'9') that can legally be placed at (row, col).

    Args:
        board: 9x9 Sudoku board.
        row: Row index 0..8.
        col: Column index 0..8.

    Returns:
        Set of candidate digit strings.
    """
    _validate_board_format(board)
    if not (0 <= row < 9 and 0 <= col < 9):
        raise ValueError(f"Coordinates ({row}, {col}) out of 9x9 board bounds")

    if board[row][col] != ".":
        return set()

    used: Set[str] = set()

    # Digits in same row
    for c in range(9):
        if board[row][c] != ".":
            used.add(board[row][c])

    # Digits in same column
    for r in range(9):
        if board[r][col] != ".":
            used.add(board[r][col])

    # Digits in same 3x3 box
    top_r = (row // 3) * 3
    left_c = (col // 3) * 3
    for dr in range(3):
        for dc in range(3):
            val = board[top_r + dr][left_c + dc]
            if val != ".":
                used.add(val)

    all_digits = set("123456789")
    return all_digits - used



# ─── 3. ASCII Sudoku Board Visualizer & Benchmark Suite ──────────────────────


def visualize_sudoku_board(board: List[List[str]], highlight_conflicts: bool = True) -> str:
    """
    Renders an ASCII visualization of a 9x9 Sudoku board with 3x3 block borders.

    Args:
        board: 9x9 Sudoku board matrix.
        highlight_conflicts: If True, lists detected duplicates.

    Returns:
        Formatted ASCII multi-line string.
    """
    _validate_board_format(board)
    lines: List[str] = []
    lines.append("=" * 37)
    lines.append("           SUDOKU 9x9 BOARD")
    lines.append("=" * 37)

    border = "+-------+-------+-------+"
    for r in range(9):
        if r % 3 == 0:
            lines.append(border)
        row_str = "| "
        for c in range(9):
            val = board[r][c]
            row_str += val + " "
            if (c + 1) % 3 == 0:
                row_str += "| "
        lines.append(row_str)
    lines.append(border)

    is_valid = is_valid_sudoku_bitmask(board)
    lines.append(f"BOARD STATUS: {'VALID' if is_valid else 'INVALID (Conflicts Detected)'}")

    if highlight_conflicts and not is_valid:
        conflicts = find_sudoku_conflicts(board)
        lines.append("-" * 37)
        lines.append("DETECTED CONFLICTS:")
        for cf in conflicts:
            pos_str = ", ".join(f"({r},{c})" for r, c in cf["positions"])
            lines.append(f"  • Digit '{cf['digit']}' duplicated in {cf['scope']} {cf['index']}: {pos_str}")

    lines.append("=" * 37)
    return "\n".join(lines)


def benchmark_sudoku_algorithms(iterations: int = 2000) -> List[Dict[str, Any]]:
    """
    Benchmarks Bitmask validation vs HashSet validation vs Conflict Locator.

    Args:
        iterations: Number of executions per algorithm.

    Returns:
        List of benchmark metric dictionaries.
    """
    board = [
        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]

    # 1. Bitmask
    t0 = time.perf_counter()
    for _ in range(iterations):
        is_valid_sudoku_bitmask(board)
    bitmask_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

    # 2. HashSet
    t0 = time.perf_counter()
    for _ in range(iterations):
        is_valid_sudoku_hashset(board)
    hashset_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

    # 3. Conflict Locator
    t0 = time.perf_counter()
    for _ in range(iterations):
        find_sudoku_conflicts(board)
    conflict_us = ((time.perf_counter() - t0) / iterations) * 1_000_000

    return [{
        "bitmask_us": round(bitmask_us, 3),
        "hashset_us": round(hashset_us, 3),
        "conflict_us": round(conflict_us, 3),
        "speedup_bitmask_vs_hashset": round(hashset_us / max(bitmask_us, 1e-6), 1),
        "boards_per_second": int(1_000_000 / max(bitmask_us, 1e-6)),
    }]


def format_benchmark_table(results: List[Dict[str, Any]]) -> str:
    """Formats benchmark results into an ASCII table."""
    lines: List[str] = []
    lines.append("+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 18 + "+" + "-" * 12 + "+" + "-" * 18 + "+")
    lines.append(f"| {'Bitmask (µs)':^14} | {'HashSet (µs)':^14} | {'Conflicts (µs)':^16} | {'Speedup':^10} | {'Boards / sec':^16} |")
    lines.append("+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 18 + "+" + "-" * 12 + "+" + "-" * 18 + "+")

    for r in results:
        lines.append(
            f"| {r['bitmask_us']:>14.3f} | {r['hashset_us']:>14.3f} | "
            f"{r['conflict_us']:>16.3f} | {r['speedup_bitmask_vs_hashset']:>9.1f}x | {r['boards_per_second']:>16,d} |"
        )
    lines.append("+" + "-" * 16 + "+" + "-" * 16 + "+" + "-" * 18 + "+" + "-" * 12 + "+" + "-" * 18 + "+")
    return "\n".join(lines)



# ─── 4. Unit Test Suite (Embedded) ───────────────────────────────────────────


class TestValidSudoku(unittest.TestCase):
    """Comprehensive test suite for 9x9 Sudoku validation solvers."""

    def setUp(self):
        self.valid_board = [
            ["5", "3", ".", ".", "7", ".", ".", ".", "."],
            ["6", ".", ".", "1", "9", "5", ".", ".", "."],
            [".", "9", "8", ".", ".", ".", ".", "6", "."],
            ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
            ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
            ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
            [".", "6", ".", ".", ".", ".", "2", "8", "."],
            [".", ".", ".", "4", "1", "9", ".", ".", "5"],
            [".", ".", ".", ".", "8", ".", ".", "7", "9"],
        ]

    def test_leetcode_examples(self):
        sol = Solution()
        self.assertTrue(sol.isValidSudoku(self.valid_board))

        # Invalid board with duplicate '8' in col 0 and top-left box
        invalid_board = [row[:] for row in self.valid_board]
        invalid_board[0][0] = "8"
        self.assertFalse(sol.isValidSudoku(invalid_board))

    def test_bitmask_and_hashset_equivalence(self):
        self.assertEqual(
            is_valid_sudoku_hashset(self.valid_board),
            is_valid_sudoku_bitmask(self.valid_board),
        )

        # Row duplicate
        row_dup = [row[:] for row in self.valid_board]
        row_dup[0][1] = "5"
        self.assertFalse(is_valid_sudoku_hashset(row_dup))
        self.assertFalse(is_valid_sudoku_bitmask(row_dup))

    def test_empty_and_full_board(self):
        empty_board = [["."] * 9 for _ in range(9)]
        self.assertTrue(is_valid_sudoku_bitmask(empty_board))

        # Valid complete board
        complete_valid = [
            ["5", "3", "4", "6", "7", "8", "9", "1", "2"],
            ["6", "7", "2", "1", "9", "5", "3", "4", "8"],
            ["1", "9", "8", "3", "4", "2", "5", "6", "7"],
            ["8", "5", "9", "7", "6", "1", "4", "2", "3"],
            ["4", "2", "6", "8", "5", "3", "7", "9", "1"],
            ["7", "1", "3", "9", "2", "4", "8", "5", "6"],
            ["9", "6", "1", "5", "3", "7", "2", "8", "4"],
            ["2", "8", "7", "4", "1", "9", "6", "3", "5"],
            ["3", "4", "5", "2", "8", "6", "1", "7", "9"],
        ]
        self.assertTrue(is_valid_sudoku_bitmask(complete_valid))

    def test_conflict_locator(self):
        dup_board = [row[:] for row in self.valid_board]
        dup_board[0][0] = "8"
        conflicts = find_sudoku_conflicts(dup_board)
        self.assertTrue(len(conflicts) > 0)
        scopes = {c["scope"] for c in conflicts}
        self.assertIn("column", scopes)
        self.assertIn("box", scopes)

    def test_cell_candidate_generator(self):
        candidates = get_cell_candidates(self.valid_board, 0, 2)
        self.assertEqual(candidates, {"1", "2", "4"})

        # Filled cell returns empty set
        self.assertEqual(get_cell_candidates(self.valid_board, 0, 0), set())

    def test_metrics_collection(self):
        res = validate_sudoku_with_metrics(self.valid_board)
        self.assertTrue(res["is_valid"])
        self.assertGreater(res["filled_cells"], 0)
        self.assertIn("elapsed_us", res)

    def test_validation_errors(self):
        with self.assertRaises(ValueError):
            is_valid_sudoku_bitmask([["."] * 9] * 8)  # Only 8 rows
        with self.assertRaises(ValueError):
            bad_row = [["."] * 8 for _ in range(9)]  # 8 columns
            is_valid_sudoku_bitmask(bad_row)
        with self.assertRaises(ValueError):
            bad_char = [row[:] for row in self.valid_board]
            bad_char[0][0] = "0"  # '0' is invalid
            is_valid_sudoku_bitmask(bad_char)
        with self.assertRaises(ValueError):
            bad_char = [row[:] for row in self.valid_board]
            bad_char[0][0] = "X"
            is_valid_sudoku_bitmask(bad_char)

    def test_visualizer_and_benchmark(self):
        vis = visualize_sudoku_board(self.valid_board)
        self.assertIn("SUDOKU 9x9 BOARD", vis)
        self.assertIn("VALID", vis)

        bench = benchmark_sudoku_algorithms(iterations=10)
        tbl = format_benchmark_table(bench)
        self.assertIn("Bitmask (µs)", tbl)



# ─── 5. Demonstration CLI Runner ──────────────────────────────────────────────


def main() -> None:
    """Demonstration CLI entrypoint for Day 102."""
    board = [
        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]

    print("\n" + "=" * 76)
    print("DAY 102: VALID SUDOKU (LEETCODE 36)")
    print("=" * 76)

    print("\n[1] 9x9 Board Visualization:")
    print(visualize_sudoku_board(board))

    print("\n[2] Cell Candidates Analysis:")
    sample_cells = [(0, 2), (2, 0), (4, 4)]
    for r, c in sample_cells:
        cand = sorted(get_cell_candidates(board, r, c))
        print(f"    Candidates for cell ({r}, {c}): {cand}")

    print("\n[3] Execution Performance Benchmark:")
    bench_results = benchmark_sudoku_algorithms(iterations=1000)
    print(format_benchmark_table(bench_results))
    print("\nDone.")


if __name__ == "__main__":
    main()
