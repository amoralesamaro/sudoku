import unittest
from solver import solve


class TestSolver(unittest.TestCase):
    def test_solve_sample(self):
        board = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9],
        ]
        clues = [row[:] for row in board]
        self.assertTrue(solve(board))
        digits = set(range(1, 10))
        for row in board:
            self.assertEqual(set(row), digits)
        for column in zip(*board):
            self.assertEqual(set(column), digits)
        for r in (0, 3, 6):
            for c in (0, 3, 6):
                box = {board[i][j] for i in range(r, r + 3) for j in range(c, c + 3)}
                self.assertEqual(box, digits)
        for r, row in enumerate(clues):
            for c, digit in enumerate(row):
                if digit:
                    self.assertEqual(board[r][c], digit)
        self.assertTrue(solve(board))

    def test_conflicting_givens_are_rejected_without_mutating_input(self):
        for r, c in [(0, 5), (5, 0), (1, 1)]:
            with self.subTest(row=r, col=c):
                board = [[0] * 9 for _ in range(9)]
                board[0][0] = board[r][c] = 4
                before = [row[:] for row in board]
                self.assertFalse(solve(board))
                self.assertEqual(board, before)

    def test_completed_invalid_grid(self):
        self.assertFalse(solve([[1] * 9 for _ in range(9)]))

    def test_invalid_shape_or_values(self):
        self.assertFalse(solve([[0] * 9 for _ in range(8)]))
        for value in (-1, 10, True, "5"):
            board = [[0] * 9 for _ in range(9)]
            board[2][4] = value
            self.assertFalse(solve(board))

    def test_impossible_grid_keeps_the_original_blanks(self):
        board = [[0] * 9 for _ in range(9)]
        board[0] = list(range(1, 9)) + [0]
        board[1][8] = 9
        before = [row[:] for row in board]
        self.assertFalse(solve(board))
        self.assertEqual(board, before)


if __name__ == "__main__":
    unittest.main()
