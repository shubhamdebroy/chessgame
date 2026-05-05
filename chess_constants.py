import pygame

pygame.init()

WIDTH, HEIGHT = 1000, 900
SQUARE = 100
BOARD_SIZE = 8

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Chess")

font = pygame.font.Font(None, 24)
medium_font = pygame.font.Font(None, 40)
big_font = pygame.font.Font(None, 50)

clock = pygame.time.Clock()
FPS = 60

white_pieces = ['rook','knight','bishop','queen','king','bishop','knight','rook'] + ['pawn']*8
black_pieces = ['rook','knight','bishop','queen','king','bishop','knight','rook'] + ['pawn']*8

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

piece_types = ['pawn','rook','knight','bishop','queen','king']

def load_piece(name, color, size):
    img = pygame.image.load(f'assets/images/{color} {name}.png')
    return pygame.transform.scale(img, size)

def load_all_images():
    images = {}
    for color in ['white','black']:
        for piece in piece_types:
            images[(color, piece)] = load_piece(piece, color, (80, 80))
            images[(color, piece, 'small')] = load_piece(piece, color, (40, 40))
    return images

IMAGES = load_all_images()