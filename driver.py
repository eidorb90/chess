from Board import Board
import pygame
import os

pygame.init()
try:
    test_img = pygame.image.load("Images/WhitePawn.png")
    print("Images loaded successfully!")
except:
    print("ERROR: Could not load image. Check your path!")
WIDTH, HEIGHT = 600, 600
SQ_SIZE = WIDTH // 8
PADDING = 10
WIN = pygame.display.set_mode((WIDTH, HEIGHT))

HIGHLIGHT_COLOR = (186, 202, 68)
POSSIBLE_COLOR = 255, 202, 68

pygame.display.set_caption("Pygame Chess Board")

PIECES = {
    "P": pygame.transform.scale(pygame.image.load("Images/WhitePawn.png"), (SQ_SIZE, SQ_SIZE)),
    "R": pygame.transform.scale(pygame.image.load("Images/WhiteRook.webp"), (SQ_SIZE, SQ_SIZE)),
    "N": pygame.transform.scale(pygame.image.load("Images/WhiteKnight.webp"), (SQ_SIZE, SQ_SIZE)),
    "B": pygame.transform.scale(pygame.image.load("Images/WhiteBishop.png"), (SQ_SIZE, SQ_SIZE)),
    "Q": pygame.transform.scale(pygame.image.load("Images/WhiteQueen.webp"), (SQ_SIZE, SQ_SIZE)),
    "K": pygame.transform.scale(pygame.image.load("Images/WhiteKing.webp"), (SQ_SIZE, SQ_SIZE)),
    "p": pygame.transform.scale(pygame.image.load("Images/BlackPawn.png"), (SQ_SIZE, SQ_SIZE)),
    "r": pygame.transform.scale(pygame.image.load("Images/BlackRook.webp"), (SQ_SIZE, SQ_SIZE)),
    "n": pygame.transform.scale(pygame.image.load("Images/BlackKnight.webp"), (SQ_SIZE, SQ_SIZE)),
    "b": pygame.transform.scale(pygame.image.load("Images/BlackBishop.png"), (SQ_SIZE, SQ_SIZE)),
    "q": pygame.transform.scale(pygame.image.load("Images/BlackQueen.png"), (SQ_SIZE, SQ_SIZE)),
    "k": pygame.transform.scale(pygame.image.load("Images/BlackKing.webp"), (SQ_SIZE, SQ_SIZE)),
}


def draw_selected_square(win, row, col, color):
    """Highlight the selected square"""
    pygame.draw.rect(WIN, color, (col * SQ_SIZE, row * SQ_SIZE, SQ_SIZE, SQ_SIZE))
    
def draw_pieces(win, board):
    current_layout = board.get_board()
    
    for r in range(8):
        for c in range(8):
            piece = str(current_layout[r][c])
            
            if piece != ' ' and piece != '.' and piece != None: 
                
                if piece in PIECES:
                    win.blit(PIECES[piece], (c * SQ_SIZE, r * SQ_SIZE))

def main():
    board = Board()
    run = True
    clock = pygame.time.Clock()
    is_click_second_move = False
    selected_pos = None  

    while run:
        clock.tick(60)
        
        # 1. Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                row, col = y // SQ_SIZE, x // SQ_SIZE

                print(f"Clicked on row {row}, col {col}")
                if not is_click_second_move:
                    start_row, start_col = row, col
                    selected_pos = (start_row, start_col)  
                    is_click_second_move = True
                else:
                    end_row, end_col = row, col
                    board.make_move(start_row, start_col, end_row, end_col)
                    is_click_second_move = False
                    selected_pos = None  
                print(board)


        # 2. Drawing
        WIN.fill((255, 255, 255))
        
        for r in range(8):
            for c in range(r % 2, 8, 2):
                pygame.draw.rect(WIN, (119, 148, 85), (c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE))

        if selected_pos is not None:
            draw_selected_square(WIN, selected_pos[0], selected_pos[1], HIGHLIGHT_COLOR)
        
        draw_pieces(WIN, board)
            
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Shutting Down")