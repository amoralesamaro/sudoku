# Project 4
# Main file
# Members: Maria Moncada, Alexis Morales, Grecia Ocando, Carlos Felipe
import pygame, sys

from constants import *
from board import Board
from sudoku_generator import *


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
        text = f"Game Won!"
        exit_text = text_font.render("EXIT", 0, WHITE_COLOR)
        exit_text_rectangle = exit_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 150))
        exit_surface = pygame.Surface(
            (exit_text.get_size()[0] + 20, exit_text.get_size()[1] + 20)
        )
        exit_surface.fill(ORANGE_COLOR)
        exit_surface.blit(exit_text, (10, 10))
        screen.blit(exit_surface, exit_text_rectangle)
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                if exit_text_rectangle.collidepoint(event.pos):
                    sys.exit()
        pygame.display.update()
    else:
        text = f"Game Over :("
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
            if event.type == pygame.MOUSEBUTTONDOWN:
                if restart_text_rectangle.collidepoint(event.pos):
                    main()
        pygame.display.update()
    game_over_text = game_over_font.render(text, 0, LINE_COLOR)
    game_over_rectangle = game_over_text.get_rect(
        center=(WIDTH // 2, HEIGHT // 2 - 100)
    )
    screen.blit(game_over_text, game_over_rectangle)


def during_game(screen):
    # Creation of the three options during the game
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

    '''while True:
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                if reset_rectangle.collidepoint(event.pos):
                    Board.reset_to_original()
                if restart_rectangle.collidepoint(event.pos):
                    main()
                if exit_rectangle.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()
        pygame.display.update()'''


def main():
    game_over = False
    winner = False
    pygame.init()
    pygame.display.set_caption("Sudoku")
    screen = pygame.display.set_mode((WIDTH, SCREEN_HEIGHT))

    # get a difficulty level chosen by the user
    removed_cells = draw_game_start(screen)

    screen.fill(BG_COLOR)
    board = Board(WIDTH, SCREEN_HEIGHT, screen)

    # create a sudoku object
    game = generate_sudoku(9, removed_cells)

    for i, row in enumerate(game):
        for j, item in enumerate(row):
            if item != "0":
                # send i,j and item to board
                board.set_cell_value(i, j, str(item))

    # set the generated values to the Board object
    board.draw()

    during_game(screen)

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
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1:
                        board.sketch(1)
                    elif event.key == pygame.K_2:
                        board.sketch(2)
                    elif event.key == pygame.K_3:
                        board.sketch(3)
                    elif event.key == pygame.K_4:
                        board.sketch(4)
                    elif event.key == pygame.K_5:
                        board.sketch(5)
                    elif event.key == pygame.K_6:
                        board.sketch(6)
                    elif event.key == pygame.K_7:
                        board.sketch(7)
                    elif event.key == pygame.K_8:
                        board.sketch(8)
                    elif event.key == pygame.K_9:
                        board.sketch(9)
                    elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                        value_to_place = board.get_selected_value()
                        if value_to_place:
                            board.place_number(value_to_place)
                    elif (
                            event.key == pygame.K_DELETE or event.key == pygame.K_BACKSPACE
                    ):
                        board.clear()

                # Check if board is full == Game over
                if board.is_full():
                    game_over = True
                    # Check if there's a winner
                    if board.check_board():
                        winner = True
            else:
                screen.fill(BG_COLOR)
                board.draw()
                during_game(screen)
                draw_game_over(screen, winner)

        pygame.display.update()


if __name__ == "__main__":
    main()
