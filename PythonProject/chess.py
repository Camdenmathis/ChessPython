
import pygame

pygame.init()
WIDTH = 1500
HEIGHT = 900
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Pygame Chess!!')
font = pygame.font.Font('freesansbold.ttf', 20)
big_font = pygame.font.Font('freesansbold.ttf', 40)
timer = pygame.time.Clock()
fps = 60
#variables and image
white_pieces = ['rook', 'knight', 'bishop', 'king', 'queen', 'bishop', 'knight','rook',
         'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn','pawn']
white_locations = [(0,0), (1,0), (2,0), (3,0), (4,0), (5,0), (6,0), (7,0),
                   (0,1), (1,1), (2,1), (3,1), (4,1), (5,1), (6,1), (7,1)]
black_pieces = ['rook', 'knight', 'bishop', 'queen', 'king', 'bishop', 'knight','rook',
         'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn','pawn']
black_locations = [(0,7), (1,7), (2,7), (3,7), (4,7), (5,7), (6,7), (7,7),
                   (0,6), (1,6), (2,6), (3,6), (4,6), (5,6), (6,6), (7,6)]
captured_pieces_white = []
captured_pieces_black = []
# 0 whites turn, 1 whites turn piece selected, 2 black turn no select, 3 black piece selected
turn_step = 0
white_selection = 100
black_selection = 100
valid_moves = []
# loading images :(
black_queen = pygame.image.load('assets/images/black queen.png')
black_queen = pygame.transform.scale(black_queen, (80, 80))
black_queen_small = pygame.transform.scale(black_queen, (45, 45))
black_king = pygame.image.load('assets/images/black king.png')
black_king = pygame.transform.scale(black_king, (80, 80))
black_king_small = pygame.transform.scale(black_king, (45, 45))
black_rook = pygame.image.load('assets/images/black rook.png')
black_rook = pygame.transform.scale(black_rook, (80, 80))
black_rook_small = pygame.transform.scale(black_rook, (45, 45))
black_bishop = pygame.image.load('assets/images/black bishop.png')
black_bishop = pygame.transform.scale(black_bishop, (80, 80))
black_bishop_small = pygame.transform.scale(black_bishop, (45, 45))
black_knight = pygame.image.load('assets/images/black knight.png')
black_knight = pygame.transform.scale(black_knight, (80, 80))
black_knight_small = pygame.transform.scale(black_knight, (45, 45))
black_pawn = pygame.image.load('assets/images/black pawn.png')
black_pawn = pygame.transform.scale(black_pawn, (65, 65))
black_pawn_small = pygame.transform.scale(black_pawn, (45, 45))
white_queen = pygame.image.load('assets/images/white queen.png')
white_queen = pygame.transform.scale(white_queen, (80, 80))
white_queen_small = pygame.transform.scale(white_queen, (45, 45))
white_king = pygame.image.load('assets/images/white king.png')
white_king = pygame.transform.scale(white_king, (80, 80))
white_king_small = pygame.transform.scale(white_king, (45, 45))
white_rook = pygame.image.load('assets/images/white rook.png')
white_rook = pygame.transform.scale(white_rook, (80, 80))
white_rook_small = pygame.transform.scale(white_rook, (45, 45))
white_bishop = pygame.image.load('assets/images/white bishop.png')
white_bishop = pygame.transform.scale(white_bishop, (80, 80))
white_bishop_small = pygame.transform.scale(white_bishop, (45, 45))
white_knight = pygame.image.load('assets/images/white knight.png')
white_knight = pygame.transform.scale(white_knight, (80, 80))
white_knight_small = pygame.transform.scale(white_knight, (45, 45))
white_pawn = pygame.image.load('assets/images/white pawn.png')
white_pawn = pygame.transform.scale(white_pawn, (65, 65))
white_pawn_small = pygame.transform.scale(white_pawn, (45, 45))
white_images = [white_pawn, white_queen, white_king, white_knight, white_rook, white_bishop]
small_white_images = [white_pawn_small, white_queen_small, white_king_small, white_knight_small,
                      white_rook_small, white_bishop_small]
black_images = [black_pawn, black_queen, black_king, black_knight, black_rook, black_bishop]
small_black_images = [black_pawn_small, black_queen_small, black_king_small, black_knight_small,
                      black_rook_small, black_bishop_small]
piece_list = ['pawn', 'queen', 'king', 'knight', 'rook', 'bishop']

counter = 0

#making gameboard
def draw_board():
    for row in range(8):
        for col in range(8):
            color = 'dark green' if (row + col) % 2 == 0 else 'gray'
            pygame.draw.rect(screen, color, [col * 100, row * 100, 100, 100])

    pygame.draw.rect(screen, 'gray', [800, 0, WIDTH, 900])
    pygame.draw.rect(screen, 'gray', [0, 800, 800, 100])
    pygame.draw.rect(screen, 'black', [0, 800, 800, 100], 5)
    pygame.draw.rect(screen, 'black', [800, 0, 700, 900], 5)

    status_text = [
        "White: Select a Piece",      # turn_step = 0
        "White: Select a Placement",  # turn_step = 1
        "Black: Select a Piece",      # turn_step = 2
        "Black: Select a Placement"   # turn_step = 3
    ]

    screen.blit(font.render(status_text[turn_step], True, 'black'), (1100, 850))

def draw_pieces():
    for i in range(len(white_pieces)):
        index = piece_list.index(white_pieces[i])
        x = white_locations[i][0] * 100
        y = white_locations[i][1] * 100
        if white_pieces[i] == 'pawn':
            screen.blit(white_pawn, (x + 15, y + 15))
        else:
            offset = 10  # (100-80)/2
            screen.blit(white_images[index], (x + offset, y + offset))
        if turn_step < 2:
            if white_selection == i:
                pygame.draw.rect(screen, 'red', [white_locations[i][0]* 100 * 1, white_locations[i][1]* 100 * 1, 100, 100], 2)

    for i in range(len(black_pieces)):
        index = piece_list.index(black_pieces[i])
        x = black_locations[i][0] * 100
        y = black_locations[i][1] * 100
        if black_pieces[i] == 'pawn':
            screen.blit(black_pawn, (x + 15, y + 15))
        else:
            offset = 10  # (100-80)/2
            screen.blit(black_images[index], (x + offset, y + offset))
        if turn_step >= 2:
            if black_selection == i:
                pygame.draw.rect(screen, 'red',[black_locations[i][0] * 100,black_locations[i][1] * 100, 100, 100], 2)

#Check pieces valid options for moves
def check_options(pieces, locations, turn):
    moves_list = []
    all_moves_list = []
    for i in range(len(pieces)):
        location = locations[i]
        piece = pieces[i]
        if piece == 'pawn':
            moves_list = check_pawn(location, turn)
        elif piece == 'rook':
            moves_list = check_rook(location, turn)
        elif piece == 'knight':
            moves_list = check_knight(location, turn)
        elif piece == 'bishop':
            moves_list = check_bishop(location, turn)
        elif piece == 'king':
            moves_list = check_king(location, turn)
        elif piece == 'queen':
            moves_list = check_queen(location, turn)
        all_moves_list.append(moves_list)
    return all_moves_list

#check pawn moves
def check_pawn(position, color):
    moves_list = []
    x, y = position

    if color == 'white':
        # Move 1 square forward
        if (x, y + 1) not in white_locations and (x, y + 1) not in black_locations and y < 7:
            moves_list.append((x, y + 1))

        # Move 2 squares forward from starting rank
        if y == 1:
            if (x, y + 1) not in white_locations and (x, y + 1) not in black_locations:
                if (x, y + 2) not in white_locations and (x, y + 2) not in black_locations:
                    moves_list.append((x, y + 2))

        # Capture diagonally
        if (x - 1, y + 1) in black_locations:
            moves_list.append((x - 1, y + 1))
        if (x + 1, y + 1) in black_locations:
            moves_list.append((x + 1, y + 1))

    else:  # BLACK PAWN
        # Move 1 square forward (down the board)
        if (x, y - 1) not in white_locations and (x, y - 1) not in black_locations and y > 0:
            moves_list.append((x, y - 1))

        # Move 2 squares forward from starting rank
        if y == 6:
            if (x, y - 1) not in white_locations and (x, y - 1) not in black_locations:
                if (x, y - 2) not in white_locations and (x, y - 2) not in black_locations:
                    moves_list.append((x, y - 2))

        # Captures
        if (x - 1, y - 1) in white_locations:
            moves_list.append((x - 1, y - 1))
        if (x + 1, y - 1) in white_locations:
            moves_list.append((x + 1, y - 1))

    return moves_list

#check rook move
def check_rook(location, color):
    moves_list = []

    x0, y0 = location

    if color == 'white':
        enemies_list = black_locations
        friends_list = white_locations
    else:
        enemies_list = white_locations
        friends_list = black_locations

    # directions: up, down, right, left
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    for dx, dy in directions:
        chain = 1
        while True:
            nx = x0 + dx * chain
            ny = y0 + dy * chain

            # Stop if off board
            if not (0 <= nx <= 7 and 0 <= ny <= 7):
                break

            # Stop if friendly piece
            if (nx, ny) in friends_list:
                break

            # Valid move
            moves_list.append((nx, ny))

            # Stop after capturing enemy
            if (nx, ny) in enemies_list:
                break

            chain += 1

    return moves_list

def check_knight(location, color):
    moves_list = []
    x0, y0 = location

    # Knight move offsets
    knight_moves = [
        (1, 2), (2, 1), (-1, 2), (-2, 1),
        (1, -2), (2, -1), (-1, -2), (-2, -1)
    ]

    friends = white_locations if color == "white" else black_locations
    enemies = black_locations if color == "white" else white_locations

    for dx, dy in knight_moves:
        nx = x0 + dx
        ny = y0 + dy

        # Must be on board
        if 0 <= nx <= 7 and 0 <= ny <= 7:
            # Can't land on friend
            if (nx, ny) not in friends:
                moves_list.append((nx, ny))

    return moves_list

def check_bishop(location, color):
    moves_list = []
    x0, y0 = location

    if color == 'white':
        friends = white_locations
        enemies = black_locations
    else:
        friends = black_locations
        enemies = white_locations

    # Diagonal directions
    directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]

    for dx, dy in directions:
        chain = 1
        while True:
            nx = x0 + dx * chain
            ny = y0 + dy * chain

            if not (0 <= nx <= 7 and 0 <= ny <= 7):
                break
            if (nx, ny) in friends:
                break

            moves_list.append((nx, ny))

            if (nx, ny) in enemies:
                break

            chain += 1

    return moves_list


def check_queen(location, color):
    rook_moves = check_rook(location, color)
    bishop_moves = check_bishop(location, color)
    return rook_moves + bishop_moves

def check_king(location, color):
    moves_list = []
    x0, y0 = location

    if color == "white":
        friends = white_locations
        enemies = black_locations
    else:
        friends = black_locations
        enemies = white_locations

    # 8 possible king moves
    directions = [
        (1, 0),   (-1, 0),   # left/right
        (0, 1),   (0, -1),   # up/down
        (1, 1),   (1, -1),   # diagonals
        (-1, 1),  (-1, -1)
    ]

    for dx, dy in directions:
        nx = x0 + dx
        ny = y0 + dy

        # Must stay on board
        if not (0 <= nx <= 7 and 0 <= ny <= 7):
            continue

        # Can't land on a friendly piece
        if (nx, ny) in friends:
            continue

        # Can move into empty or enemy square
        moves_list.append((nx, ny))

    return moves_list

#main game loop

#check valid for piece
def check_valid_moves():
    if turn_step < 2:
        options_list = white_options
        sel = white_selection
    else:
        options_list = black_options
        sel = black_selection

    # Prevent crashes / invalid selection
    if sel == 100:
        return []
    if sel < 0 or sel >= len(options_list):
        return []

    return options_list[sel]


#draw moves
def draw_valid(moves):
    if turn_step < 2:
        color = 'red'
    else:
        color = 'blue'
    for i in range(len(moves)):
        pygame.draw.circle(screen, color, (moves[i][0] * 100 + 50, moves[i][1] * 100 + 50), 5)

def draw_captured():
    for i in range(len(captured_pieces_white)):
        captured_piece = captured_pieces_white[i]
        index = piece_list.index(captured_piece)
        screen.blit(small_black_images[index], (825, 5 + 50*i))
    for i in range(len(captured_pieces_black)):
        captured_piece = captured_pieces_black[i]
        index = piece_list.index(captured_piece)
        screen.blit(small_white_images[index], (925, 5 + 50*i))

def draw_check():
    checked = False
    if turn_step < 2:
        king_index = white_pieces.index('king')
        king_location = white_locations[king_index]
        for i in range(len(black_options)):
            if king_location in black_options[i]:
                if counter < 15:
                    pygame.draw.rect(screen, 'dark red', [white_locations[king_index][0] * 100 + 1,
                                                                    white_locations[king_index][1] * 100 + 1, 100,100], 5)

    else:
        king_index = black_pieces.index('king')
        king_location = black_locations[king_index]
        for i in range(len(white_options)):
            if king_location in white_options[i]:
                if counter < 15:
                    pygame.draw.rect(screen, 'dark blue', [black_locations[king_index][0] * 100 + 1,
                                                                     black_locations[king_index][1] * 100 + 1, 100,100], 5)


black_options = check_options(black_pieces, black_locations, 'black')
white_options = check_options(white_pieces, white_locations, 'white')
run = True
while run:
    timer.tick(fps)
    if counter < 30:
        counter += 1
    else:
        counter = 0
    screen.fill('dark gray')
    draw_board()
    draw_pieces()
    draw_captured()
    draw_check()
    if turn_step < 2:
        if white_selection != 100:
            valid_moves = check_valid_moves()
            draw_valid(valid_moves)
    else:
        if black_selection != 100:
            valid_moves = check_valid_moves()
            draw_valid(valid_moves)

    #event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            x_coord = event.pos[0] // 100
            y_coord = event.pos[1] // 100
            click_coords = (x_coord, y_coord)
            if turn_step <= 1:
                if click_coords in white_locations:
                    white_selection = white_locations.index(click_coords)
                    if turn_step == 0:
                        turn_step = 1
                if click_coords in valid_moves and white_selection != 100:
                    white_locations[white_selection] = click_coords
                    if click_coords in black_locations:
                        black_piece = black_locations.index(click_coords)
                        captured_pieces_white.append(black_pieces[black_piece])
                        black_pieces.pop(black_piece)
                        black_locations.pop(black_piece)
                    black_options = check_options(black_pieces, black_locations, 'black')
                    white_options = check_options(white_pieces, white_locations, 'white')
                    turn_step = 2
                    white_selection = 100
                    valid_moves = []
            if turn_step > 1:
                if click_coords in black_locations:
                    black_selection = black_locations.index(click_coords)
                    if turn_step == 2:
                        turn_step = 3
                if click_coords in valid_moves and black_selection != 100:
                    black_locations[black_selection] = click_coords
                    if click_coords in white_locations:
                        white_piece = white_locations.index(click_coords)
                        captured_pieces_black.append(white_pieces[white_piece])
                        white_pieces.pop(white_piece)
                        white_locations.pop(white_piece)
                    black_options = check_options(black_pieces, black_locations, 'black')
                    white_options = check_options(white_pieces, white_locations, 'white')
                    turn_step = 0
                    black_selection = 100
                    valid_moves = []


    pygame.display.flip()
pygame.quit()