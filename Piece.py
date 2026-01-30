

class Piece:
    __piece_type = None
    __piece_color = None
    __piece_row = None
    __piece_col = None

    def __init__(self, piece_type, piece_color, row, col):
        self.set_type(piece_type)
        self.set_color(piece_color)
        self.set_piece_row(row)
        self.set_piece_col(col)

    # Helpers
    def can_move(self, target_color):
        if self.get_piece_color() == target_color:
            return True
        return False

    def get_valid_moves(self, start_pos, board):
        """Each subclass will override this."""
        raise NotImplementedError("Subclasses must implement get_valid_moves")

    # Class Getters
    def get_piece_type(self):
        return self.__piece_type

    def get_piece_color(self):
        return self.__piece_color

    def get_piece_row(self):
        return self.__piece_row

    def get_piece_col(self):
        return self.__piece_col

    # Class Setters
    def set_type(self, piece_type):
        self.__piece_type = piece_type

    def set_color(self, piece_color):
        self.__piece_color = piece_color

    def set_piece_row(self, row):
        self.__piece_row = row

    def set_piece_col(self, col):
        self.__piece_col = col