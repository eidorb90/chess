from Pieces.Pawn import Pawn
from Pieces.Knight import Knight
from Pieces.Bishop import Bishop
from Pieces.Rook import Rook
from Pieces.Queen import Queen
from Pieces.King import King

class Board:
    __position = None
    __board = None
    __whos_turn = None
    __troll_mode = None

    def __init__(self, position=None):
        self.set_board()
        # if position is not given we will make a starting chess board
        self.set_board_position(position)
        self.set_whos_turn("white")
        self.set_troll_mode(False)

    # Helpers

    def load_fen_position(self, position=None):
        if position is None:
            position = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"

        # FEN mapping: lowercase keys correspond to the class
        # We will determine color based on if the FEN char is upper or lower
        piece_classes = {
            'p': Pawn,
            'n': Knight,
            'b': Bishop,
            'r': Rook,
            'q': Queen,
            'k': King
        }
        # Clean the position string in case it has turn info (e.g., "rnb... w KQkq")
        pure_position = position.split(' ')[0]
        rows = pure_position.split('/')
        
        for r, row_str in enumerate(rows):
            c = 0
            for char in row_str:
                if char.isdigit():
                    # Fill with empty strings for the count provided
                    for _ in range(int(char)):
                        self.set_specific_piece(r, c, " ")
                        c += 1
                else:
                    # Determine color: Upper = White, Lower = Black
                    color = "white" if char.isupper() else "black"
                    piece_type = char.lower()
                    
                    # Create the object if we have the class defined, else keep as char
                    if piece_type in piece_classes:
                        piece_obj = piece_classes[piece_type](color, r, c)
                        self.set_specific_piece(r, c, piece_obj)
                    else:
                        # Fallback for pieces you haven't written classes for yet
                        self.set_specific_piece(r, c, char)
                c += 1

    def generate_fen(self):
        fen_rows = []
        for row in self.get_board():
            empty_count = 0
            row_str = ""
            for square in row:
                if square == " ": 
                    empty_count += 1
                else:
                    # If we hit a piece, write the accumulated empty count first
                    if empty_count > 0:
                        row_str += str(empty_count)
                        empty_count = 0
                    
                    # Convert the Piece object to its string representation ("P", "n", etc.)
                    row_str += str(square)
            
            # If the row ends with empty squares, add that number
            if empty_count > 0:
                row_str += str(empty_count)
                
            fen_rows.append(row_str)
        
        return "/".join(fen_rows)

    def make_move(self, start_r, start_c, end_r, end_c):
        piece = self.get_piece(start_r, start_c)
        
        if piece == " ":
            print("Error: No piece at start position.")
            return False

        if piece.get_piece_color() != self.get_whos_turn():
            print("Error: " + piece.get_piece_color() + "cannot move when it is " + self.get_whos_turn() + "'s turn")
            return False

        valid_moves = piece.get_valid_moves(self.get_board())


 
        if not self.get_troll_mode():
            move = [end_r, end_c]
            if valid_moves != None:
                if move in valid_moves:
                    piece.set_piece_row(end_r)
                    piece.set_piece_col(end_c)
                else: 
                    print("Error: " + str(move) + " is not in the list of valid moves!! " + str(valid_moves))
                    return False
                
            # if we dont return here it allos any unimplemented piece to move anywhere
            # in a full implmented game this is a redundant check but I am going to leave it 
            # here just incase...
            else:
                print("No valid moves for piece!!!")
                return False
        else:
            piece.set_piece_row(end_r)
            piece.set_piece_col(end_c)
        
        if hasattr(piece, 'set_move_count'):
            piece.set_move_count(piece.get_move_count() + 1)

        self.set_specific_piece(start_r, start_c, " ")
        self.set_specific_piece(end_r, end_c, piece)   

        new_turn = "black" if self.get_whos_turn() == "white" else "white"
        self.set_whos_turn(new_turn)

        return True

    def get_piece(self, start_r, start_c):
        board = self.get_board()
        return board[start_r][start_c]

        
    # Class Getters
    def get_board_position(self):
        return self.__position

    def get_board(self):
        return self.__board

    def get_whos_turn(self):
        return self.__whos_turn

    def get_troll_mode(self):
        return self.__troll_mode


    # Class Setters
    def set_board_position(self, position):
        if position is None:
            position = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"
        self.load_fen_position(position)
        self.__position = position

    def set_board(self):
        self.__board = [[" " for i in range(8)] for i in range(8)]

    def set_specific_piece(self, row, col, piece):
        self.__board[row][col] = piece

    def set_whos_turn(self, who):
        if who not in ["white", "black"]:
            print("Error while setting whos turn, must enter 'white' or 'black'!")
        self.__whos_turn = who

    def set_troll_mode(self, b):
        if type(b) == type(True):
            self.__troll_mode = b
        else:
            print("Cannot put non bool into this troll mode")

    # String
    def __str__(self):
        current_board = self.get_board()
        board_str = ""
        for row in current_board:
            board_str += "| " + " | ".join(map(str, row)) + " |\n"
        return board_str