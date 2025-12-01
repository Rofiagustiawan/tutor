import tkinter as tk
from tkinter import messagebox

class ModernTicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Tic-Tac-Toe")
        self.root.configure(bg="#1e1e1e")
        self.root.resizable(False, False)

        self.turn = "X"
        self.board = [""] * 9
        self.buttons = []

        self.score_x = 0
        self.score_o = 0

        self.make_ui()


    def make_ui(self):
        title = tk.Label(
            self.root, text="TIC TAC TOE",
            font=("Segoe UI", 26, "bold"),
            bg="#1e1e1e", fg="#ffffff", pady=15
        )
        title.grid(row=0, column=0, columnspan=3)

        self.label_turn = tk.Label(
            self.root, text=f"Turn: {self.turn}",
            font=("Segoe UI", 16),
            bg="#1e1e1e", fg="#b0b0b0", pady=10
        )
        self.label_turn.grid(row=1, column=0, columnspan=3)

        # Modern color palette
        self.idle_bg = "#2b2b2b"
        self.hover_bg = "#3a3a3a"
        self.pressed_bg = "#4c4c4c"

        for i in range(9):
            btn = tk.Label(
                self.root,
                text="",
                font=("Segoe UI", 34, "bold"),
                width=4,
                height=2,
                bg=self.idle_bg,
                fg="#ffffff",
                bd=2,
                relief="ridge"
            )

            # Event bindings for hover effect
            btn.bind("<Enter>", lambda e, b=btn: self.on_hover(b))
            btn.bind("<Leave>", lambda e, b=btn: self.on_leave(b))
            btn.bind("<Button-1>", lambda e, idx=i: self.play(idx))

            row = (i // 3) + 2
            col = i % 3
            btn.grid(row=row, column=col, padx=5, pady=5)
            self.buttons.append(btn)

        self.label_score = tk.Label(
            self.root,
            text=f"Score  X: {self.score_x}  |  O: {self.score_o}",
            font=("Segoe UI", 14),
            bg="#1e1e1e",
            fg="#b0b0b0",
            pady=10
        )
        self.label_score.grid(row=5, column=0, columnspan=3)

        reset_btn = tk.Button(
            self.root,
            text="Reset Game",
            font=("Segoe UI", 12, "bold"),
            bg="#ff4d4d",
            fg="white",
            activebackground="#d93636",
            bd=0,
            pady=10,
            command=self.reset_game
        )
        reset_btn.grid(row=6, column=0, columnspan=3, sticky="ew", padx=5, pady=10)


    def on_hover(self, btn):
        if btn["text"] == "":
            btn.config(bg=self.hover_bg)

    def on_leave(self, btn):
        if btn["text"] == "":
            btn.config(bg=self.idle_bg)


    def play(self, index):
        if self.board[index] != "" or self.check_winner():
            return

        btn = self.buttons[index]
        btn.config(text=self.turn, bg=self.pressed_bg)

        self.board[index] = self.turn

        if self.check_winner():
            winner = self.turn
            if winner == "X":
                self.score_x += 1
            else:
                self.score_o += 1

            self.update_score()
            messagebox.showinfo("Winner", f"Player {winner} wins!")
            return

        if "" not in self.board:
            messagebox.showinfo("Draw", "It's a draw!")
            return

        self.turn = "O" if self.turn == "X" else "X"
        self.label_turn.config(text=f"Turn: {self.turn}")

    def check_winner(self):
        win_patterns = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]

        for pattern in win_patterns:
            a, b, c = pattern
            if (
                self.board[a] == self.board[b] ==
                self.board[c] != ""
            ):
                # highlight winner slots
                for idx in pattern:
                    self.buttons[idx].config(bg="#2ecc71")
                return True

        return False

    def update_score(self):
        self.label_score.config(
            text=f"Score  X: {self.score_x}  |  O: {self.score_o}"
        )

    def reset_game(self):
        self.turn = "X"
        self.board = [""] * 9
        self.label_turn.config(text=f"Turn: {self.turn}")

        for btn in self.buttons:
            btn.config(text="", bg=self.idle_bg)


root = tk.Tk()
game = ModernTicTacToe(root)
root.mainloop()
