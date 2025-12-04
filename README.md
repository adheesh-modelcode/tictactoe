# Tic-Tac-Toe Web Application

A Python-based Tic-Tac-Toe game with a beautiful web interface built using Flask, complete with comprehensive tests using external JSON fixtures.

## Features

- Modern, responsive web interface with beautiful gradient design
- Two-player gameplay (X and O)
- Visual feedback with animations
- Real-time game state updates
- Modal popups for game results
- New game functionality
- Comprehensive test suite with external JSON fixtures
- Board state loading capability for testing

## Project Structure

```
tictactoe/
├── app.py                          # Flask web application
├── game.py                         # Core game logic
├── requirements.txt                # Python dependencies
├── venv/                          # Virtual environment
├── templates/
│   └── index.html                 # HTML template
├── static/
│   ├── css/
│   │   └── style.css             # Styling
│   └── js/
│       └── game.js               # Frontend JavaScript
├── tests/
│   ├── __init__.py
│   ├── test_game.py              # Test suite
│   └── fixtures/
│       └── board_states.json     # JSON fixtures with board states
└── README.md
```

## Installation

1. Navigate to the project directory:
```bash
cd /Users/adheeshshenoy/Desktop/Code/tictactoe
```

2. The virtual environment is already created. Activate it:
```bash
source venv/bin/activate
```

3. Dependencies are already installed. If you need to reinstall:
```bash
pip install -r requirements.txt
```

## Running the Application

To start the web application:

```bash
source venv/bin/activate
python app.py
```

Then open your web browser and navigate to:
```
http://localhost:5000
```

The game interface will load with:
- A beautiful 3x3 grid
- Status display showing current player
- New Game button to reset
- Smooth animations and hover effects

## How to Play

1. Player X starts first
2. Click on any empty cell to make a move
3. Players alternate turns (X and O)
4. The game ends when:
   - A player gets three in a row (horizontal, vertical, or diagonal)
   - The board is full (tie game)
5. A modal popup will announce the winner or tie
6. Click "New Game" to start over

## API Endpoints

The Flask application provides these REST API endpoints:

- `GET /` - Serves the game interface
- `GET /api/board` - Returns current board state
- `POST /api/move` - Makes a move (requires JSON: `{row: int, col: int}`)
- `POST /api/reset` - Resets the game

## Running Tests

The project includes comprehensive tests using pytest with external JSON fixtures.

### Run all tests:
```bash
source venv/bin/activate
python -m pytest tests/ -v
```

### Run with coverage report:
```bash
python -m pytest tests/ --cov=. --cov-report=html
```

### Test Features

The test suite includes:
- **JSON Fixtures**: External board states stored in `tests/fixtures/board_states.json`
- **Win Condition Tests**: All possible win scenarios (rows, columns, diagonals)
- **Tie Game Tests**: Full board with no winner
- **Mid-Game Tests**: Loading and continuing from saved states
- **Basic Functionality Tests**: Move validation, game reset, player switching

### JSON Fixtures

The `board_states.json` file contains multiple predefined board states:
- `empty_board`: Starting state
- `x_wins_horizontal`: X wins with top row
- `o_wins_vertical`: O wins with middle column
- `x_wins_diagonal`: X wins with main diagonal
- `anti_diagonal_win_o`: O wins with anti-diagonal
- `tie_game`: Full board, no winner
- `mid_game`: Game in progress
- `one_move_to_win_x`: X about to win
- `bottom_row_win_x`: X wins with bottom row
- `left_column_win_o`: O wins with left column

## Key Test Example

Here's how the tests use external JSON fixtures:

```python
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

def test_x_wins_horizontal(self, board_states):
    """Test X winning with horizontal line"""
    game = TicTacToe()
    state = board_states['x_wins_horizontal']

    game.load_board_state(state['board'])

    assert game.game_over is True
    assert game.winner == state['winner']
```

## Dependencies

- Python 3.x
- Flask 3.0.0 (web framework)
- pytest 7.4.3 (for testing)
- pytest-cov 4.1.0 (for coverage reports)

## Technology Stack

### Backend
- **Flask**: Lightweight web framework
- **Python**: Core game logic

### Frontend
- **HTML5**: Structure
- **CSS3**: Styling with modern gradients and animations
- **Vanilla JavaScript**: Interactive game logic
- **Fetch API**: Communication with backend

## Screenshots

The application features:
- Purple gradient background
- White game container with shadow effects
- Red (X) and Blue (O) colored players
- Smooth hover and click animations
- Responsive design for mobile devices

## Development

To run in development mode with auto-reload:
```bash
source venv/bin/activate
export FLASK_ENV=development
python app.py
```

## Deactivating Virtual Environment

When done, deactivate the virtual environment:
```bash
deactivate
```

## License

This project is open source and available for educational purposes.
