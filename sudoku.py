# Project 4
# Main file
# Members: Maria Moncada, Alexis Morales, Grecia Ocando, Carlos Felipe
import sys
import board
from solver import solve as backtrack_solve


try:
    import pygame

    PYGAME_AVAILABLE = True
except Exception:
    pygame = None
    PYGAME_AVAILABLE = False

from constants import *
from board import Board
from sudoku_generator import *


def _board_to_ints(board_obj):
    """Return a 9x9 list of ints from Board.cells ('0' -> 0)."""
    grid = []
    for r in range(9):
        row = []
        for c in range(9):
            v = board_obj.cells[r][c].cell_value
            row.append(int(v) if v != "0" else 0)
        grid.append(row)
    return grid


def _fill_from_ints(board_obj, grid):
    """Write a 9x9 int grid back into Board as strings, then redraw."""
    for r in range(9):
        for c in range(9):
            board_obj.cells[r][c].set_cell_value(str(grid[r][c]))
            board_obj.cells[r][c].set_checked_value("0")
    board_obj.update_board()
    board_obj.draw()


def draw_game_start(screen):
    # Initialize the game
    # Welcome message
    # Select the game mode
    # Easy, Medium, Hard
    start_title_font = pygame.font.Font(None, 65)
    # Image background
    screen.fill(BG_COLOR)
    # Initialize and draw the title of the game
    # Welcome to Sudoku
    title_surface = start_title_font.render("Welcome to Sudoku", 0, LINE_COLOR)
    title_rectangle = title_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 100))
    screen.blit(title_surface, title_rectangle)
    # Select Game Mode:
    game_title_font = pygame.font.Font(None, 55)
    title_surface = game_title_font.render("Select Game Mode:", 0, LINE_COLOR)
    title_rectangle = title_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))
    screen.blit(title_surface, title_rectangle)
    # Initialize buttons
    # Initialize text first
    # new text font for the three choices (Easy, Medium, Hard)
    text_font = pygame.font.Font(None, 45)
    easy_text = text_font.render("EASY", 0, WHITE_COLOR)
    medium_text = text_font.render("MEDIUM", 0, WHITE_COLOR)
    hard_text = text_font.render("HARD", 0, WHITE_COLOR)
    # Surface of the three options
    # Easy
    easy_surface = pygame.Surface(
        (easy_text.get_size()[0] + 20, easy_text.get_size()[1] + 20)
    )
    easy_surface.fill(ORANGE_COLOR)
    easy_surface.blit(easy_text, (10, 10))
    # Medium
    medium_surface = pygame.Surface(
        (medium_text.get_size()[0] + 20, medium_text.get_size()[1] + 20)
    )
    medium_surface.fill(ORANGE_COLOR)
    medium_surface.blit(medium_text, (10, 10))
    # Hard
    hard_surface = pygame.Surface(
        (hard_text.get_size()[0] + 20, hard_text.get_size()[1] + 20)
    )
    hard_surface.fill(ORANGE_COLOR)
    hard_surface.blit(hard_text, (10, 10))
    # Initialize button background color and text
    # Draw buttons
    easy_rectangle = easy_text.get_rect(center=(WIDTH // 2 - 140, HEIGHT // 2 + 170))
    screen.blit(easy_surface, easy_rectangle)
    medium_rectangle = medium_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 170))
    screen.blit(medium_surface, medium_rectangle)
    hard_rectangle = hard_text.get_rect(center=(WIDTH // 2 + 140, HEIGHT // 2 + 170))
    screen.blit(hard_surface, hard_rectangle)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if easy_rectangle.collidepoint(event.pos):
                    return 30
                if medium_rectangle.collidepoint(event.pos):
                    return 40
                if hard_rectangle.collidepoint(event.pos):
                    return 50
                    # checks if the mouse is on the easy button
                    # if the mouse is on the easy button, return to the main
        pygame.display.update()


def draw_game_over(screen, winner):
    game_over_font = pygame.font.Font(None, 75)
    screen.fill(BG_COLOR)
    text_font = pygame.font.Font(None, 75)
    if winner:
        text = "Game Won!"
        exit_text = text_font.render("EXIT", 0, WHITE_COLOR)
        exit_text_rectangle = exit_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 150))
        exit_surface = pygame.Surface(
            (exit_text.get_size()[0] + 20, exit_text.get_size()[1] + 20)
        )
        exit_surface.fill(ORANGE_COLOR)
        exit_surface.blit(exit_text, (10, 10))
        screen.blit(exit_surface, exit_text_rectangle)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # <- handle window X click
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if exit_text_rectangle.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()

        pygame.display.update()

    else:
        text = "Game Over :("
        restart_text = text_font.render("RESTART", 0, WHITE_COLOR)
        restart_text_rectangle = restart_text.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 + 150)
        )
        restart_surface = pygame.Surface(
            (restart_text.get_size()[0] + 20, restart_text.get_size()[1] + 20)
        )
        restart_surface.fill(ORANGE_COLOR)
        restart_surface.blit(restart_text, (10, 10))
        screen.blit(restart_surface, restart_text_rectangle)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # <- handle window X click
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if restart_text_rectangle.collidepoint(event.pos):
                    main()

        pygame.display.update()

    game_over_text = game_over_font.render(text, 0, LINE_COLOR)
    game_over_rectangle = game_over_text.get_rect(
        center=(WIDTH // 2, HEIGHT // 2 - 100)
    )
    screen.blit(game_over_text, game_over_rectangle)


def main():
    game_over = False
    winner = False
    if not PYGAME_AVAILABLE:
        print(
            "pygame is not installed in the current environment. Run 'make install' and try again."
        )
        sys.exit(1)

    pygame.init()
    pygame.display.set_caption("Sudoku")
    screen = pygame.display.set_mode((WIDTH, SCREEN_HEIGHT))

    # get a difficulty level chosen by the user
    removed_cells = draw_game_start(screen)

    screen.fill(BG_COLOR)
    button_font = pygame.font.Font(None, 40)
    # Reset:
    reset_surface = button_font.render("RESET", 0, WHITE_COLOR)
    reset_border = pygame.Surface(
        (reset_surface.get_size()[0] + 20, reset_surface.get_size()[1] + 10)
    )
    reset_border.fill(ORANGE_COLOR)
    reset_border.blit(reset_surface, (10, 10))
    reset_rectangle = reset_surface.get_rect(
        center=(WIDTH // 2 - 150, SCREEN_HEIGHT - 60)
    )
    screen.blit(reset_border, reset_rectangle)
    # Restart
    restart_surface = button_font.render("RESTART", 0, WHITE_COLOR)
    restart_border = pygame.Surface(
        (restart_surface.get_size()[0] + 20, restart_surface.get_size()[1] + 10)
    )
    restart_border.fill(ORANGE_COLOR)
    restart_border.blit(restart_surface, (10, 10))
    restart_rectangle = restart_surface.get_rect(
        center=(WIDTH // 2, SCREEN_HEIGHT - 60)
    )
    screen.blit(restart_border, restart_rectangle)
    # Exit
    exit_surface = button_font.render("EXIT", 0, WHITE_COLOR)
    exit_border = pygame.Surface(
        (exit_surface.get_size()[0] + 20, exit_surface.get_size()[1] + 10)
    )
    exit_border.fill(ORANGE_COLOR)
    exit_border.blit(exit_surface, (10, 10))
    exit_rectangle = exit_surface.get_rect(
        center=(WIDTH // 2 + 140, SCREEN_HEIGHT - 60)
    )
    screen.blit(exit_border, exit_rectangle)
    board = Board(WIDTH, SCREEN_HEIGHT, screen, difficulty=removed_cells)

    # create a sudoku object using the user-chosen difficulty
    game = generate_sudoku(9, removed_cells)

    # populate board with generated puzzle; generator returns ints with 0 for empties
    for i, row in enumerate(game):
        for j, item in enumerate(row):
            # send i,j and item to board (store as string)
            board.set_cell_value(i, j, str(item))
            # store underlying board value string for reset/validation
            board.board[i][j] = str(item)

    # initial draw
    board.draw()

    # during_game(screen)

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if not game_over:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = event.pos
                    # check if the function is not None
                    coordinates = board.click(x, y)
                    if coordinates:
                        row, col = coordinates
                        board.select(row, col)
                    if reset_rectangle.collidepoint(event.pos):
                        board.reset_to_original()
                    if restart_rectangle.collidepoint(event.pos):
                        main()
                    if exit_rectangle.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()
                if event.type == pygame.KEYDOWN:
                    # arrow keys to move selection
                    if event.key == pygame.K_LEFT:
                        board.move_selection(0, -1)
                    elif event.key == pygame.K_RIGHT:
                        board.move_selection(0, 1)
                    elif event.key == pygame.K_UP:
                        board.move_selection(-1, 0)
                    elif event.key == pygame.K_DOWN:
                        board.move_selection(1, 0)
                    # Enter / numpad enter -> commit sketched value
                    elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                        value_to_place = board.get_selected_value()
                        if value_to_place:
                            board.place_number(value_to_place)
                    # delete/backspace clears user entry
                    elif (
                        event.key == pygame.K_DELETE or event.key == pygame.K_BACKSPACE
                    ):
                        board.clear()
                    # number keys (include keypad variants)
                    elif event.key in (pygame.K_1, pygame.K_KP1):
                        board.sketch(1)
                    elif event.key in (pygame.K_2, pygame.K_KP2):
                        board.sketch(2)
                    elif event.key in (pygame.K_3, pygame.K_KP3):
                        board.sketch(3)
                    elif event.key in (pygame.K_4, pygame.K_KP4):
                        board.sketch(4)
                    elif event.key in (pygame.K_5, pygame.K_KP5):
                        board.sketch(5)
                    elif event.key in (pygame.K_6, pygame.K_KP6):
                        board.sketch(6)
                    elif event.key in (pygame.K_7, pygame.K_KP7):
                        board.sketch(7)
                    elif event.key in (pygame.K_8, pygame.K_KP8):
                        board.sketch(8)
                    elif event.key in (pygame.K_9, pygame.K_KP9):
                        board.sketch(9)
                        # --- Debug keys (not part of project requirements) ---
                    elif event.key == pygame.K_s:
                        # Auto-solve: fill the board using backtracking
                        grid = [
                            [
                                int(cell.cell_value) if cell.cell_value != "0" else 0
                                for cell in row
                            ]
                            for row in board.cells
                        ]
                        if backtrack_solve(grid):
                            for r in range(9):
                                for c in range(9):
                                    board.cells[r][c].set_cell_value(str(grid[r][c]))
                                    board.cells[r][c].set_checked_value("0")
                            board.update_board()
                            board.draw()

                    elif event.key == pygame.K_l:
                        # Force immediate loss: fill all empty user cells with 9
                        for r in range(9):
                            for c in range(9):
                                if not board.original[r][c]:  # only user-editable cells
                                    board.cells[r][c].set_cell_value("9")
                                    board.cells[r][c].set_checked_value("0")
                        board.update_board()
                        board.draw()

                # Check if board is full == Game over
                if board.is_full():
                    game_over = True
                    # Check if there's a winner
                    if board.check_board():
                        winner = True
            else:
                screen.fill(BG_COLOR)
                board.draw()
                # during_game(screen)
                draw_game_over(screen, winner)

        pygame.display.update()


if __name__ == "__main__":
    main()
