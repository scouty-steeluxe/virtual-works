"""Optional: a window version of Tic Tac Toe with tkinter, which comes with Python.
It reuses winner(), is_draw() and computer_move() from tictactoe.py, so finish those first.

Run:  python tictactoe_gui_starter.py
"""
import tkinter as tk

import tictactoe as ttt


class App:
    def __init__(self, root):
        self.root = root
        root.title("Tic Tac Toe")
        self.board = [ttt.EMPTY] * 9
        self.over = False
        self.status = tk.Label(root, text="Your turn (X)", font=("Segoe UI", 14))
        self.status.grid(row=0, column=0, columnspan=3, pady=8)
        self.buttons = []
        for i in range(9):
            b = tk.Button(root, text="", width=3, height=1, font=("Segoe UI", 32, "bold"), command=lambda i=i: self.play(i))
            b.grid(row=1 + i // 3, column=i % 3, padx=2, pady=2)
            self.buttons.append(b)
        tk.Button(root, text="New game", command=self.reset).grid(row=4, column=0, columnspan=3, pady=8)

    def play(self, i):
        # TODO: ignore the click if self.over is True or the square is taken
        # TODO: put "X" in self.board[i] and on self.buttons[i] (config(text="X")), then check ttt.winner and ttt.is_draw
        # TODO: if the game goes on, let the computer play ttt.computer_move(self.board, "O") and check again
        # TODO: show the result in self.status and set self.over when the game ends
        pass

    def reset(self):
        # TODO: empty the board and the buttons, set self.over = False and the status text
        pass


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
