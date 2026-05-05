from chess_constants import *
from chess_logic import find_king

def draw_board():
    for row in range(8):
        for col in range(8):
            color = (255,255,255) if (row+col)%2==0 else (0,0,0)
            pygame.draw.rect(screen, color, (col*SQUARE, row*SQUARE, SQUARE, SQUARE))

    pygame.draw.rect(screen, (150,150,150), (0,800,WIDTH,100))
    pygame.draw.rect(screen, 'gold', (0,800,WIDTH,100), 4)
    pygame.draw.rect(screen, 'gold', (800,0,200,HEIGHT), 4)

    screen.blit(big_font.render("Chess Game", True, 'black'), (20,820))
    screen.blit(medium_font.render("FORFEIT", True, 'black'), (820,830))

def draw_pieces():
    for i in range(len(white_pieces)):
        if i < len(white_locations):
            piece = white_pieces[i]
            x, y = white_locations[i]
            img = IMAGES[('white', piece)]
            rect = img.get_rect(center=(x*SQUARE+50, y*SQUARE+50))
            screen.blit(img, rect)

    for i in range(len(black_pieces)):
        if i < len(black_locations):
            piece = black_pieces[i]
            x, y = black_locations[i]
            img = IMAGES[('black', piece)]
            rect = img.get_rect(center=(x*SQUARE+50, y*SQUARE+50))
            screen.blit(img, rect)

def draw_valid_moves(moves):
    for m in moves:
        pygame.draw.circle(screen, 'green', (m[0]*100+50, m[1]*100+50), 8)

def draw_captured():
    for i, p in enumerate(captured_white):
        screen.blit(IMAGES[('black', p, 'small')], (820, 10+i*40))
    for i, p in enumerate(captured_black):
        screen.blit(IMAGES[('white', p, 'small')], (900, 10+i*40))

def draw_check_indicator(color):
    king_pos = find_king(color)
    if king_pos is None:
        return

    if frame_count % 30 < 15:
        x, y = king_pos
        pygame.draw.rect(screen, 'red', (x*SQUARE, y*SQUARE, SQUARE, SQUARE), 5)

def draw_game_over_screen():
    pygame.draw.rect(screen, (0, 0, 0), (150, 250, 700, 400))
    pygame.draw.rect(screen, 'gold', (150, 250, 700, 400), 5)

    if winner:
        text = big_font.render(f"{winner.upper()} WINS!", True, 'gold')
        screen.blit(text, (220, 300))

    if game_end_reason:
        subtext = font.render(game_end_reason, True, 'white')
        screen.blit(subtext, (250, 380))

    restart_rect = pygame.Rect(250, 450, 150, 50)
    pygame.draw.rect(screen, 'green', restart_rect)
    pygame.draw.rect(screen, 'lightgreen', restart_rect, 3)
    restart_text = medium_font.render("RESTART", True, 'white')
    screen.blit(restart_text, (260, 458))

    quit_rect = pygame.Rect(600, 450, 150, 50)
    pygame.draw.rect(screen, 'red', quit_rect)
    pygame.draw.rect(screen, 'lightcoral', quit_rect, 3)
    quit_text = medium_font.render("QUIT", True, 'white')
    screen.blit(quit_text, (630, 458))

    return restart_rect, quit_rect