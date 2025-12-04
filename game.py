"""Tic-Tac-Toe Game Logic"""


class TicTacToe:
    def __init__(self):
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.winner = None
        self.game_over = False

    def make_move(self, row, col):
        """Make a move on the board"""
        if self.game_over:
            return False

        if row < 0 or row > 2 or col < 0 or col > 2:
            return False

        if self.board[row][col] != '':
            return False

        self.board[row][col] = self.current_player

        if self.check_winner():
            self.winner = self.current_player
            self.game_over = True
        elif self.is_board_full():
            self.game_over = True
        else:
            self.current_player = 'O' if self.current_player == 'X' else 'X'

        return True

    def check_winner(self):
        """Check if there's a winner"""
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] != '':
                return True

        # Check columns
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != '':
                return True

        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != '':
            return True

        if self.board[0][2] == self.board[1][1] == self.board[2][0] != '':
            return True

        return False

    def is_board_full(self):
        """Check if the board is full"""
        for row in self.board:
            for cell in row:
                if cell == '':
                    return False
        return True

    def reset(self):
        """Reset the game"""
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.winner = None
        self.game_over = False

    def load_board_state(self, board_state):
        """Load a board state from external source"""
        if len(board_state) != 3 or any(len(row) != 3 for row in board_state):
            raise ValueError("Invalid board state")

        self.board = [row[:] for row in board_state]

        # Determine current player and game state
        x_count = sum(row.count('X') for row in self.board)
        o_count = sum(row.count('O') for row in self.board)

        self.current_player = 'X' if x_count == o_count else 'O'

        # Check for winner by examining the board directly
        winner = self._get_winner()
        if winner:
            self.winner = winner
            self.game_over = True
        elif self.is_board_full():
            self.game_over = True

    def _get_winner(self):
        """Get the winner from current board state"""
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] != '':
                return row[0]

        # Check columns
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != '':
                return self.board[0][col]

        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != '':
            return self.board[0][0]

        if self.board[0][2] == self.board[1][1] == self.board[2][0] != '':
            return self.board[0][2]

        return None

    def get_board_state(self):
        """Get current board state"""
        return [row[:] for row in self.board]
