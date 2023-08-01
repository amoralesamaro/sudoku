# Project 4
# Main file
# Members: Maria Moncada, Alexis Morales, Grecia Ocando, Carlos Felipe
import pygame, sys
from Constants import *
from Board import Board


def main():
    pygame.init()
    pygame.display.set_caption('Sudoku')
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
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
