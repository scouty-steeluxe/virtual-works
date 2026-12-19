"""Tic Tac Toe (starter). Complete every TODO, then delete the TODO comments.

Run the game:   python tictactoe.py
Run the tests:  python -m unittest -v test_tictactoe     (test_positions.json must be in the same folder)

The board is a list of 9 squares, numbered like this:
     0 | 1 | 2
    ---+---+---
     3 | 4 | 5
    ---+---+---
     6 | 7 | 8
"""
import random

EMPTY = " "

# TODO: the 8 winning lines as tuples of square numbers, for example (0, 1, 2) for the top row (winning_lines.png)
LINES = []


def print_board(board):
    # TODO: print the 3 x 3 grid; show the square number in empty squares so players know what to type
    raise NotImplementedError("print_board")


def winner(board):
    """Returns "X" or "O" if that player has a full line, otherwise None."""
    # TODO
    raise NotImplementedError("winner")


def is_draw(board):
    """True when every square is taken and nobody has won."""
    # TODO
    raise NotImplementedError("is_draw")


def free_squares(board):
    return [i for i, cell in enumerate(board) if cell == EMPTY]


def computer_move(board, me):
    """The square (0-8) for the computer, who plays `me`:
    1. win if it can, 2. otherwise block the other player's win, 3. otherwise a random free square."""
    other = "O" if me == "X" else "X"
    # TODO: for each free square, try it on a copy of the board (board.copy()) and check winner()
    raise NotImplementedError("computer_move")


def ask_square(board):
    """Asks until the player types a free square number (0-8) and returns it."""
    # TODO: refuse letters, numbers outside 0-8 and taken squares, and ask again
    raise NotImplementedError("ask_square")


def main():
    # TODO: ask for 2 players or against the computer; X starts; take turns until winner() or is_draw();
    #       print the board after every move, then the result
    raise NotImplementedError("main")


if __name__ == "__main__":
    main()
