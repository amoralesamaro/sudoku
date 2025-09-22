# Class board
# Project 4
# Members: Maria Moncada, Alexis Morales, Grecia Ocando, Carlos Felipe
try:
    import pygame
except Exception:
    pygame = None

from constants import *
from cell import Cell


class Board:
    # The class represents an entire Sudoku board.
    # A board object has 81 cell objects
    def __init__(self, width, height, screen, difficulty=None):  # difficulty
        # Constructor for the Board class
        # Screen is a window from PyGame
        # difficulty is a variable to indicate if the user chose easy, medium, or hard
        self.width = width
        self.height = height
        self.screen = screen
        # store difficulty (not required for core logic, but useful later)
        self.difficulty = difficulty
        # self.difficulty = difficulty
        # underlying board stores strings for compatibility with Cell
        self.board = [["0" for i in range(9)] for j in range(9)]
        # original holds which cells are givens (not editable)
        self.original = [[False for _ in range(9)] for _ in range(9)]
        self.cells = [
            [Cell(self.board[i][j], i, j, screen) for j in range(9)] for i in range(9)
        ]

    def draw(self):
        # Draws an outline of the Sudoku grid
        # Bold lines to delineate 3x3 boxes
        # Draws every cell on this board
        # draw the bold lines for 3x3 boxes
        for i in range(1, 3):
            pygame.draw.line(
                self.screen,
                LINE_COLOR,
                (0, SQUARE_SIZE // 3 * i),
                (WIDTH, SQUARE_SIZE // 3 * i),
                LINE_WIDTH,
            )
        # draw vertical
        for i in range(1, 3):
            pygame.draw.line(
                self.screen,
                LINE_COLOR,
                (SQUARE_SIZE // 3 * i, 0),
                (SQUARE_SIZE // 3 * i, HEIGHT),
                LINE_WIDTH,
            )
        # draw in the square the rows
        # draw the thinner grid lines for each cell row
        for i in range(1, BOARD_ROWS):
            pygame.draw.line(
                self.screen,
                LINE_COLOR,
                (0, i * WIDTH_BOX),
                (WIDTH, i * WIDTH_BOX),
                LINE_WIDTH_BOX,
            )
        # draw in the square the columns
        # draw the thinner grid lines for each cell column
        for i in range(1, BOARD_COLS):
            pygame.draw.line(
                self.screen,
                LINE_COLOR,
                (i * HEIGHT_BOX, 0),
                (i * HEIGHT_BOX, HEIGHT),
                LINE_WIDTH_BOX,
            )

        for row in self.cells:
            for cell in row:
                cell.draw()

    def select(self, row, col):
        # Marks the cell at (row,col) in the board as the current selected cell
        # Once a cell has been selected
        # The user can edit its value or sketched value
        cell = self.find_selected_cell()
        if cell:
            cell.selected = False
            cell.set_checked_value("0")
            cell.draw()

        self.cells[row][col].selected = True
        self.cells[row][col].draw()

    def click(self, x, y):
        # If a tuple (x,y) coordinates within the displayed board

        # This function returns a tuple of the (row,col) of the cell which was clicked.
        row = y // CELL_SIZE
        col = x // CELL_SIZE
        if 0 <= row < 9 and 0 <= col < 9:
            return row, col
        else:
            # Otherwise, the function returns None
            return None

    def clear(self):
        # Clears the value cell
        # Note that the user can only remove the cell values
        # and sketched value that are filled by themselves
        cell = self.find_selected_cell()
        if cell:
            # don't clear givens
            if self.original[cell.row][cell.col]:
                return
            cell.set_cell_value("0")
            cell.set_checked_value("0")
            cell.draw()

    def sketch(self, value):
        # sets the sketched value of the current selected cell equal to user entered value
        # It will be displayed in the top left corner of the cell using the draw() function
        cell = self.find_selected_cell()
        if cell:
            # don't sketch on givens
            if self.original[cell.row][cell.col]:
                return
            cell.set_checked_value(str(value))
            cell.draw()

    def place_number(self, value):
        # Sets the value of the current selected cell equal to user entered value
        # Called when the user presses the Enter Key
        cell = self.find_selected_cell()
        if cell:
            # don't change givens
            if self.original[cell.row][cell.col]:
                return
            # if there's a sketched value, commit it; otherwise place the provided value
            cell.set_cell_value(str(value))
            cell.selected = False
            cell.draw()

    def reset_to_original(self):
        # Reset all cells in the board to their original values
        # (0 if cleared, otherwise the corresponding digit)
        for row in range(9):
            for col in range(9):
                if self.original[row][col]:
                    # restore given
                    self.cells[row][col].set_cell_value(self.board[row][col])
                    self.cells[row][col].set_checked_value("0")
                else:
                    # clear user-entered
                    self.cells[row][col].set_cell_value("0")
                    self.cells[row][col].set_checked_value("0")
                self.cells[row][col].draw()

    def is_full(self):
        # Returns a Boolean value indicating whether the board is full or not
        for row in range(9):
            for col in range(9):
                if self.cells[row][col].cell_value == "0":
                    return False

        return True

    def update_board(self):
        # Updates the underlying 2D board with the values in all cells
        for row in range(9):
            for col in range(9):
                # store values as strings to match other code
                self.board[row][col] = str(self.cells[row][col].cell_value)

    def find_empty(self):
        # Finds an empty cell and returns its row and col as a tuple
        # (x,y)
        for row in range(9):
            for col in range(9):
                if self.cells[row][col].cell_value == "0":
                    return row, col
        return None

    def check_board(self):
        # Check whether the Sudoku board is solved correctly
        for row in range(9):
            for col in range(9):
                if not self.is_valid(row, col):
                    return False
        return True

    def is_valid(self, row, col):
        # check if the current cell value is valid within its row, col and box
        return (
            self.is_valid_row(row)
            and self.is_valid_col(col)
            and self.is_valid_box(row, col)
        )

    def is_valid_row(self, row):
        # check if the current row is valid
        values_set = set()
        for col in range(9):
            value = self.cells[row][col].cell_value
            # only consider non-empty cells
            if value != "0":
                if value in values_set:
                    return False
                values_set.add(value)

        return True

    def is_valid_col(self, col):
        # checked if the corrent column is valid
        values = set()
        for row in range(9):
            value = self.cells[row][col].cell_value
            if value != "0":
                if value in values:
                    return False
                values.add(value)

        return True

    def is_valid_box(self, row, col):
        # checked if the current 3x3 box is valid
        values = set()
        box_row = row // 3 * 3
        box_col = col // 3 * 3
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
                value = self.cells[i][j].cell_value
                if value != "0":
                    if value in values:
                        return False
                    values.add(value)

        return True

    def find_selected_cell(self):
        for row in self.cells:
            for cell in row:
                if cell.selected:
                    return cell

        return None

    def move_selection(self, dr, dc):
        """Move current selection by dr,dc (delta row, delta col).
        Wraps within 0..8 and selects the new cell. If no cell selected, selects (0,0).
        """
        sel = self.find_selected_cell()
        if sel:
            r, c = sel.row, sel.col
        else:
            r, c = 0, 0

        nr = (r + dr) % 9
        nc = (c + dc) % 9
        # deselect previous
        if sel:
            sel.selected = False
            sel.draw()
        # select new
        self.cells[nr][nc].selected = True
        self.cells[nr][nc].draw()

    def get_selected_value(self):
        cell = self.find_selected_cell()

        # returns cell's value from selected cell
        if cell:
            return cell.cell_value if cell.cell_value != "0" else cell.sketched_value
        else:
            return None

    def set_cell_value(self, x, y, value):
        # set a cell and mark as original (given)
        self.cells[x][y].set_cell_value(value)
        # mark given if non-zero
        if value != "0":
            self.original[x][y] = True
        else:
            self.original[x][y] = False
