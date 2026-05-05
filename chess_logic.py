from chess_constants import *

def pawn_moves(pos, color, include_en_passant=True):
    x, y = pos
    moves = []
    if color == 'white':
        if (x, y+1) not in white_locations + black_locations and y < 7:
            moves.append((x, y+1))
        if y == 1 and (x, y+2) not in white_locations + black_locations and (x, y+1) not in white_locations + black_locations:
            moves.append((x, y+2))
        if (x+1, y+1) in black_locations:
            moves.append((x+1, y+1))
        if (x-1, y+1) in black_locations:
            moves.append((x-1, y+1))
        if include_en_passant and en_passant_target:
            if en_passant_target[1] == y and (en_passant_target[0] == x+1 or en_passant_target[0] == x-1):
                moves.append(en_passant_target)
    else:
        if (x, y-1) not in white_locations + black_locations and y > 0:
            moves.append((x, y-1))
        if y == 6 and (x, y-2) not in white_locations + black_locations and (x, y-1) not in white_locations + black_locations:
            moves.append((x, y-2))
        if (x+1, y-1) in white_locations:
            moves.append((x+1, y-1))
        if (x-1, y-1) in white_locations:
            moves.append((x-1, y-1))
        if include_en_passant and en_passant_target:
            if en_passant_target[1] == y and (en_passant_target[0] == x+1 or en_passant_target[0] == x-1):
                moves.append(en_passant_target)
    return moves

def rook_moves(pos, friends, enemies):
    x, y = pos
    moves = []
    for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
        for i in range(1, 8):
            new_x, new_y = x + dx*i, y + dy*i
            if not (0 <= new_x < 8 and 0 <= new_y < 8):
                break
            if (new_x, new_y) in friends:
                break
            moves.append((new_x, new_y))
            if (new_x, new_y) in enemies:
                break
    return moves

def bishop_moves(pos, friends, enemies):
    x, y = pos
    moves = []
    for dx, dy in [(1,1), (1,-1), (-1,1), (-1,-1)]:
        for i in range(1, 8):
            new_x, new_y = x + dx*i, y + dy*i
            if not (0 <= new_x < 8 and 0 <= new_y < 8):
                break
            if (new_x, new_y) in friends:
                break
            moves.append((new_x, new_y))
            if (new_x, new_y) in enemies:
                break
    return moves

def queen_moves(pos, friends, enemies):
    return rook_moves(pos, friends, enemies) + bishop_moves(pos, friends, enemies)

def knight_moves(pos, friends):
    moves=[]
    steps=[(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
    for dx,dy in steps:
        x,y=pos[0]+dx,pos[1]+dy
        if (x,y) not in friends and 0<=x<8 and 0<=y<8:
            moves.append((x,y))
    return moves

def king_moves(pos, friends, color, check_castling=True):
    x, y = pos
    moves = []
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            new_x, new_y = x + dx, y + dy
            if 0 <= new_x < 8 and 0 <= new_y < 8 and (new_x, new_y) not in friends:
                moves.append((new_x, new_y))

    if check_castling:
        if color == 'white' and not white_king_moved and y == 0:
            if not white_rook_moved[1] and (7, 0) in white_locations and white_pieces[white_locations.index((7, 0))] == 'rook':
                if (5, 0) not in white_locations + black_locations and (6, 0) not in white_locations + black_locations:
                    if not is_position_attacked((4, 0), 'black') and not is_position_attacked((5, 0), 'black') and not is_position_attacked((6, 0), 'black'):
                        moves.append((6, 0))
            if not white_rook_moved[0] and (0, 0) in white_locations and white_pieces[white_locations.index((0, 0))] == 'rook':
                if (1, 0) not in white_locations + black_locations and (2, 0) not in white_locations + black_locations and (3, 0) not in white_locations + black_locations:
                    if not is_position_attacked((4, 0), 'black') and not is_position_attacked((3, 0), 'black') and not is_position_attacked((2, 0), 'black'):
                        moves.append((2, 0))
        elif color == 'black' and not black_king_moved and y == 7:
            if not black_rook_moved[1] and (7, 7) in black_locations and black_pieces[black_locations.index((7, 7))] == 'rook':
                if (5, 7) not in white_locations + black_locations and (6, 7) not in white_locations + black_locations:
                    if not is_position_attacked((4, 7), 'white') and not is_position_attacked((5, 7), 'white') and not is_position_attacked((6, 7), 'white'):
                        moves.append((6, 7))
            if not black_rook_moved[0] and (0, 7) in black_locations and black_pieces[black_locations.index((0, 7))] == 'rook':
                if (1, 7) not in white_locations + black_locations and (2, 7) not in white_locations + black_locations and (3, 7) not in white_locations + black_locations:
                    if not is_position_attacked((4, 7), 'white') and not is_position_attacked((3, 7), 'white') and not is_position_attacked((2, 7), 'white'):
                        moves.append((2, 7))

    return moves

def get_piece_moves(piece, pos, color):
    if color == 'white':
        friends = white_locations
        enemies = black_locations
    else:
        friends = black_locations
        enemies = white_locations

    if piece == 'pawn':
        return pawn_moves(pos, color)
    elif piece == 'rook':
        return rook_moves(pos, friends, enemies)
    elif piece == 'bishop':
        return bishop_moves(pos, friends, enemies)
    elif piece == 'queen':
        return queen_moves(pos, friends, enemies)
    elif piece == 'knight':
        return knight_moves(pos, friends)
    elif piece == 'king':
        return king_moves(pos, friends, color)
    return []

def find_king(color):
    if color == 'white':
        if 'king' in white_pieces:
            idx = white_pieces.index('king')
            return white_locations[idx]
    else:
        if 'king' in black_pieces:
            idx = black_pieces.index('king')
            return black_locations[idx]
    return None

def is_position_attacked(pos, by_color):
    if by_color == 'white':
        pieces = white_pieces
        locations = white_locations
        enemy_locations = black_locations
    else:
        pieces = black_pieces
        locations = black_locations
        enemy_locations = white_locations

    for i, piece in enumerate(pieces):
        if piece == 'pawn':
            moves = pawn_moves(locations[i], by_color, include_en_passant=False)
            if pos in moves:
                return True
        elif piece == 'rook':
            friends = locations
            enemies = enemy_locations
            moves = rook_moves(locations[i], friends, enemies)
            if pos in moves:
                return True
        elif piece == 'bishop':
            friends = locations
            enemies = enemy_locations
            moves = bishop_moves(locations[i], friends, enemies)
            if pos in moves:
                return True
        elif piece == 'queen':
            friends = locations
            enemies = enemy_locations
            moves = queen_moves(locations[i], friends, enemies)
            if pos in moves:
                return True
        elif piece == 'knight':
            friends = locations
            moves = knight_moves(locations[i], friends)
            if pos in moves:
                return True
        elif piece == 'king':
            friends = locations
            moves = king_moves(locations[i], friends, by_color, check_castling=False)
            if pos in moves:
                return True
    return False

def is_king_in_check(color):
    king_pos = find_king(color)
    if king_pos is None:
        return False
    enemy_color = 'black' if color == 'white' else 'white'
    return is_position_attacked(king_pos, enemy_color)

def simulate_move(piece_idx, from_pos, to_pos, color):
    if color == 'white':
        pieces = white_pieces[:]
        locations = white_locations[:]
        enemy_pieces = black_pieces[:]
        enemy_locations = black_locations[:]
    else:
        pieces = black_pieces[:]
        locations = black_locations[:]
        enemy_pieces = white_pieces[:]
        enemy_locations = white_locations[:]

    locations[piece_idx] = to_pos

    if to_pos in enemy_locations:
        cap_idx = enemy_locations.index(to_pos)
        enemy_pieces.pop(cap_idx)
        enemy_locations.pop(cap_idx)

    king_idx = pieces.index('king') if 'king' in pieces else -1
    if king_idx == -1:
        return False
    king_pos = locations[king_idx]

    for i, enemy_piece in enumerate(enemy_pieces):
        if enemy_piece == 'pawn':
            moves = pawn_moves(enemy_locations[i], 'black' if color == 'white' else 'white', include_en_passant=False)
        elif enemy_piece == 'rook':
            moves = rook_moves(enemy_locations[i], enemy_locations, locations)
        elif enemy_piece == 'bishop':
            moves = bishop_moves(enemy_locations[i], enemy_locations, locations)
        elif enemy_piece == 'queen':
            moves = queen_moves(enemy_locations[i], enemy_locations, locations)
        elif enemy_piece == 'knight':
            moves = knight_moves(enemy_locations[i], enemy_locations)
        elif enemy_piece == 'king':
            moves = king_moves(enemy_locations[i], enemy_locations, 'black' if color == 'white' else 'white', check_castling=False)
        else:
            moves = []
        if king_pos in moves:
            return True
    return False

def get_legal_moves(piece_idx, piece, pos, color):
    all_moves = get_piece_moves(piece, pos, color)
    legal_moves = []
    for move in all_moves:
        if not simulate_move(piece_idx, pos, move, color):
            legal_moves.append(move)
    return legal_moves

def is_checkmate(color):
    if not is_king_in_check(color):
        return False

    if color == 'white':
        pieces = white_pieces
        locations = white_locations
    else:
        pieces = black_pieces
        locations = black_locations

    for i, piece in enumerate(pieces):
        legal_moves = get_legal_moves(i, piece, locations[i], color)
        if legal_moves:
            return False
    return True

def is_stalemate(color):
    if is_king_in_check(color):
        return False

    if color == 'white':
        pieces = white_pieces
        locations = white_locations
    else:
        pieces = black_pieces
        locations = black_locations

    for i, piece in enumerate(pieces):
        legal_moves = get_legal_moves(i, piece, locations[i], color)
        if legal_moves:
            return False
    return True

def reset_game():
    global white_pieces, black_pieces, white_locations, black_locations
    global captured_white, captured_black, turn_step, selection, valid_moves
    global current_player, game_over, winner, frame_count, game_end_reason
    global white_king_moved, black_king_moved, white_rook_moved, black_rook_moved
    global en_passant_target

    white_pieces = ['rook','knight','bishop','king','queen','bishop','knight','rook'] + ['pawn']*8
    black_pieces = ['rook','knight','bishop','king','queen','bishop','knight','rook'] + ['pawn']*8

    white_locations = [(i,0) for i in range(8)] + [(i,1) for i in range(8)]
    black_locations = [(i,7) for i in range(8)] + [(i,6) for i in range(8)]

    captured_white = []
    captured_black = []

    turn_step = 0
    selection = None
    valid_moves = []
    current_player = 'white'
    game_over = False
    winner = None
    game_end_reason = ""
    frame_count = 0
    white_king_moved = False
    black_king_moved = False
    white_rook_moved = [False, False]
    black_rook_moved = [False, False]
    en_passant_target = None