"""Sudoku solver: backtracking implementation.

Provides:
- solve(board): returns True if solved in-place
- find_empty(board): returns (r,c) or None
- valid(board, r, c, num): checks if placing num at r,c is valid

Board representation: 9x9 list of lists with 0 = empty
"""

from typing import List, Optional, Tuple

Board = List[List[int]]


def find_empty(board: Board) -> Optional[Tuple[int, int]]:
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def valid(board: Board, r: int, c: int, num: int) -> bool:
    # row
    if any(board[r][j] == num for j in range(9)):
        return False
    # col
    if any(board[i][c] == num for i in range(9)):
        return False
    # box
    br, bc = (r // 3) * 3, (c // 3) * 3
    for i in range(br, br + 3):
        for j in range(bc, bc + 3):
            if board[i][j] == num:
                return False
    return True


def solve(board: Board) -> bool:
    """Solve board in-place using backtracking. Returns True when solved."""
    spot = find_empty(board)
    if not spot:
        return True
    r, c = spot
    for num in range(1, 10):
        if valid(board, r, c, num):
            board[r][c] = num
            if solve(board):
                return True
            board[r][c] = 0
    return False


if __name__ == "__main__":
    sample = [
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
    print("Solving sample...")
    solve(sample)
    for row in sample:
        print(row)
