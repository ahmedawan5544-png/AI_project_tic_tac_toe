class TicTacToeGame:
    def __init__(self):
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.human = "X"
        self.ai = "O"

    def reset(self):
        self.board = [["" for _ in range(3)] for _ in range(3)]

    def make_move(self, row, col, player):
        if self.board[row][col] == "":
            self.board[row][col] = player
            return True
        return False

    def get_available_moves(self):
        return [
            (r, c)
            for r in range(3)
            for c in range(3)
            if self.board[r][c] == ""
        ]

    def check_winner(self):
        # Check rows and columns
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != "":
                return self.board[i][0]
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != "":
                return self.board[0][i]

        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != "":
            return self.board[0][0]
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != "":
            return self.board[0][2]

        return None

    def is_draw(self):
        return self.check_winner() is None and len(self.get_available_moves()) == 0