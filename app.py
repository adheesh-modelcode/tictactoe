"""Tic-Tac-Toe Web Application using Flask"""

from flask import Flask, render_template, jsonify, request
from game import TicTacToe

app = Flask(__name__)
game = TicTacToe()


@app.route('/')
def index():
    """Render the game page"""
    return render_template('index.html')


@app.route('/api/board', methods=['GET'])
def get_board():
    """Get current board state"""
    return jsonify({
        'board': game.board,
        'current_player': game.current_player,
        'game_over': game.game_over,
        'winner': game.winner
    })


@app.route('/api/move', methods=['POST'])
def make_move():
    """Make a move"""
    data = request.json
    row = data.get('row')
    col = data.get('col')

    if row is None or col is None:
        return jsonify({'error': 'Invalid request'}), 400

    success = game.make_move(row, col)

    return jsonify({
        'success': success,
        'board': game.board,
        'current_player': game.current_player,
        'game_over': game.game_over,
        'winner': game.winner
    })


@app.route('/api/reset', methods=['POST'])
def reset_game():
    """Reset the game"""
    game.reset()
    return jsonify({
        'board': game.board,
        'current_player': game.current_player,
        'game_over': game.game_over,
        'winner': game.winner
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
