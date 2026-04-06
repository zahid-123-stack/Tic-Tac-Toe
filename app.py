import tkinter as tk
from tkinter import messagebox
from enum import Enum
import random

class Player(Enum):
    X = "X"
    O = "O"

class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        self.root.config(bg="#f0f0f0")
        
        self.board = [None] * 9
        self.current_player = Player.X
        self.game_over = False
        self.is_ai_game = False
        self.buttons = []
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Title
        title_frame = tk.Frame(self.root, bg="#667eea")
        title_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            title_frame, 
            text="Tic Tac Toe", 
            font=("Arial", 32, "bold"),
            bg="#667eea",
            fg="white",
            pady=20
        )
        title_label.pack()
        
        # Mode selection
        mode_frame = tk.Frame(self.root, bg="#f0f0f0")
        mode_frame.pack(pady=15)
        
        tk.Label(mode_frame, text="Game Mode:", font=("Arial", 12), bg="#f0f0f0").pack(side=tk.LEFT, padx=5)
        
        self.mode_var = tk.StringVar(value="pvp")
        
        pvp_radio = tk.Radiobutton(
            mode_frame, 
            text="Player vs Player", 
            variable=self.mode_var, 
            value="pvp",
            command=self.change_mode,
            font=("Arial", 11),
            bg="#f0f0f0"
        )
        pvp_radio.pack(side=tk.LEFT, padx=10)
        
        pvai_radio = tk.Radiobutton(
            mode_frame, 
            text="Player vs AI", 
            variable=self.mode_var, 
            value="pvai",
            command=self.change_mode,
            font=("Arial", 11),
            bg="#f0f0f0"
        )
        pvai_radio.pack(side=tk.LEFT, padx=10)
        
        # Status label
        self.status_label = tk.Label(
            self.root, 
            text="Player X's Turn", 
            font=("Arial", 14, "bold"),
            bg="#f0f0f0",
            fg="#333"
        )
        self.status_label.pack(pady=10)
        
        # Game board
        board_frame = tk.Frame(self.root, bg="#f0f0f0")
        board_frame.pack(pady=20)
        
        for i in range(9):
            btn = tk.Button(
                board_frame,
                text="",
                font=("Arial", 24, "bold"),
                width=6,
                height=3,
                bg="white",
                fg="#667eea",
                activebackground="#e8e8e8",
                command=lambda idx=i: self.on_cell_click(idx),
                relief=tk.RAISED,
                bd=2
            )
            btn.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.buttons.append(btn)
        
        # Reset button
        reset_btn = tk.Button(
            self.root,
            text="Reset Game",
            font=("Arial", 12, "bold"),
            bg="#667eea",
            fg="white",
            padx=20,
            pady=10,
            command=self.reset_game,
            activebackground="#764ba2"
        )
        reset_btn.pack(pady=20)
    
    def change_mode(self):
        """Change game mode and reset"""
        self.is_ai_game = self.mode_var.get() == "pvai"
        self.reset_game()
    
    def on_cell_click(self, index):
        """Handle cell click"""
        if self.board[index] is not None or self.game_over:
            return
        
        if self.is_ai_game and self.current_player == Player.O:
            return
        
        self.make_move(index, self.current_player)
        
        if not self.game_over and self.is_ai_game and self.current_player == Player.O:
            self.root.after(500, self.ai_move)
    
    def make_move(self, index, player):
        """Make a move on the board"""
        self.board[index] = player
        self.buttons[index].config(text=player.value)
        
        if player == Player.X:
            self.buttons[index].config(fg="#667eea")
        else:
            self.buttons[index].config(fg="#764ba2")
        
        self.buttons[index].config(state=tk.DISABLED)
        
        if self.check_win(player):
            self.status_label.config(text=f"🎉 Player {player.value} Wins!")
            self.game_over = True
            self.disable_all_buttons()
        elif all(cell is not None for cell in self.board):
            self.status_label.config(text="🤝 It's a Draw!")
            self.game_over = True
        else:
            self.current_player = Player.O if player == Player.X else Player.X
            self.update_status()
    
    def ai_move(self):
        """AI makes a move"""
        available_moves = [i for i in range(9) if self.board[i] is None]
        
        if not available_moves:
            return
        
        # Try to win
        for move in available_moves:
            self.board[move] = Player.O
            if self.check_win(Player.O):
                self.board[move] = None
                self.make_move(move, Player.O)
                return
            self.board[move] = None
        
        # Try to block player's winning move
        for move in available_moves:
            self.board[move] = Player.X
            if self.check_win(Player.X):
                self.board[move] = None
                self.make_move(move, Player.O)
                return
            self.board[move] = None
        
        # Prefer center
        if 4 in available_moves:
            self.make_move(4, Player.O)
            return
        
        # Prefer corners
        corners = [i for i in [0, 2, 6, 8] if i in available_moves]
        if corners:
            self.make_move(random.choice(corners), Player.O)
            return
        
        # Random move
        self.make_move(random.choice(available_moves), Player.O)
    
    def check_win(self, player):
        """Check if player has won"""
        winning_combinations = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8],
            [0, 3, 6],
            [1, 4, 7],
            [2, 5, 8],
            [0, 4, 8],
            [2, 4, 6]
        ]
        
        return any(
            all(self.board[i] == player for i in combo)
            for combo in winning_combinations
        )
    
    def update_status(self):
        """Update status label"""
        if self.is_ai_game:
            if self.current_player == Player.X:
                self.status_label.config(text="Your Turn (X)")
            else:
                self.status_label.config(text="AI is thinking...")
        else:
            self.status_label.config(text=f"Player {self.current_player.value}'s Turn")
    
    def disable_all_buttons(self):
        """Disable all buttons"""
        for btn in self.buttons:
            btn.config(state=tk.DISABLED)
    
    def reset_game(self):
        """Reset the game"""
        self.board = [None] * 9
        self.current_player = Player.X
        self.game_over = False
        
        for btn in self.buttons:
            btn.config(text="", state=tk.NORMAL, bg="white")
        
        self.update_status()

def main():
    root = tk.Tk()
    app = TicTacToeApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
