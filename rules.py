# rules.py
from __future__ import annotations

class Rules:
    def __init__(self, state):
        self.state = state

    # --- moves (не ги пипам логически, само ги ползвам) ---
    def check_options(self, pieces, locations, turn):
        all_moves_list = []
        for i in range(len(pieces)):
            location = locations[i]
            piece = pieces[i]
            if piece == 'pawn':
                moves_list = self.check_pawn(location, turn)
            elif piece == 'rook':
                moves_list = self.check_rook(location, turn)
            elif piece == 'knight':
                moves_list = self.check_knight(location, turn)
            elif piece == 'bishop':
                moves_list = self.check_bishop(location, turn)
            elif piece == 'queen':
                moves_list = self.check_queen(location, turn)
            elif piece == 'king':
                moves_list = self.check_king(location, turn)
            else:
                moves_list = []
            all_moves_list.append(moves_list)
        return all_moves_list

    def check_pawn(self, position, color):
        state = self.state
        move_list = []
        x, y = position

        if color == 'white':
            if (x, y + 1) not in state.white_locations and (x, y + 1) not in state.black_locations and y < 7:
                move_list.append((x, y + 1))
                if (x, y + 2) not in state.white_locations and (x, y + 2) not in state.black_locations and y == 1:
                    move_list.append((x, y + 2))

            if (x + 1, y + 1) in state.black_locations:
                move_list.append((x + 1, y + 1))
            if (x - 1, y + 1) in state.black_locations:
                move_list.append((x - 1, y + 1))

            if state.en_passant_target is not None and state.en_passant_pawn_color == 'black':
                if (x + 1, y + 1) == state.en_passant_target or (x - 1, y + 1) == state.en_passant_target:
                    move_list.append(state.en_passant_target)
        else:
            if (x, y - 1) not in state.white_locations and (x, y - 1) not in state.black_locations and y > 0:
                move_list.append((x, y - 1))
                if (x, y - 2) not in state.white_locations and (x, y - 2) not in state.black_locations and y == 6:
                    move_list.append((x, y - 2))

            if (x + 1, y - 1) in state.white_locations:
                move_list.append((x + 1, y - 1))
            if (x - 1, y - 1) in state.white_locations:
                move_list.append((x - 1, y - 1))

            if state.en_passant_target is not None and state.en_passant_pawn_color == 'white':
                if (x + 1, y - 1) == state.en_passant_target or (x - 1, y - 1) == state.en_passant_target:
                    move_list.append(state.en_passant_target)
        return move_list

    def check_rook(self, position, color):
        state = self.state
        move_list = []
        enemies_list = state.black_locations if color == 'white' else state.white_locations
        friends_list = state.white_locations if color == 'white' else state.black_locations

        for i in range(4):
            path = True
            chain = 1
            if i == 0:
                x = 0; y = 1
            elif i == 1:
                x = 0; y = -1
            elif i == 2:
                x = 1; y = 0
            else:
                x = -1; y = 0

            while path:
                target = (position[0] + x * chain, position[1] + y * chain)
                if target not in friends_list and 0 <= target[0] <= 7 and 0 <= target[1] <= 7:
                    move_list.append(target)
                    if target in enemies_list:
                        path = False
                    chain += 1
                else:
                    path = False
        return move_list

    def check_knight(self, position, color):
        state = self.state
        move_list = []
        x, y = position
        friends_list = state.white_locations if color == 'white' else state.black_locations
        knight_moves = [
            (x + 1, y + 2), (x + 2, y + 1),
            (x + 2, y - 1), (x + 1, y - 2),
            (x - 1, y - 2), (x - 2, y - 1),
            (x - 2, y + 1), (x - 1, y + 2),
        ]
        for target in knight_moves:
            if target not in friends_list and 0 <= target[0] <= 7 and 0 <= target[1] <= 7:
                move_list.append(target)
        return move_list

    def check_bishop(self, position, color):
        state = self.state
        move_list = []
        enemies_list = state.black_locations if color == 'white' else state.white_locations
        friends_list = state.white_locations if color == 'white' else state.black_locations

        for i in range(4):
            path = True
            chain = 1
            if i == 0:
                x = 1; y = -1
            elif i == 1:
                x = -1; y = -1
            elif i == 2:
                x = 1; y = 1
            else:
                x = -1; y = 1

            while path:
                target = (position[0] + x * chain, position[1] + y * chain)
                if target not in friends_list and 0 <= target[0] <= 7 and 0 <= target[1] <= 7:
                    move_list.append(target)
                    if target in enemies_list:
                        path = False
                    chain += 1
                else:
                    path = False
        return move_list

    def check_queen(self, position, color):
        return self.check_rook(position, color) + self.check_bishop(position, color)

    # ===== check logic (your code, same) =====
    def get_attacked_squares_board(self, color, w_p, w_l, b_p, b_l):
        attacked = set()
        p_list, l_list = (w_p, w_l) if color == 'white' else (b_p, b_l)

        for i, piece in enumerate(p_list):
            x, y = l_list[i]
            if piece == 'pawn':
                deltas = [(-1, 1), (1, 1)] if color == 'white' else [(-1, -1), (1, -1)]
                for dx, dy in deltas:
                    tx, ty = x + dx, y + dy
                    if 0 <= tx <= 7 and 0 <= ty <= 7:
                        attacked.add((tx, ty))
            elif piece == 'knight':
                for dx, dy in [(1, 2), (2, 1), (2, -1), (1, -2),
                               (-1, -2), (-2, -1), (-2, 1), (-1, 2)]:
                    tx, ty = x + dx, y + dy
                    if 0 <= tx <= 7 and 0 <= ty <= 7:
                        attacked.add((tx, ty))
            elif piece in ('bishop', 'rook', 'queen'):
                dirs = []
                if piece in ('bishop', 'queen'):
                    dirs += [(1, 1), (1, -1), (-1, 1), (-1, -1)]
                if piece in ('rook', 'queen'):
                    dirs += [(1, 0), (-1, 0), (0, 1), (0, -1)]
                for dx, dy in dirs:
                    tx, ty = x + dx, y + dy
                    while 0 <= tx <= 7 and 0 <= ty <= 7:
                        attacked.add((tx, ty))
                        if (tx, ty) in w_l or (tx, ty) in b_l:
                            break
                        tx += dx; ty += dy
            elif piece == 'king':
                for dx, dy in [(1, 0), (1, 1), (0, 1), (-1, 1),
                               (-1, 0), (-1, -1), (0, -1), (1, -1)]:
                    tx, ty = x + dx, y + dy
                    if 0 <= tx <= 7 and 0 <= ty <= 7:
                        attacked.add((tx, ty))
        return attacked

    def is_in_check_board(self, color, w_p, w_l, b_p, b_l):
        if color == 'white':
            if 'king' not in w_p: return False
            k_index = w_p.index('king')
            king_pos = w_l[k_index]
            attacked = self.get_attacked_squares_board('black', w_p, w_l, b_p, b_l)
        else:
            if 'king' not in b_p: return False
            k_index = b_p.index('king')
            king_pos = b_l[k_index]
            attacked = self.get_attacked_squares_board('white', w_p, w_l, b_p, b_l)
        return king_pos in attacked

    def get_attacked_squares(self, color):
        s = self.state
        return self.get_attacked_squares_board(color, s.white_pieces, s.white_locations, s.black_pieces, s.black_locations)

    def check_king(self, position, color):
        s = self.state
        if color == 'white':
            friends_list = s.white_locations
            enemy_color = 'black'
            king_moved = s.white_king_moved
            rook_k_moved = s.white_rook_kingside_moved
            rook_q_moved = s.white_rook_queenside_moved
        else:
            friends_list = s.black_locations
            enemy_color = 'white'
            king_moved = s.black_king_moved
            rook_k_moved = s.black_rook_kingside_moved
            rook_q_moved = s.black_rook_queenside_moved

        moves_list = []
        for dx, dy in [(1, 0), (1, 1), (0, 1), (-1, 1),
                       (-1, 0), (-1, -1), (0, -1), (1, -1)]:
            target = (position[0] + dx, position[1] + dy)
            if target not in friends_list and 0 <= target[0] <= 7 and 0 <= target[1] <= 7:
                moves_list.append(target)

        attacked = self.get_attacked_squares(enemy_color)
        x, y = position

        if color == 'white':
            if not king_moved and (x, y) == (4, 0) and (x, y) not in attacked:
                if not rook_k_moved:
                    rook_exists = any(p == 'rook' and l == (7, 0) for p, l in zip(s.white_pieces, s.white_locations))
                    if rook_exists:
                        between = [(5, 0), (6, 0)]
                        if all((sq not in s.white_locations and sq not in s.black_locations) for sq in between):
                            if (5, 0) not in attacked and (6, 0) not in attacked:
                                moves_list.append((6, 0))
                if not rook_q_moved:
                    rook_exists = any(p == 'rook' and l == (0, 0) for p, l in zip(s.white_pieces, s.white_locations))
                    if rook_exists:
                        between = [(1, 0), (2, 0), (3, 0)]
                        if all((sq not in s.white_locations and sq not in s.black_locations) for sq in between):
                            if (3, 0) not in attacked and (2, 0) not in attacked:
                                moves_list.append((2, 0))
        else:
            if not king_moved and (x, y) == (4, 7) and (x, y) not in attacked:
                if not rook_k_moved:
                    rook_exists = any(p == 'rook' and l == (7, 7) for p, l in zip(s.black_pieces, s.black_locations))
                    if rook_exists:
                        between = [(5, 7), (6, 7)]
                        if all((sq not in s.white_locations and sq not in s.black_locations) for sq in between):
                            if (5, 7) not in attacked and (6, 7) not in attacked:
                                moves_list.append((6, 7))
                if not rook_q_moved:
                    rook_exists = any(p == 'rook' and l == (0, 7) for p, l in zip(s.black_pieces, s.black_locations))
                    if rook_exists:
                        between = [(1, 7), (2, 7), (3, 7)]
                        if all((sq not in s.white_locations and sq not in s.black_locations) for sq in between):
                            if (3, 7) not in attacked and (2, 7) not in attacked:
                                moves_list.append((2, 7))

        return moves_list

    def simulate_move_board(self, color, index, dest, w_p, w_l, b_p, b_l):
        s = self.state
        if color == 'white':
            my_p, my_l = w_p, w_l
            opp_p, opp_l = b_p, b_l
        else:
            my_p, my_l = b_p, b_l
            opp_p, opp_l = w_p, w_l

        start = my_l[index]
        moved_piece = my_p[index]

        # en passant
        if moved_piece == 'pawn' and dest == s.en_passant_target:
            if color == 'white' and s.en_passant_pawn_color == 'black':
                captured_sq = (dest[0], dest[1] - 1)
                if captured_sq in opp_l:
                    ci = opp_l.index(captured_sq)
                    opp_p.pop(ci); opp_l.pop(ci)
            elif color == 'black' and s.en_passant_pawn_color == 'white':
                captured_sq = (dest[0], dest[1] + 1)
                if captured_sq in opp_l:
                    ci = opp_l.index(captured_sq)
                    opp_p.pop(ci); opp_l.pop(ci)

        if dest in opp_l:
            ci = opp_l.index(dest)
            opp_p.pop(ci); opp_l.pop(ci)

        my_l[index] = dest

        # castling in simulation
        if moved_piece == 'king' and abs(dest[0] - start[0]) == 2:
            if color == 'white' and start == (4, 0):
                if dest[0] > start[0]:
                    rook_start = (7, 0); rook_dest = (dest[0] - 1, 0)
                else:
                    rook_start = (0, 0); rook_dest = (dest[0] + 1, 0)
                if rook_start in my_l:
                    ri = my_l.index(rook_start)
                    my_l[ri] = rook_dest
            elif color == 'black' and start == (4, 7):
                if dest[0] > start[0]:
                    rook_start = (7, 7); rook_dest = (dest[0] - 1, 7)
                else:
                    rook_start = (0, 7); rook_dest = (dest[0] + 1, 7)
                if rook_start in my_l:
                    ri = my_l.index(rook_start)
                    my_l[ri] = rook_dest

        return w_p, w_l, b_p, b_l

    def check_valid_moves(self):
        s = self.state
        color = 'white' if s.turn_step < 2 else 'black'
        options_list = s.white_options if s.turn_step < 2 else s.black_options

        pseudo_moves = options_list[s.selection]
        legal_moves = []
        for dest in pseudo_moves:
            w_p = s.white_pieces.copy(); w_l = s.white_locations.copy()
            b_p = s.black_pieces.copy(); b_l = s.black_locations.copy()

            if color == 'white':
                w_p2, w_l2, b_p2, b_l2 = self.simulate_move_board('white', s.selection, dest, w_p, w_l, b_p, b_l)
            else:
                w_p2, w_l2, b_p2, b_l2 = self.simulate_move_board('black', s.selection, dest, w_p, w_l, b_p, b_l)

            if not self.is_in_check_board(color, w_p2, w_l2, b_p2, b_l2):
                legal_moves.append(dest)
        return legal_moves

    def has_any_legal_moves_color(self, color):
        s = self.state
        options_list = self.check_options(s.white_pieces, s.white_locations, 'white') if color == 'white' \
            else self.check_options(s.black_pieces, s.black_locations, 'black')

        for idx, pseudo_moves in enumerate(options_list):
            for dest in pseudo_moves:
                w_p = s.white_pieces.copy(); w_l = s.white_locations.copy()
                b_p = s.black_pieces.copy(); b_l = s.black_locations.copy()

                if color == 'white':
                    w_p2, w_l2, b_p2, b_l2 = self.simulate_move_board('white', idx, dest, w_p, w_l, b_p, b_l)
                else:
                    w_p2, w_l2, b_p2, b_l2 = self.simulate_move_board('black', idx, dest, w_p, w_l, b_p, b_l)

                if not self.is_in_check_board(color, w_p2, w_l2, b_p2, b_l2):
                    return True
        return False

    def check_end_condition(self, color_to_move):
        s = self.state
        if s.game_over:
            return

        in_check = self.is_in_check_board(color_to_move, s.white_pieces, s.white_locations, s.black_pieces, s.black_locations)
        if self.has_any_legal_moves_color(color_to_move):
            return

        if in_check:
            s.winner_text = "Black wins by checkmate!" if color_to_move == 'white' else "White wins by checkmate!"
        else:
            s.winner_text = "Draw by stalemate!"
        s.game_over = True
