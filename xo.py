"""XO (Tic-Tac-Toe) - single file, no external dependencies.

Run:  python xo_game.py
Modes: Player vs Player, or Player vs Computer (unbeatable minimax AI).
"""
import tkinter as tk
from tkinter import messagebox

WIN_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
             (0, 3, 6), (1, 4, 7), (2, 5, 8),
             (0, 4, 8), (2, 4, 6)]


def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], (a, b, c)
    return None, None


def minimax(board, player, ai, human):
    w, _ = winner(board)
    if w == ai:
        return 1, None
    if w == human:
        return -1, None
    if all(board):
        return 0, None
    best_move = None
    best = -2 if player == ai else 2
    for i in range(9):
        if not board[i]:
            board[i] = player
            score, _ = minimax(board, human if player == ai else ai, ai, human)
            board[i] = ""
            if player == ai and score > best:
                best, best_move = score, i
            elif player == human and score < best:
                best, best_move = score, i
    return best, best_move


class XOGame:
    def __init__(self, root):
        self.root = root
        root.title("XO Game")
        root.resizable(False, False)
        root.configure(bg="#1e1e2e")

        self.vs_computer = tk.BooleanVar(value=True)
        self.scores = {"X": 0, "O": 0, "Draw": 0}

        self.status = tk.Label(root, text="", font=("Segoe UI", 16, "bold"),
                               bg="#1e1e2e", fg="#cdd6f4")
        self.status.grid(row=0, column=0, columnspan=3, pady=(12, 4))

        self.score_lbl = tk.Label(root, text="", font=("Segoe UI", 11),
                                  bg="#1e1e2e", fg="#a6adc8")
        self.score_lbl.grid(row=1, column=0, columnspan=3, pady=(0, 8))

        self.buttons = []
        for i in range(9):
            b = tk.Button(root, text="", width=5, height=2,
                          font=("Segoe UI", 32, "bold"),
                          bg="#313244", fg="#cdd6f4", activebackground="#45475a",
                          relief="flat", bd=0,
                          command=lambda i=i: self.on_click(i))
            b.grid(row=2 + i // 3, column=i % 3, padx=4, pady=4)
            self.buttons.append(b)

        bottom = tk.Frame(root, bg="#1e1e2e")
        bottom.grid(row=5, column=0, columnspan=3, pady=12)
        tk.Checkbutton(bottom, text="Play vs Computer", variable=self.vs_computer,
                       command=self.reset_scores, bg="#1e1e2e", fg="#cdd6f4",
                       selectcolor="#313244", activebackground="#1e1e2e",
                       activeforeground="#cdd6f4",
                       font=("Segoe UI", 11)).pack(side="left", padx=8)
        tk.Button(bottom, text="New Game", command=self.new_game,
                  font=("Segoe UI", 11), bg="#89b4fa", fg="#1e1e2e",
                  relief="flat", padx=10).pack(side="left", padx=8)

        self.new_game()

    # ---- game flow ----
    def new_game(self):
        self.board = [""] * 9
        self.current = "X"
        self.over = False
        for b in self.buttons:
            b.config(text="", bg="#313244", state="normal")
        self.update_labels()

    def reset_scores(self):
        self.scores = {"X": 0, "O": 0, "Draw": 0}
        self.new_game()

    def update_labels(self, text=None):
        if text is None:
            if self.vs_computer.get():
                who = "Your turn (X)" if self.current == "X" else "Computer thinking..."
            else:
                who = f"Player {self.current}'s turn"
            text = who
        self.status.config(text=text)
        self.score_lbl.config(
            text=f"X: {self.scores['X']}   O: {self.scores['O']}   Draws: {self.scores['Draw']}")

    def on_click(self, i):
        if self.over or self.board[i]:
            return
        if self.vs_computer.get() and self.current != "X":
            return
        self.play(i)
        if not self.over and self.vs_computer.get() and self.current == "O":
            self.root.after(350, self.computer_move)

    def computer_move(self):
        if self.over:
            return
        _, move = minimax(self.board, "O", "O", "X")
        if move is not None:
            self.play(move)

    def play(self, i):
        self.board[i] = self.current
        color = "#f38ba8" if self.current == "X" else "#89dceb"
        self.buttons[i].config(text=self.current, fg=color)

        w, line = winner(self.board)
        if w:
            self.over = True
            self.scores[w] += 1
            for idx in line:
                self.buttons[idx].config(bg="#a6e3a1", fg="#1e1e2e")
            self.update_labels(f"{w} wins!")
            self.root.after(300, lambda: self.ask_again(f"{w} wins!"))
        elif all(self.board):
            self.over = True
            self.scores["Draw"] += 1
            self.update_labels("It's a draw!")
            self.root.after(300, lambda: self.ask_again("It's a draw!"))
        else:
            self.current = "O" if self.current == "X" else "X"
            self.update_labels()

    def ask_again(self, msg):
        if messagebox.askyesno("Game over", f"{msg}\n\nPlay again?"):
            self.new_game()


if __name__ == "__main__":
    root = tk.Tk()
    XOGame(root)
    root.mainloop()