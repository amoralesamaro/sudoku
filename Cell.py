import pygame, sys
from constants import *
# Project 4
# Class Cell
# Members: Maria Moncada, Alexis Morales, Grecia Ocando, Carlos Felipe

class Cell:
    # This class represents a single cell in the Sudoku board.
    # There are 81 Cells in a Board
    def __init__(self, value, row, col, screen):
        # Constructor for the Cell class
        self.cell_value = value
        self.sketched_value = value
        self.row = row
        self.col = col
        self.screen = screen
        self.selected = False

    def set_cell_value(self, value):
        # Setter for this cell's value
        self.cell_value = value

    def set_checked_value(self, value):
        # Setter for this cell's sketched value
        self.sketched_value = value

    def draw(self):
        # Draw this cell , along with the value inside it.
        # If this cell has a nonzero value, that value is displayed
        # Otherwise, no value is displayed in the cell
        # the cell is outlined red if it is currently selected.
        pass
