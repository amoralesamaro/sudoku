# Project 4
# Main file
# Members: Maria Moncada, Alexis Morales, Grecia Ocando, Carlos Felipe
import pygame, sys
from Constants import *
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
    title_surface = start_title_font.render('Welcome to Sudoku', 0, LINE_COLOR)
    title_rectangle = title_surface.get_rect(
        center=(WIDTH // 2, HEIGHT // 2 - 150))
    screen.blit(title_surface, title_rectangle)


def main():
    pygame.init()
    pygame.display.set_caption('Sudoku')
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    draw_game_start(screen) # Call function to draw the start screen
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
