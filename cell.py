# Project 4
# Class Cell
# Members: Maria Moncada, Alexis Morales, Grecia Ocando, Carlos Felipe

try:
    import pygame
except Exception:
    pygame = None

from constants import *


class Cell:
    # This class represents a single cell in the Sudoku board.
    # There are 81 Cells in a Board
    def __init__(self, value, row, col, screen):
        # Constructor for the Cell class
        # store values as strings for consistency with board
        self.cell_value = str(value)
        # default sketched value is '0' unless a nonzero initial value is provided
        self.sketched_value = (
            "0" if str(value) == "0" or str(value) == "-" else str(value)
        )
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

        pygame.draw.rect(
            self.screen,
            BG_COLOR,
            pygame.Rect(
                self.col * CELL_SIZE + 2,
                self.row * CELL_SIZE + 2,
                CELL_SIZE - 4,
                CELL_SIZE - 4,
            ),
            0,
        )

        if self.selected:
            # draw a red rectangle around selected cell
            pygame.draw.rect(
                self.screen,
                RED,
                pygame.Rect(
                    self.col * CELL_SIZE + 2,
                    self.row * CELL_SIZE + 2,
                    CELL_SIZE - 4,
                    CELL_SIZE - 4,
                ),
                LINE_WIDTH,
            )

        num_surf = None
        # draw the value of the cell
        if self.cell_value != "0":
            num_font = pygame.font.Font(None, NUM_FONT)
            num_surf = num_font.render(str(self.cell_value), 0, LINE_COLOR)
        elif self.sketched_value != "0":
            sketch_font = pygame.font.Font(None, int(NUM_FONT * 0.7))
            num_surf = sketch_font.render(str(self.sketched_value), 0, (128, 128, 128))
            num_rect = num_surf.get_rect(
                center=(
                    self.col * CELL_SIZE + CELL_SIZE // 3,
                    self.row * CELL_SIZE + CELL_SIZE // 3,
                )
            )
            self.screen.blit(num_surf, num_rect)

            return

        if num_surf:
            num_rect = num_surf.get_rect(
                center=(
                    self.col * CELL_SIZE + CELL_SIZE // 2,  # x coordinate
                    self.row * CELL_SIZE + CELL_SIZE // 2,  # y coordinate
                )
            )
            self.screen.blit(num_surf, num_rect)
