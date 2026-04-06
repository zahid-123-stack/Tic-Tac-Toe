class TicTacToe {
    constructor() {
        this.board = Array(9).fill(null);
        this.currentPlayer = 'X';
        this.gameOver = false;
        this.isAIGame = false;
        this.cells = document.querySelectorAll('.cell');
        this.statusElement = document.getElementById('status');
        this.resetBtn = document.getElementById('resetBtn');
        this.pvpBtn = document.getElementById('pvpBtn');
        this.pvaiBtn = document.getElementById('pvaiBtn');

        this.setupEventListeners();
    }

    setupEventListeners() {
        this.cells.forEach((cell, index) => {
            cell.addEventListener('click', () => this.handleCellClick(index));
        });

        this.resetBtn.addEventListener('click', () => this.resetGame());
        this.pvpBtn.addEventListener('click', () => this.setGameMode('pvp'));
        this.pvaiBtn.addEventListener('click', () => this.setGameMode('pvai'));
    }

    setGameMode(mode) {
        this.isAIGame = mode === 'pvai';
        this.pvpBtn.classList.toggle('active', mode === 'pvp');
        this.pvaiBtn.classList.toggle('active', mode === 'pvai');
        this.resetGame();
    }

    handleCellClick(index) {
        if (this.board[index] !== null || this.gameOver) return;
        if (this.isAIGame && this.currentPlayer === 'O') return;

        this.makeMove(index, this.currentPlayer);

        if (!this.gameOver && this.isAIGame && this.currentPlayer === 'O') {
            setTimeout(() => this.aiMove(), 500);
        }
    }

    makeMove(index, player) {
        this.board[index] = player;
        this.cells[index].textContent = player;
        this.cells[index].classList.add(player.toLowerCase());

        if (this.checkWin(player)) {
            this.statusElement.textContent = `🎉 Player ${player} Wins!`;
            this.gameOver = true;
        } else if (this.board.every(cell => cell !== null)) {
            this.statusElement.textContent = `🤝 It's a Draw!`;
            this.gameOver = true;
        } else {
            this.currentPlayer = player === 'X' ? 'O' : 'X';
            this.updateStatus();
        }
    }

    aiMove() {
        const availableMoves = this.board
            .map((val, index) => (val === null ? index : null))
            .filter(val => val !== null);

        if (availableMoves.length === 0) return;

        // Try to win
        for (let move of availableMoves) {
            this.board[move] = 'O';
            if (this.checkWin('O')) {
                this.board[move] = null;
                this.makeMove(move, 'O');
                return;
            }
            this.board[move] = null;
        }

        // Try to block player's winning move
        for (let move of availableMoves) {
            this.board[move] = 'X';
            if (this.checkWin('X')) {
                this.board[move] = null;
                this.makeMove(move, 'O');
                return;
            }
            this.board[move] = null;
        }

        // Prefer center
        if (availableMoves.includes(4)) {
            this.makeMove(4, 'O');
            return;
        }

        // Prefer corners
        const corners = [0, 2, 6, 8].filter(i => availableMoves.includes(i));
        if (corners.length > 0) {
            const randomCorner = corners[Math.floor(Math.random() * corners.length)];
            this.makeMove(randomCorner, 'O');
            return;
        }

        // Random move
        const randomMove = availableMoves[Math.floor(Math.random() * availableMoves.length)];
        this.makeMove(randomMove, 'O');
    }

    checkWin(player) {
        const winningCombinations = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8],
            [0, 3, 6],
            [1, 4, 7],
            [2, 5, 8],
            [0, 4, 8],
            [2, 4, 6]
        ];

        return winningCombinations.some(combo =>
            combo.every(index => this.board[index] === player)
        );
    }

    updateStatus() {
        if (this.isAIGame) {
            this.statusElement.textContent = this.currentPlayer === 'X'
                ? 'Your Turn (X)'
                : 'AI is thinking...';
        } else {
            this.statusElement.textContent = `Player ${this.currentPlayer}'s Turn`;
        }
    }

    resetGame() {
        this.board = Array(9).fill(null);
        this.currentPlayer = 'X';
        this.gameOver = false;
        this.cells.forEach(cell => {
            cell.textContent = '';
            cell.classList.remove('x', 'o', 'disabled');
        });
        this.updateStatus();
    }
}

// Initialize game when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new TicTacToe();
});
