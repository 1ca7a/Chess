# assets.py
import pygame
from state import PIECES_LIST


class Assets:
    def __init__(self):
        # white
        self.white_king = pygame.transform.scale(pygame.image.load('assets/images/white-king.png'), (80, 80))
        self.white_knight = pygame.transform.scale(pygame.image.load('assets/images/white-knight.png'), (80, 80))
        self.white_bishop = pygame.transform.scale(pygame.image.load('assets/images/white-bishop.png'), (80, 80))
        self.white_queen = pygame.transform.scale(pygame.image.load('assets/images/white-queen.png'), (80, 80))
        self.white_rook = pygame.transform.scale(pygame.image.load('assets/images/white-rook.png'), (80, 80))
        self.white_pawn = pygame.transform.scale(pygame.image.load('assets/images/white-pawn.png'), (80, 80))

        self.white_king_small = pygame.transform.scale(self.white_king, (45, 45))
        self.white_knight_small = pygame.transform.scale(self.white_knight, (45, 45))
        self.white_bishop_small = pygame.transform.scale(self.white_bishop, (45, 45))
        self.white_queen_small = pygame.transform.scale(self.white_queen, (45, 45))
        self.white_rook_small = pygame.transform.scale(self.white_rook, (45, 45))
        self.white_pawn_small = pygame.transform.scale(self.white_pawn, (65, 65))

        # black
        self.black_rook = pygame.transform.scale(pygame.image.load('assets/images/black-rook.png'), (80, 80))
        self.black_knight = pygame.transform.scale(pygame.image.load('assets/images/black-knight.png'), (80, 80))
        self.black_bishop = pygame.transform.scale(pygame.image.load('assets/images/black-bishop.png'), (80, 80))
        self.black_queen = pygame.transform.scale(pygame.image.load('assets/images/black-queen.png'), (80, 80))
        self.black_king = pygame.transform.scale(pygame.image.load('assets/images/black-king.png'), (80, 80))
        self.black_pawn = pygame.transform.scale(pygame.image.load('assets/images/black-pawn.png'), (80, 80))

        self.black_rook_small = pygame.transform.scale(self.black_rook, (45, 45))
        self.black_knight_small = pygame.transform.scale(self.black_knight, (45, 45))
        self.black_bishop_small = pygame.transform.scale(self.black_bishop, (45, 45))
        self.black_queen_small = pygame.transform.scale(self.black_queen, (45, 45))
        self.black_king_small = pygame.transform.scale(self.black_king, (45, 45))
        self.black_pawn_small = pygame.transform.scale(self.black_pawn, (65, 65))

        # ordered by PIECES_LIST indexes
        self.white_images = (self.white_rook, self.white_knight, self.white_bishop,
                             self.white_queen, self.white_king, self.white_pawn)
        self.black_images = (self.black_rook, self.black_knight, self.black_bishop,
                             self.black_queen, self.black_king, self.black_pawn)

        self.small_white_images = (self.white_rook_small, self.white_knight_small, self.white_bishop_small,
                                   self.white_queen_small, self.white_king_small, self.white_pawn_small)
        self.small_black_images = (self.black_rook_small, self.black_knight_small, self.black_bishop_small,
                                   self.black_queen_small, self.black_king_small, self.black_pawn_small)

        self.pieces_list = PIECES_LIST
