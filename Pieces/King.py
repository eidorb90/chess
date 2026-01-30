from Piece import Piece



class King(Piece):
    
    def __init__(self, piece_color, row, col):
        super().__init__("King", piece_color, row, col)


    # Helpers
    def get_valid_moves(self, board):
       pass


    # Getters


    # Str
    def __str__(self):
        return "K" if self.get_piece_color() == "white" else "k"

