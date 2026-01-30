from Piece import Piece



class Queen(Piece):

    def __init__(self, piece_color, row, col):
        super().__init__("Queen", piece_color, row, col)

    # Helpers
    def get_valid_moves(self, board):
       pass


    # Getters


    # Str
    def __str__(self):
        return "Q" if self.get_piece_color() == "white" else "q"

