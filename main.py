from chess_constants import *
from chess_logic import *
from chess_ui import *

run = True
try:
    while run:
        clock.tick(FPS)
        frame_count += 1
        screen.fill('dark gray')

        draw_board()
        draw_pieces()
        draw_valid_moves(valid_moves)
        draw_captured()

        if is_king_in_check('white'):
            draw_check_indicator('white')
        if is_king_in_check('black'):
            draw_check_indicator('black')

        if game_over:
            restart_rect, quit_rect = draw_game_over_screen()
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if restart_rect.collidepoint(event.pos):
                        reset_game()
                    elif quit_rect.collidepoint(event.pos):
                        run = False
            continue

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                x = event.pos[0] // 100
                y = event.pos[1] // 100

                if x >= 8 or y >= 8:
                    if x >= 8 and y >= 8:
                        run = False
                    continue

                if turn_step < 2:
                    if (x,y) in white_locations:
                        selection = white_locations.index((x,y))
                        piece = white_pieces[selection]
                        valid_moves = get_legal_moves(selection, piece, white_locations[selection], 'white')
                        turn_step = 1
                    elif selection is not None and (x,y) in valid_moves:
                        old_pos = white_locations[selection]
                        piece = white_pieces[selection]
                        white_locations[selection] = (x,y)

                        if piece == 'king':
                            white_king_moved = True
                            if x == 6 and old_pos[0] == 4:
                                if (7, 0) in white_locations:
                                    rook_idx = white_locations.index((7, 0))
                                    white_locations[rook_idx] = (5, 0)
                                white_rook_moved[1] = True
                            elif x == 2 and old_pos[0] == 4:
                                if (0, 0) in white_locations:
                                    rook_idx = white_locations.index((0, 0))
                                    white_locations[rook_idx] = (3, 0)
                                white_rook_moved[0] = True
                        elif piece == 'rook':
                            if old_pos[0] == 0:
                                white_rook_moved[0] = True
                            elif old_pos[0] == 7:
                                white_rook_moved[1] = True

                        en_passant_target = None
                        captured_piece = None
                        if piece == 'pawn':
                            if y == 7:
                                white_pieces[selection] = 'queen'
                            if (x,y) in black_locations:
                                i = black_locations.index((x,y))
                                captured_piece = black_pieces[i]
                                captured_white.append(captured_piece)
                                black_pieces.pop(i)
                                black_locations.pop(i)
                            elif old_pos[0] != x and (x, y) not in black_locations:
                                en_passant_target = (x, y-1)
                                if (x, y-1) in black_locations:
                                    i = black_locations.index((x, y-1))
                                    captured_piece = black_pieces[i]
                                    captured_white.append(captured_piece)
                                    black_pieces.pop(i)
                                    black_locations.pop(i)
                            if abs(y - old_pos[1]) == 2:
                                en_passant_target = ((x, y-1) if y > old_pos[1] else (x, y+1))
                        else:
                            if (x,y) in black_locations:
                                i = black_locations.index((x,y))
                                captured_piece = black_pieces[i]
                                captured_white.append(captured_piece)
                                black_pieces.pop(i)
                                black_locations.pop(i)

                        if 'king' not in black_pieces:
                            game_over = True
                            winner = 'white'
                            game_end_reason = "King captured!"
                        elif is_checkmate('black'):
                            game_over = True
                            winner = 'white'
                            game_end_reason = "Checkmate!"
                        elif is_stalemate('black'):
                            game_over = True
                            winner = None
                            game_end_reason = "Stalemate - Draw!"

                        turn_step = 2
                        selection = None
                        valid_moves = []
                        current_player = 'black'

                elif turn_step >= 2:
                    if (x,y) in black_locations:
                        selection = black_locations.index((x,y))
                        piece = black_pieces[selection]
                        valid_moves = get_legal_moves(selection, piece, black_locations[selection], 'black')
                        turn_step = 3
                    elif selection is not None and (x,y) in valid_moves:
                        old_pos = black_locations[selection]
                        piece = black_pieces[selection]
                        black_locations[selection] = (x,y)

                        if piece == 'king':
                            black_king_moved = True
                            if x == 6 and old_pos[0] == 4:
                                if (7, 7) in black_locations:
                                    rook_idx = black_locations.index((7, 7))
                                    black_locations[rook_idx] = (5, 7)
                                black_rook_moved[1] = True
                            elif x == 2 and old_pos[0] == 4:
                                if (0, 7) in black_locations:
                                    rook_idx = black_locations.index((0, 7))
                                    black_locations[rook_idx] = (3, 7)
                                black_rook_moved[0] = True
                        elif piece == 'rook':
                            if old_pos[0] == 0:
                                black_rook_moved[0] = True
                            elif old_pos[0] == 7:
                                black_rook_moved[1] = True

                        en_passant_target = None
                        captured_piece = None
                        if piece == 'pawn':
                            if y == 0:
                                black_pieces[selection] = 'queen'
                            if (x,y) in white_locations:
                                i = white_locations.index((x,y))
                                captured_piece = white_pieces[i]
                                captured_black.append(captured_piece)
                                white_pieces.pop(i)
                                white_locations.pop(i)
                            elif old_pos[0] != x and (x, y) not in white_locations:
                                en_passant_target = (x, y+1)
                                if (x, y+1) in white_locations:
                                    i = white_locations.index((x, y+1))
                                    captured_piece = white_pieces[i]
                                    captured_black.append(captured_piece)
                                    white_pieces.pop(i)
                                    white_locations.pop(i)
                            if abs(y - old_pos[1]) == 2:
                                en_passant_target = ((x, y+1) if y < old_pos[1] else (x, y-1))
                        else:
                            if (x,y) in white_locations:
                                i = white_locations.index((x,y))
                                captured_piece = white_pieces[i]
                                captured_black.append(captured_piece)
                                white_pieces.pop(i)
                                white_locations.pop(i)

                        if 'king' not in white_pieces:
                            game_over = True
                            winner = 'black'
                            game_end_reason = "King captured!"
                        elif is_checkmate('white'):
                            game_over = True
                            winner = 'black'
                            game_end_reason = "Checkmate!"
                        elif is_stalemate('white'):
                            game_over = True
                            winner = None
                            game_end_reason = "Stalemate - Draw!"

                        turn_step = 0
                        selection = None
                        valid_moves = []
                        current_player = 'white'

        pygame.display.flip()
except KeyboardInterrupt:
    print("Game interrupted by user")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
finally:
    pygame.quit()