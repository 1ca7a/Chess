# ui.py
import pygame
from settings import RESIGN_RECT, REMATCH_RECT


def draw_buttons(screen, font):
    pygame.draw.rect(screen, 'darkred', RESIGN_RECT)
    pygame.draw.rect(screen, 'black', RESIGN_RECT, 2)
    screen.blit(font.render("Resign", True, 'white'),
                (RESIGN_RECT.x + 5, RESIGN_RECT.y + 10))

    pygame.draw.rect(screen, 'darkgreen', REMATCH_RECT)
    pygame.draw.rect(screen, 'black', REMATCH_RECT, 2)
    screen.blit(font.render("Rematch", True, 'white'),
                (REMATCH_RECT.x + 2, REMATCH_RECT.y + 10))


def hit_resign(pos):
    return RESIGN_RECT.collidepoint(pos)


def hit_rematch(pos):
    return REMATCH_RECT.collidepoint(pos)
