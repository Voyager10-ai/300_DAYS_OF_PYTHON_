import unittest
import sys
import os

# Add root project directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from solutions.day102_valid_sudoku import (
    Solution,
    is_valid_sudoku_hashset,
    is_valid_sudoku_bitmask,
    find_sudoku_conflicts,
    get_cell_candidates,
    validate_sudoku_with_metrics,
)


class TestDay102ValidSudoku(unittest.TestCase):
    """Unit tests for Day 102: Valid Sudoku."""

    def setUp(self):
        self.board = [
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
        self.assertTrue(sol.isValidSudoku(self.board))
        bad = [row[:] for row in self.board]
        bad[0][0] = "8"
        self.assertFalse(sol.isValidSudoku(bad))

    def test_bitmask_hashset(self):
        self.assertEqual(is_valid_sudoku_bitmask(self.board), is_valid_sudoku_hashset(self.board))

    def test_candidates(self):
        cand = get_cell_candidates(self.board, 0, 2)
        self.assertEqual(cand, {"1", "2", "4"})

    def test_conflicts(self):
        bad = [row[:] for row in self.board]
        bad[0][0] = "8"
        cf = find_sudoku_conflicts(bad)
        self.assertTrue(len(cf) > 0)

    def test_metrics(self):
        m = validate_sudoku_with_metrics(self.board)
        self.assertTrue(m["is_valid"])
        self.assertEqual(m["filled_cells"] + m["empty_cells"], 81)


if __name__ == "__main__":
    unittest.main()
