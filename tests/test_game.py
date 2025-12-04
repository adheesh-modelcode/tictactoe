"""Tests for Tic-Tac-Toe game logic using JSON fixtures"""

import json
import os
import pytest
from game import TicTacToe


@pytest.fixture
def board_states():
    """Load board states from external JSON fixture"""
    fixture_path = os.path.join(
        os.path.dirname(__file__),
        'fixtures',
        'board_states.json'
    )

    with open(fixture_path, 'r') as f:
        return json.load(f)


class TestTicTacToeWithFixtures:
    """Test Tic-Tac-Toe game using external JSON fixtures"""

    def test_empty_board(self, board_states):
        """Test loading an empty board state"""
        game = TicTacToe()
        state = board_states['empty_board']

        game.load_board_state(state['board'])

        assert game.board == state['board']
        assert game.current_player == state['current_player']
        assert game.game_over == state['game_over']
        assert game.winner == state['winner']

    def test_x_wins_horizontal(self, board_states):
        """Test X winning with horizontal line"""
        game = TicTacToe()
        state = board_states['x_wins_horizontal']

        game.load_board_state(state['board'])

        assert game.game_over is True
        assert game.winner == state['winner']

    def test_o_wins_vertical(self, board_states):
        """Test O winning with vertical line"""
        game = TicTacToe()
        state = board_states['o_wins_vertical']

        game.load_board_state(state['board'])

        assert game.game_over is True
        assert game.winner == state['winner']

    def test_x_wins_diagonal(self, board_states):
        """Test X winning with main diagonal"""
        game = TicTacToe()
        state = board_states['x_wins_diagonal']

        game.load_board_state(state['board'])

        assert game.game_over is True
        assert game.winner == state['winner']

    def test_anti_diagonal_win(self, board_states):
        """Test O winning with anti-diagonal"""
        game = TicTacToe()
        state = board_states['anti_diagonal_win_o']

        game.load_board_state(state['board'])

        assert game.game_over is True
        assert game.winner == state['winner']

    def test_tie_game(self, board_states):
        """Test game ending in a tie"""
        game = TicTacToe()
        state = board_states['tie_game']

        game.load_board_state(state['board'])

        assert game.game_over is True
        assert game.winner is None

    def test_mid_game(self, board_states):
        """Test game in progress"""
        game = TicTacToe()
        state = board_states['mid_game']

        game.load_board_state(state['board'])

        assert game.game_over == state['game_over']
        assert game.winner is None

    def test_all_win_conditions(self, board_states):
        """Test all winning board states from fixtures"""
        winning_states = [
            'x_wins_horizontal',
            'o_wins_vertical',
            'x_wins_diagonal',
            'anti_diagonal_win_o',
            'bottom_row_win_x',
            'left_column_win_o'
        ]

        for state_name in winning_states:
            game = TicTacToe()
            state = board_states[state_name]

            game.load_board_state(state['board'])

            assert game.game_over is True, f"Failed for {state_name}"
            assert game.winner is not None, f"Failed for {state_name}"

    def test_load_and_continue_game(self, board_states):
        """Test loading a mid-game state and continuing"""
        game = TicTacToe()
        state = board_states['one_move_to_win_x']

        game.load_board_state(state['board'])

        assert game.game_over is False

        # X should be able to win by playing at (0, 2)
        success = game.make_move(0, 2)

        assert success is True
        assert game.game_over is True
        assert game.winner == 'X'


class TestTicTacToeBasicFunctionality:
    """Test basic game functionality"""

    def test_new_game(self):
        """Test new game initialization"""
        game = TicTacToe()

        assert game.current_player == 'X'
        assert game.winner is None
        assert game.game_over is False

        for row in game.board:
            for cell in row:
                assert cell == ''

    def test_valid_move(self):
        """Test making a valid move"""
        game = TicTacToe()

        result = game.make_move(0, 0)

        assert result is True
        assert game.board[0][0] == 'X'
        assert game.current_player == 'O'

    def test_invalid_move_occupied_cell(self):
        """Test making a move on an occupied cell"""
        game = TicTacToe()

        game.make_move(0, 0)
        result = game.make_move(0, 0)

        assert result is False
        assert game.board[0][0] == 'X'

    def test_invalid_move_out_of_bounds(self):
        """Test making a move out of bounds"""
        game = TicTacToe()

        result = game.make_move(3, 3)

        assert result is False

    def test_game_reset(self):
        """Test game reset functionality"""
        game = TicTacToe()

        game.make_move(0, 0)
        game.make_move(0, 1)
        game.reset()

        assert game.current_player == 'X'
        assert game.winner is None
        assert game.game_over is False

        for row in game.board:
            for cell in row:
                assert cell == ''

    def test_get_board_state(self):
        """Test getting current board state"""
        game = TicTacToe()

        game.make_move(0, 0)
        game.make_move(1, 1)

        state = game.get_board_state()

        assert state[0][0] == 'X'
        assert state[1][1] == 'O'
        assert len(state) == 3
        assert all(len(row) == 3 for row in state)

    def test_full_game_sequence(self):
        """Test a complete game sequence"""
        game = TicTacToe()

        moves = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0)]

        for i, move in enumerate(moves):
            if i < len(moves) - 1:
                assert game.game_over is False
            game.make_move(*move)

        assert game.game_over is True
        assert game.winner == 'X'
