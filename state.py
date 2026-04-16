# state.py
from dataclasses import dataclass, field

PIECES_LIST = ['rook', 'knight', 'bishop', 'queen', 'king', 'pawn']


@dataclass
class GameState:
    # pieces + locations
    white_pieces: list = field(default_factory=list)
    white_locations: list = field(default_factory=list)
    black_pieces: list = field(default_factory=list)
    black_locations: list = field(default_factory=list)

    captured_pieces_white: list = field(default_factory=list)
    captured_pieces_black: list = field(default_factory=list)

    # 0-white no selection, 1-white selected, 2-black no selection, 3-black selected
    turn_step: int = 0
    selection: int = 100
    valid_moves: list = field(default_factory=list)

    # promotion + en passant
    promote: bool = False
    promote_color: str | None = None
    promote_index: int | None = None

    en_passant_target: tuple | None = None
    en_passant_pawn_color: str | None = None
    en_passant_pawn_index: int | None = None

    # castling rights
    white_king_moved: bool = False
    white_rook_kingside_moved: bool = False
    white_rook_queenside_moved: bool = False
    black_king_moved: bool = False
    black_rook_kingside_moved: bool = False
    black_rook_queenside_moved: bool = False

    # game over
    game_over: bool = False
    winner_text: str = ""

    # check blink counter
    counter: int = 0

    # cached options
    white_options: list = field(default_factory=list)
    black_options: list = field(default_factory=list)


def initial_position():
    white_pieces = ['rook', 'knight', 'bishop', 'queen', 'king', 'bishop', 'knight', 'rook',
                    'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn']
    white_locations = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0),
                       (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1)]

    black_pieces = ['rook', 'knight', 'bishop', 'queen', 'king', 'bishop', 'knight', 'rook',
                    'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn']
    black_locations = [(0, 7), (1, 7), (2, 7), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7),
                       (0, 6), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6), (6, 6), (7, 6)]
    return white_pieces, white_locations, black_pieces, black_locations
