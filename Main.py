# Project 4
# Main file
# Members: Maria Moncada, Alexis Morales, Grecia Ocando, Carlos Felipe
import pygame, sys
from constants import *
from Board import Board


def draw_game_start(screen):
    # Initialize the game
    # Welcome message
    # Select the game mode
    # Easy, Medium, Hard
    start_title_font = pygame.font.Font(None, 100)
    button_font = pygame.font.Font(None, 70)
    # Image background
    screen.fill(BG_COLOR)
    # Initialize and draw the title of the game
    # Welcome to Sudoku
    title_surface = start_title_font.render('Welcome to Sudoku', 0, LINE_COLOR)
    title_rectangle = title_surface.get_rect(
        center=(WIDTH // 2, HEIGHT // 2 - 250))
    screen.blit(title_surface, title_rectangle)
    # Select Game Mode:
    game_title_font = pygame.font.Font(None, 80)
    title_surface = game_title_font.render('Select Game Mode:', 0, LINE_COLOR)
    title_rectangle = title_surface.get_rect(
        center=(WIDTH // 2, HEIGHT - 450))
    screen.blit(title_surface, title_rectangle)

    # Initialize buttons
    # Initialize text first
    # new text font for the three choices (Easy, Medium, Hard)
    text_font = pygame.font.Font(None, 65)
    easy_text = text_font.render('Easy', 0, WHITE_COLOR)
    medium_text = text_font.render('Medium', 0, WHITE_COLOR)
    hard_text = text_font.render('Hard', 0, WHITE_COLOR)
    # Surface of the three options
    # Easy
    easy_surface = pygame.Surface((easy_text.get_size()[0] + 20, easy_text.get_size()[1] + 20))
    easy_surface.fill(ORANGE_COLOR)
    easy_surface.blit(easy_text, (10, 10))
    # Medium
    medium_surface = pygame.Surface((medium_text.get_size()[0] + 20, medium_text.get_size()[1] + 20))
    medium_surface.fill(ORANGE_COLOR)
    medium_surface.blit(medium_text, (10, 10))
    # Hard
    hard_surface = pygame.Surface((hard_text.get_size()[0] + 20, hard_text.get_size()[1] + 20))
    hard_surface.fill(ORANGE_COLOR)
    hard_surface.blit(hard_text, (10,10))
    # Initialize button background color and text
    # Draw buttons
    easy_rectangle = easy_text.get_rect(
        center=(WIDTH // 2 - 250, HEIGHT // 2 + 250))
    screen.blit(easy_surface, easy_rectangle)
    medium_rectangle = medium_text.get_rect(
        center=(WIDTH // 2, HEIGHT // 2 + 250))
    screen.blit(medium_surface, medium_rectangle)
    hard_rectangle = hard_text.get_rect(
        center=(WIDTH // 2 + 250, HEIGHT // 2 + 250))
    screen.blit(hard_surface, hard_rectangle)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if easy_rectangle.collidepoint(event.pos) or medium_rectangle.collidepoint(event.pos) or \
                        hard_rectangle.collidepoint(event.pos):
                    # checks if the mouse is on the easy button
                    # if the mouse is on the easy button, return to the main
                    return
        pygame.display.update()


def main():
    pygame.init()
    pygame.display.set_caption('Sudoku')
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    draw_game_start(screen)  # Call function to draw the start screen
    screen.fill(BG_COLOR)
    board = Board(WIDTH, HEIGHT, screen)
    board.draw()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        pygame.display.update()


if __name__ == '__main__':
    main()
