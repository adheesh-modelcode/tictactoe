// Tic-Tac-Toe Game Frontend

class TicTacToeUI {
    constructor() {
        this.cells = document.querySelectorAll('.cell');
        this.statusDisplay = document.getElementById('current-player');
        this.resetBtn = document.getElementById('reset-btn');
        this.modal = document.getElementById('modal');
        this.modalMessage = document.getElementById('modal-message');
        this.modalClose = document.getElementById('modal-close');

        this.init();
    }

    init() {
        this.cells.forEach(cell => {
            cell.addEventListener('click', (e) => this.handleCellClick(e));
        });

        this.resetBtn.addEventListener('click', () => this.resetGame());
        this.modalClose.addEventListener('click', () => this.closeModal());

        this.updateBoard();
    }

    async handleCellClick(event) {
        const cell = event.target;
        const row = parseInt(cell.dataset.row);
        const col = parseInt(cell.dataset.col);

        try {
            const response = await fetch('/api/move', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ row, col })
            });

            const data = await response.json();

            if (data.success) {
                this.updateUI(data);

                if (data.game_over) {
                    setTimeout(() => {
                        if (data.winner) {
                            this.showModal(`Player ${data.winner} wins!`);
                        } else {
                            this.showModal("It's a tie!");
                        }
                    }, 300);
                }
            }
        } catch (error) {
            console.error('Error making move:', error);
        }
    }

    async updateBoard() {
        try {
            const response = await fetch('/api/board');
            const data = await response.json();
            this.updateUI(data);
        } catch (error) {
            console.error('Error fetching board:', error);
        }
    }

    updateUI(data) {
        // Update board cells
        this.cells.forEach(cell => {
            const row = parseInt(cell.dataset.row);
            const col = parseInt(cell.dataset.col);
            const value = data.board[row][col];

            cell.textContent = value;
            cell.className = 'cell';

            if (value === 'X') {
                cell.classList.add('x');
            } else if (value === 'O') {
                cell.classList.add('o');
            }

            // Disable cell if it's occupied or game is over
            cell.disabled = value !== '' || data.game_over;
        });

        // Update status
        this.statusDisplay.textContent = data.current_player;
    }

    async resetGame() {
        try {
            const response = await fetch('/api/reset', {
                method: 'POST'
            });

            const data = await response.json();
            this.updateUI(data);
        } catch (error) {
            console.error('Error resetting game:', error);
        }
    }

    showModal(message) {
        this.modalMessage.textContent = message;
        this.modal.classList.add('active');
    }

    closeModal() {
        this.modal.classList.remove('active');
    }
}

// Initialize the game when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new TicTacToeUI();
});
