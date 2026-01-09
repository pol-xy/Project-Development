import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")
        self.root.configure(bg='lightgray')
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.score_x = 0
        self.score_o = 0

        # Player indicator label
        self.player_label = tk.Label(root, text="Current Player: X", font=("Arial", 16), bg='lightgray')
        self.player_label.grid(row=0, column=0, columnspan=3, pady=10)

        # Create the grid of buttons
        for i in range(3):
            for j in range(3):
                self.buttons[i][j] = tk.Button(root, text="", font=("Arial", 24), width=5, height=2, bg='lightblue',
                                               command=lambda row=i, col=j: self.make_move(row, col))
                self.buttons[i][j].grid(row=i+1, column=j)

        # Reset button
        self.reset_button = tk.Button(root, text="Reset", font=("Arial", 14), command=self.reset_game)
        self.reset_button.grid(row=4, column=0, columnspan=3, pady=10)

        # Score labels
        self.score_label_x = tk.Label(root, text="X Wins: 0", font=("Arial", 14), bg='lightgray')
        self.score_label_x.grid(row=5, column=0)
        self.score_label_o = tk.Label(root, text="O Wins: 0", font=("Arial", 14), bg='lightgray')
        self.score_label_o.grid(row=5, column=2)
    
    def make_move(self, row, col):
        if self.board[row][col] == "":
            self.board[row][col] = self.current_player
            self.buttons[row][col].config(text=self.current_player, bg='red' if self.current_player == 'X' else 'blue')
            
            if self.check_winner():
                messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
                if self.current_player == "X":
                    self.score_x += 1
                    self.score_label_x.config(text=f"X Wins: {self.score_x}")
                else:
                    self.score_o += 1
                    self.score_label_o.config(text=f"O Wins: {self.score_o}")
                self.disable_buttons()
            elif self.is_draw():
                messagebox.showinfo("Game Over", "It's a draw!")
                self.disable_buttons()
            else:
                self.current_player = "O" if self.current_player == "X" else "X"
                self.player_label.config(text=f"Current Player: {self.current_player}")
    
    def check_winner(self):
        # Check rows, columns, and diagonals
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != "":
                self.highlight_winner([(i,0), (i,1), (i,2)])
                return True
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != "":
                self.highlight_winner([(0,i), (1,i), (2,i)])
                return True
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != "":
            self.highlight_winner([(0,0), (1,1), (2,2)])
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != "":
            self.highlight_winner([(0,2), (1,1), (2,0)])
            return True
        return False
    
    def is_draw(self):
        return all(self.board[i][j] != "" for i in range(3) for j in range(3))
    
    def disable_buttons(self):
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(state="disabled")

    def highlight_winner(self, positions):
        for row, col in positions:
            self.buttons[row][col].config(bg='green')
    
    def reset_game(self):
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(text="", state="normal", bg='lightblue')
        self.player_label.config(text="Current Player: X")
        # Note: Scores are not reset on game reset, only on new game or as per user preference

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()