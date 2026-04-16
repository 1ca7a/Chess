# game_logic.py
import pygame
from state import GameState, initial_position
from settings import REMATCH_RECT
from ui import hit_rematch, hit_resign


def reset_game(state: GameState, rules):
    (state.white_pieces, state.white_locations,
     state.black_pieces, state.black_locations) = initial_position()

    state.captured_pieces_white = []
    state.captured_pieces_black = []

    state.turn_step = 0
    state.selection = 100
    state.valid_moves = []

    state.promote = False
    state.promote_color = None
    state.promote_index = None

    state.en_passant_target = None
    state.en_passant_pawn_color = None
    state.en_passant_pawn_index = None

    state.white_king_moved = False
    state.white_rook_kingside_moved = False
    state.white_rook_queenside_moved = False
    state.black_king_moved = False
    state.black_rook_kingside_moved = False
    state.black_rook_queenside_moved = False

    state.game_over = False
    state.winner_text = ""

    state.black_options = rules.check_options(state.black_pieces, state.black_locations, 'black')
    state.white_options = rules.check_options(state.white_pieces, state.white_locations, 'white')


def handle_promotion_click(state, rules, pos):
    if not state.promote:
        return False

    px, py = pos
    panel_rect = pygame.Rect(150, 200, 500, 300)
    choices = ['queen', 'rook', 'bishop', 'knight']

    for i, name in enumerate(choices):
        rect = pygame.Rect(panel_rect.x + 40 + i * 110, panel_rect.y + 120, 80, 80)
        if rect.collidepoint(px, py):
            if state.promote_color == 'white':
                state.white_pieces[state.promote_index] = name
            else:
                state.black_pieces[state.promote_index] = name
            state.promote = False
            state.black_options = rules.check_options(state.black_pieces, state.black_locations, 'black')
            state.white_options = rules.check_options(state.white_pieces, state.white_locations, 'white')
            return True
    return True  # click consumed while promote panel is active


def handle_buttons(state, rules, pos):
    if state.game_over and hit_rematch(pos):
        reset_game(state, rules)
        return True

    if (not state.game_over) and hit_resign(pos):
        state.winner_text = "Black wins by resignation!" if state.turn_step < 2 else "White wins by resignation!"
        state.game_over = True
        state.selection = 100
        state.valid_moves = []
        return True

    if state.game_over:
        return True

    return False


def board_click_to_coords(pos):
    px, py = pos
    x_coord = px // 100
    y_screen = py // 100
    if x_coord > 7 or y_screen > 7:
        return None
    y_coord = 7 - y_screen
    return (x_coord, y_coord)


def handle_board_click(state, rules, click_coordinates):
    if click_coordinates is None:
        return

    # WHITE
    if state.turn_step <= 1:
        if click_coordinates in state.white_locations:
            state.selection = state.white_locations.index(click_coordinates)
            if state.turn_step == 0:
                state.turn_step = 1

        if state.selection != 100 and click_coordinates in state.valid_moves:
            start_x, start_y = state.white_locations[state.selection]
            moved_piece = state.white_pieces[state.selection]

            if moved_piece == 'king':
                state.white_king_moved = True
            elif moved_piece == 'rook':
                if (start_x, start_y) == (0, 0):
                    state.white_rook_queenside_moved = True
                elif (start_x, start_y) == (7, 0):
                    state.white_rook_kingside_moved = True

            # en passant capture
            if (moved_piece == 'pawn' and state.en_passant_target is not None and
                    click_coordinates == state.en_passant_target and
                    state.en_passant_pawn_color == 'black'):
                state.captured_pieces_white.append(state.black_pieces[state.en_passant_pawn_index])
                state.black_pieces.pop(state.en_passant_pawn_index)
                state.black_locations.pop(state.en_passant_pawn_index)

            state.white_locations[state.selection] = click_coordinates

            # castling rook move
            if moved_piece == 'king' and abs(click_coordinates[0] - start_x) == 2 and start_y == 0:
                if click_coordinates[0] > start_x:
                    rook_start = (7, 0); rook_dest = (click_coordinates[0] - 1, 0)
                    for i in range(len(state.white_pieces)):
                        if state.white_pieces[i] == 'rook' and state.white_locations[i] == rook_start:
                            state.white_locations[i] = rook_dest
                            state.white_rook_kingside_moved = True
                            break
                else:
                    rook_start = (0, 0); rook_dest = (click_coordinates[0] + 1, 0)
                    for i in range(len(state.white_pieces)):
                        if state.white_pieces[i] == 'rook' and state.white_locations[i] == rook_start:
                            state.white_locations[i] = rook_dest
                            state.white_rook_queenside_moved = True
                            break

            # normal capture
            if click_coordinates in state.black_locations:
                black_piece_index = state.black_locations.index(click_coordinates)
                if state.black_pieces[black_piece_index] == 'rook':
                    if state.black_locations[black_piece_index] == (0, 7):
                        state.black_rook_queenside_moved = True
                    elif state.black_locations[black_piece_index] == (7, 7):
                        state.black_rook_kingside_moved = True
                state.captured_pieces_white.append(state.black_pieces[black_piece_index])
                state.black_pieces.pop(black_piece_index)
                state.black_locations.pop(black_piece_index)

            # reset en passant info
            state.en_passant_target = None
            state.en_passant_pawn_color = None
            state.en_passant_pawn_index = None

            # set en passant target / promotion
            if moved_piece == 'pawn':
                if abs(click_coordinates[1] - start_y) == 2:
                    state.en_passant_target = (start_x, (start_y + click_coordinates[1]) // 2)
                    state.en_passant_pawn_color = 'white'
                    state.en_passant_pawn_index = state.selection
                if state.white_locations[state.selection][1] == 7:
                    state.promote = True
                    state.promote_color = 'white'
                    state.promote_index = state.selection

            state.black_options = rules.check_options(state.black_pieces, state.black_locations, 'black')
            state.white_options = rules.check_options(state.white_pieces, state.white_locations, 'white')

            state.turn_step = 2
            state.selection = 100
            state.valid_moves = []
            rules.check_end_condition('black')

    # BLACK
    else:
        if click_coordinates in state.black_locations:
            state.selection = state.black_locations.index(click_coordinates)
            if state.turn_step == 2:
                state.turn_step = 3

        if state.selection != 100 and click_coordinates in state.valid_moves:
            start_x, start_y = state.black_locations[state.selection]
            moved_piece = state.black_pieces[state.selection]

            if moved_piece == 'king':
                state.black_king_moved = True
            elif moved_piece == 'rook':
                if (start_x, start_y) == (0, 7):
                    state.black_rook_queenside_moved = True
                elif (start_x, start_y) == (7, 7):
                    state.black_rook_kingside_moved = True

            if (moved_piece == 'pawn' and state.en_passant_target is not None and
                    click_coordinates == state.en_passant_target and
                    state.en_passant_pawn_color == 'white'):
                state.captured_pieces_black.append(state.white_pieces[state.en_passant_pawn_index])
                state.white_pieces.pop(state.en_passant_pawn_index)
                state.white_locations.pop(state.en_passant_pawn_index)

            state.black_locations[state.selection] = click_coordinates

            if moved_piece == 'king' and abs(click_coordinates[0] - start_x) == 2 and start_y == 7:
                if click_coordinates[0] > start_x:
                    rook_start = (7, 7); rook_dest = (click_coordinates[0] - 1, 7)
                    for i in range(len(state.black_pieces)):
                        if state.black_pieces[i] == 'rook' and state.black_locations[i] == rook_start:
                            state.black_locations[i] = rook_dest
                            state.black_rook_kingside_moved = True
                            break
                else:
                    rook_start = (0, 7); rook_dest = (click_coordinates[0] + 1, 7)
                    for i in range(len(state.black_pieces)):
                        if state.black_pieces[i] == 'rook' and state.black_locations[i] == rook_start:
                            state.black_locations[i] = rook_dest
                            state.black_rook_queenside_moved = True
                            break

            if click_coordinates in state.white_locations:
                white_piece_index = state.white_locations.index(click_coordinates)
                if state.white_pieces[white_piece_index] == 'rook':
                    if state.white_locations[white_piece_index] == (0, 0):
                        state.white_rook_queenside_moved = True
                    elif state.white_locations[white_piece_index] == (7, 0):
                        state.white_rook_kingside_moved = True
                state.captured_pieces_black.append(state.white_pieces[white_piece_index])
                state.white_pieces.pop(white_piece_index)
                state.white_locations.pop(white_piece_index)

            state.en_passant_target = None
            state.en_passant_pawn_color = None
            state.en_passant_pawn_index = None

            if moved_piece == 'pawn':
                if abs(click_coordinates[1] - start_y) == 2:
                    state.en_passant_target = (start_x, (start_y + click_coordinates[1]) // 2)
                    state.en_passant_pawn_color = 'black'
                    state.en_passant_pawn_index = state.selection
                if state.black_locations[state.selection][1] == 0:
                    state.promote = True
                    state.promote_color = 'black'
                    state.promote_index = state.selection

            state.black_options = rules.check_options(state.black_pieces, state.black_locations, 'black')
            state.white_options = rules.check_options(state.white_pieces, state.white_locations, 'white')

            state.turn_step = 0
            state.selection = 100
            state.valid_moves = []
            rules.check_end_condition('white')
