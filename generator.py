"""Sudoku generator: create full board and remove cells to make a puzzle.

Simple approach:
- Start with empty board
- Fill diagonal 3x3 boxes with random permutations
- Use backtracking solver to complete
- Remove cells according to difficulty

This is not guaranteed to create puzzles with unique solutions for all difficulty settings, but it's fine for a student project.
"""

import random
from typing import List
from solver import solve, valid

Board = List[List[int]]


def empty_board() -> Board:
    return [[0 for _ in range(9)] for _ in range(9)]


def fill_diagonal(board: Board) -> None:
    for k in range(0, 9, 3):
        nums = list(range(1, 10))
        random.shuffle(nums)
        for i in range(3):
            for j in range(3):
                board[k + i][k + j] = nums.pop()


def copy_board(board: Board) -> Board:
    return [row[:] for row in board]


def generate(difficulty: str = "easy") -> Board:
    board = empty_board()
    fill_diagonal(board)
    # solve to get a completed board
    solve(board)
    full = copy_board(board)

    # determine removals
    if difficulty == "easy":
        removals = 35
    elif difficulty == "medium":
        removals = 45
    elif difficulty == "hard":
        removals = 55
    else:
        removals = 45

    attempts = 0
    while removals > 0 and attempts < 5000:
        r = random.randrange(9)
        c = random.randrange(9)
        if board[r][c] == 0:
            attempts += 1
            continue
        backup = board[r][c]
        board[r][c] = 0
        # For student project simplicity, we won't check uniqueness strictly.
        removals -= 1
        attempts += 1

    return board


if __name__ == "__main__":
    from pprint import pprint

    print("Generating puzzle...")
    p = generate("medium")
    pprint(p)
