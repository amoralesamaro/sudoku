# SudokuGenerator
# Project 4
# Members: Maria Moncada, Alexis Morales, Grecia Ocando, Carlos Felipe
import pygame
from Constants import *


class SudokuGenerator:
    # This class generates a Sudoku - the puzzle as well as the solution
    def __init__(self, row_length, removed_cells):
        self.row_length = row_length
        self.removed_cells = removed_cells
        # Constructor for the SudokuGenerator class
        # For the purposes of this project
        # row_length is always 9
        # removed_cells could vary depending on the difficulty level chosen

    def get_board(self):
        # Returns a 2D python list of numbers
        # which represents the board
        pass

    def print_board(self):
        # Displays the board to the console
        # This is no strictly required, but it may be useful for debugging purposes
        pass

    def valid_in_row(self, row, num):
        # Returns a Boolean value
        # Determines if num is contained in the given row of the board
        pass

    def valid_in_col(self, col, num):
        # Returns a Boolean value
        # Determines if num is contained in the given column of the board
        pass

    def valid_in_box(self, row_start, col_start, num):
        # Returns a Boolean value
        # Determines if num is contained in the 3x3 box from
        # (row_start, col_start) to (row_start + 2 , col_start + 2)
        pass

    def is_valid(self, row, col, num):
        # Returns if it is valid to enter num at (row,col) in the board
        # This is done by checking the appropriate row, column, and box
        pass

    def fill_box(self, row_start, col_start):
        # Randomly fills in values in the 3x3 box from
        # (row_start, col_start) to (row_start + 2, col_start + 2)
        # Uses unused_in_box to ensure no value occurs in the box more than once.
        pass

    def fill_diagonal(self):
        # Fills the three boxes along the main diagonal of the board
        # This is the first major step in generating a Sudoku
        # picture 1 Sudoku Generation for explanation
        pass

    def fill_remaining(self, row, col):
        # This method is provided for students
        # It is the second major step in generating the Sudoku
        # This will return a completely filled board (Sudoku solution)
        pass

    def fill_values(self):
        # This method is provided for students
        # It constructs a solution by calling
        # fill_diagonal and fill_remaining
        pass

    def remove_cells(self):
        # This method removes the appropriate number of cells from the board
        # It does so by randomly generating (row,col) coordinates of the board
        # and setting the value to 0
        pass


def generate_sudoku(size, removed):
    # Given size and removed, this function generates and returns a size-by-size sudoku board.
    # The board has cleared removed number of cells
    # This function should just call the constructor
    # and appropriates methods from the SudokuGenerator class
    pass
