import pygame, sys
from constants import *
from Cell import *
# Class board
# Project 4
# Members: Maria Moncada, Alexis Morales, Grecia Ocando, Carlos Felipe
import pygame
from constants import *
from Cell import Cell


class Board:
    # The class represents an entire Sudoku board.
    # A board object has 81 cell objects
    def __init__(self, width, height, screen, difficulty):
        # Constructor for the Board class
        # Screen is a window from PyGame
        # difficulty is a variable to indicate if the user chose easy, medium, or hard
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.board = [['0' for i in range(9)] for j in range(9)]
        self.cells = [
            [Cell(self.board[i][j], i, j, screen) for j in range(9)]
            for i in range(9)
        ]

    def draw(self):
        # Draws an outline of the Sudoku grid
        # Bold lines to delineate 3x3 boxes
        # Draws every cell on this board
        for i in range(1, 3):
            pygame.draw.line(self.screen, LINE_COLOR, (0, SQUARE_SIZE * i), (WIDTH, SQUARE_SIZE * i), LINE_WIDTH)
        # draw vertical
        for i in range(1, 3):
            pygame.draw.line(self.screen, LINE_COLOR, (SQUARE_SIZE * i, 0), (SQUARE_SIZE * i, HEIGHT), LINE_WIDTH)
        # draw in the square the rows
        for i in range(1, 9):
            pygame.draw.line(self.screen, LINE_COLOR, (0, WIDTH_BOX * i), (WIDTH, WIDTH_BOX * i), LINE_WIDTH_BOX)
        # draw in the square the columns
        for i in range(1, 9):
            pygame.draw.line(self.screen, LINE_COLOR, (HEIGHT_BOX * i, 0), (HEIGHT_BOX * i, HEIGHT), LINE_WIDTH_BOX)

    def select(self, row, col):
        # Marks the cell at (row,col) in the board as the current selected cell
        # Once a cell has been selected
        # The user can edit its value or sketched value
        pygame.draw.rect(self.screen, RED,
                         pygame.Rect(col * CELL_SIZE, row * CELL_SIZE,
                                     CELL_SIZE, CELL_SIZE), LINE_WIDTH)

        num_font = pygame.font.Font(None, NUM_FONT)
        num_surf = num_font.render(self.cells[row][col].cell_value, 0, NUM_COLOR)
        num_rect = num_surf.get_rect(center=(
            col * CELL_SIZE + CELL_SIZE // 2,  # x coor
            row * CELL_SIZE + CELL_SIZE // 2))  # y coor
        self.screen.blit(num_surf, num_rect)
        pass

    def click(self, x, y):
        # If a tuple (x,y) coordinates within the displayed board
        # This function returns a tuple of the (row,col) of the cell which was clicked.
        # Otherwise, the function returns None
        pass

    def clear(self):
        # Clears the value cell
        # Note that the user can only remove the cell values
        # and sketched value that are filled by themselves
        pass

    def sketch(self, value):
        # sets the sketched value of the current selected cell equal to user entered value
        # It will be displayed in the top left corner of the cell using the draw() function
        pass

    def place_number(self, value):
        # Sets the value of the current selected cell equal to user entered value
        # Called when the user presses the Enter Key
        pass

    def reset_to_original(self):
        # Reset all cells in the board to their original values
        # (0 if cleared, otherwise the corresponding digit)
        pass

    def is_full(self):
        # Returns a Boolean value indicating whether the board is full or not
        pass

    def update_board(self):
        # Updates the underlying 2D board with the values in all cells
        pass

    def find_empty(self):
        # Finds an empty cell and returns its row and col as a tuple
        # (x,y)
        pass

    def check_board(self):
        # Check whether the Sudoku board is solved correctly
        pass
