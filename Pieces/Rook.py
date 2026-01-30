from Piece import Piece



class Rook(Piece):


    def __init__(self, color, row, col):
            super().__init__("Rook", color, row, col)

    # Helpers
    def get_valid_moves(self, board):
       pass


    # Getters


    # Str
    def __str__(self):
        return "R" if self.get_piece_color() == "white" else "r"

