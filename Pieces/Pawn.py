from Piece import Piece



class Pawn(Piece):
    __move_count = None
    
    def __init__(self, piece_color, row, col):
        super().__init__("Pawn", piece_color, row, col)
        self.set_move_count()

    # Helpers
    def get_valid_moves(self, board):
        moves = []
        r, c = self.get_piece_row(), self.get_piece_col()
        offset = -1 if self.get_piece_color() == "white" else 1

        # 1. Move Forward (Standard)
        if 0 <= r + offset < 8:
            if board[r + offset][c] == " ":  
                moves.append([r + offset, c])
                
                # 2. Double Move (First turn only)
                if self.get_move_count() == 0:
                    if board[r + (offset * 2)][c] == " ":
                        moves.append([r + (offset * 2), c])

        # 3. Captures (Diagonals)
        for side_offset in [-1, 1]:
            target_r, target_c = r + offset, c + side_offset
            if 0 <= target_r < 8 and 0 <= target_c < 8:
                target_piece = board[target_r][target_c]

                # Must be an enemy piece (not empty, not same color)
                if target_piece != " " and target_piece.get_piece_color() != self.get_piece_color():
                    moves.append([target_r, target_c])

        return moves


    # Getters
    def get_move_count(self):
        return self.__move_count

    # Setters
    def set_move_count(self, count=0):
        self.__move_count = count

    # Str
    def __str__(self):
        return "P" if self.get_piece_color() == "white" else "p"

