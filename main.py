# main.py
import pygame

from settings import WIDTH, HEIGHT, FPS, FONT_NAME, FONT_SIZE, BIG_FONT_SIZE
from state import GameState, initial_position
from assets import Assets
from rules import Rules
from draw import draw_board, draw_pieces, draw_valid, draw_captured, draw_promotion, draw_check_and_mate
from ui import draw_buttons
from game_logic import reset_game, handle_buttons, handle_promotion_click, board_click_to_coords, handle_board_click


def main():
    pygame.init()
    screen = pygame.display.set_mode([WIDTH, HEIGHT])
    pygame.display.set_caption("2 Player Chess Game")

    font = pygame.font.Font(FONT_NAME, FONT_SIZE)
    big_font = pygame.font.Font(FONT_NAME, BIG_FONT_SIZE)

    timer = pygame.time.Clock()

    assets = Assets()
    state = GameState()
    (state.white_pieces, state.white_locations,
     state.black_pieces, state.black_locations) = initial_position()

    rules = Rules(state)
    state.black_options = rules.check_options(state.black_pieces, state.black_locations, 'black')
    state.white_options = rules.check_options(state.white_pieces, state.white_locations, 'white')

    run = True
    while run:
        timer.tick(FPS)
        state.counter = (state.counter + 1) % 30
        screen.fill('dark gray')

        # draw
        draw_board(screen, font, state)
        draw_pieces(screen, state, assets)
        draw_captured(screen, state, assets)
        draw_check_and_mate(screen, state, rules)
        draw_promotion(screen, big_font, state, assets)
        draw_buttons(screen, font)

        # valid moves
        if state.selection != 100 and not state.promote and not state.game_over:
            state.valid_moves = rules.check_valid_moves()
            draw_valid(screen, state.valid_moves)

        # events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos

                # buttons (resign/rematch/game_over)
                if handle_buttons(state, rules, pos):
                    continue

                # promotion panel
                if handle_promotion_click(state, rules, pos):
                    continue

                click_coordinates = board_click_to_coords(pos)
                handle_board_click(state, rules, click_coordinates)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
