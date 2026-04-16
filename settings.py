# settings.py
import pygame

WIDTH, HEIGHT = 1000, 900
BOARD_SIZE = 800
SQUARE_SIZE = 100

FPS = 144

# fonts (init се прави в main.py; тук само имена/размери)
FONT_NAME = "freesansbold.ttf"
FONT_SIZE = 20
BIG_FONT_SIZE = 50

# Buttons rects (bottom-right rectangle)
RESIGN_RECT = pygame.Rect(810, 810, 80, 40)
REMATCH_RECT = pygame.Rect(900, 810, 80, 40)
