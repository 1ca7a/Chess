# draw.py
import pygame
from settings import WIDTH, HEIGHT
from state import PIECES_LIST


def draw_board(screen, font, state):
    # squares (white at bottom)
    for y in range(8):
        for x in range(8):
            rect = pygame.Rect(x * 100, (7 - y) * 100, 100, 100)
            if (x + y) % 2 == 0:
                pygame.draw.rect(screen, 'dark gray', rect)
            else:
                pygame.draw.rect(screen, 'white', rect)

    # grid lines
    for j in range(9):
        pygame.draw.line(screen, 'black', (0, j * 100), (800, j * 100), 2)
        pygame.draw.line(screen, 'black', (j * 100, 0), (j * 100, 800), 2)

    # panels
    pygame.draw.rect(screen, 'gray', [0, 800, WIDTH, 100])
    pygame.draw.rect(screen, 'black', [0, 800, WIDTH, 100], 5)
    pygame.draw.rect(screen, 'black', [800, 0, 200, HEIGHT], 5)

    status_text = ('White: select a piece to Move!', 'White: select a location to move to.',
                   'Black: select a piece to Move!', 'Black: select a location to move to.')
    text_to_show = state.winner_text if (state.game_over and state.winner_text) else status_text[state.turn_step]
    screen.blit(font.render(text_to_show, True, 'black'), (20, 820))


def draw_pieces(screen, state, assets):
    # white
    for i in range(len(state.white_pieces)):
        index = assets.pieces_list.index(state.white_pieces[i])
        x, y = state.white_locations[i]
        screen_y = (7 - y) * 100
        if state.white_pieces[i] == 'pawn':
            screen.blit(assets.white_pawn, (x * 100 + 10, screen_y + 20))
        else:
            screen.blit(assets.white_images[index], (x * 100 + 10, screen_y + 10))
        if state.turn_step < 2 and state.selection == i:
            pygame.draw.rect(screen, 'green', (x * 100 + 1, screen_y + 1, 100, 100), 2)

    # black
    for i in range(len(state.black_pieces)):
        index = assets.pieces_list.index(state.black_pieces[i])
        x, y = state.black_locations[i]
        screen_y = (7 - y) * 100
        if state.black_pieces[i] == 'pawn':
            screen.blit(assets.black_pawn, (x * 100 + 10, screen_y + 20))
        else:
            screen.blit(assets.black_images[index], (x * 100 + 10, screen_y + 10))
        if state.turn_step >= 2 and state.selection == i:
            pygame.draw.rect(screen, 'green', (x * 100 + 1, screen_y + 1, 100, 100), 2)


def draw_valid(screen, moves):
    for x, y in moves:
        pygame.draw.circle(screen, 'green', (x * 100 + 50, (7 - y) * 100 + 50), 5)


def draw_captured(screen, state, assets):
    slot_size = 50
    start_y = 10

    x_left = 825
    for i, captured_piece in enumerate(state.captured_pieces_white):
        idx = assets.pieces_list.index(captured_piece)
        img = assets.small_black_images[idx]
        rect = img.get_rect()
        rect.center = (x_left + slot_size // 2, start_y + i * slot_size + slot_size // 2)
        screen.blit(img, rect.topleft)

    x_right = 925
    for i, captured_piece in enumerate(state.captured_pieces_black):
        idx = assets.pieces_list.index(captured_piece)
        img = assets.small_white_images[idx]
        rect = img.get_rect()
        rect.center = (x_right + slot_size // 2, start_y + i * slot_size + slot_size // 2)
        screen.blit(img, rect.topleft)


def draw_promotion(screen, big_font, state, assets):
    if not state.promote:
        return
    panel_rect = pygame.Rect(150, 200, 500, 300)
    pygame.draw.rect(screen, 'light gray', panel_rect)
    pygame.draw.rect(screen, 'black', panel_rect, 3)
    screen.blit(big_font.render('Promote to:', True, 'black'), (panel_rect.x + 20, panel_rect.y + 20))

    choices = ['queen', 'rook', 'bishop', 'knight']
    for i, name in enumerate(choices):
        rect = pygame.Rect(panel_rect.x + 40 + i * 110, panel_rect.y + 120, 80, 80)
        pygame.draw.rect(screen, 'white', rect)
        pygame.draw.rect(screen, 'black', rect, 2)
        idx = assets.pieces_list.index(name)
        img = assets.white_images[idx] if state.promote_color == 'white' else assets.black_images[idx]
        screen.blit(img, (rect.x + 1, rect.y + 1))


def draw_check_and_mate(screen, state, rules):
    if state.game_over:
        # mate highlight
        if not state.winner_text:
            return
        if rules.is_in_check_board('white', state.white_pieces, state.white_locations, state.black_pieces, state.black_locations):
            if 'king' in state.white_pieces:
                k_idx = state.white_pieces.index('king')
                kx, ky = state.white_locations[k_idx]
                if state.counter < 100:
                    pygame.draw.rect(screen, 'red', [kx * 100 + 1, (7 - ky) * 100 + 1, 100, 100], 5)
        if rules.is_in_check_board('black', state.white_pieces, state.white_locations, state.black_pieces, state.black_locations):
            if 'king' in state.black_pieces:
                k_idx = state.black_pieces.index('king')
                kx, ky = state.black_locations[k_idx]
                if state.counter < 100:
                    pygame.draw.rect(screen, 'red', [kx * 100 + 1, (7 - ky) * 100 + 1, 100, 100], 5)
        return

    # normal check blink
    if rules.is_in_check_board('white', state.white_pieces, state.white_locations, state.black_pieces, state.black_locations):
        if 'king' in state.white_pieces:
            k_idx = state.white_pieces.index('king')
            kx, ky = state.white_locations[k_idx]
            if state.counter < 15:
                pygame.draw.rect(screen, 'red', [kx * 100 + 1, (7 - ky) * 100 + 1, 100, 100], 5)

    if rules.is_in_check_board('black', state.white_pieces, state.white_locations, state.black_pieces, state.black_locations):
        if 'king' in state.black_pieces:
            k_idx = state.black_pieces.index('king')
            kx, ky = state.black_locations[k_idx]
            if state.counter < 15:
                pygame.draw.rect(screen, 'red', [kx * 100 + 1, (7 - ky) * 100 + 1, 100, 100], 5)
