"""Tic Tac Toe.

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

LINES = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


def print_board(board):
    print()
    for i in range(0, 9, 3):
        row = [board[j] if board[j] != EMPTY else str(j) for j in range(i, i + 3)]
        print(" " + " | ".join(row))
        if i < 6:
            print("---+---+---")
    print()


def winner(board):
    """Returns "X" or "O" if that player has a full line, otherwise None."""
    for a, b, c in LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board):
    """True when every square is taken and nobody has won."""
    return winner(board) is None and len(free_squares(board)) == 0


def free_squares(board):
    return [i for i, cell in enumerate(board) if cell == EMPTY]


def computer_move(board, me):
    """The square (0-8) for the computer, who plays `me`:
    1. win if it can, 2. otherwise block the other player's win, 3. otherwise a random free square."""
    other = "O" if me == "X" else "X"
    free = free_squares(board)

    for sq in free:
        copy = board.copy()
        copy[sq] = me
        if winner(copy) == me:
            return sq

    for sq in free:
        copy = board.copy()
        copy[sq] = other
        if winner(copy) == other:
            return sq

    return random.choice(free)


def ask_square(board):
    """Asks until the player types a free square number (0-8) and returns it."""
    while True:
        raw = input("Pick a square (0-8): ").strip()
        if not raw.isdigit():
            print("Please enter a number from 0 to 8.")
            continue
        sq = int(raw)
        if not (0 <= sq <= 8):
            print("Number must be between 0 and 8.")
            continue
        if board[sq] != EMPTY:
            print("That square is already taken.")
            continue
        return sq


def main():
    print("Welcome to Tic Tac Toe!")
    print("1. Two players")
    print("2. Against computer")
    mode = input("Choose mode (1 or 2): ").strip()
    while mode not in ("1", "2"):
        mode = input("Please enter 1 or 2: ").strip()

    board = [EMPTY] * 9
    turn = "X"
    print_board(board)

    while True:
        if mode == "2" and turn == "O":
            sq = computer_move(board, "O")
            print(f"Computer (O) chooses square {sq}")
        else:
            print(f"Player {turn}'s turn:")
            sq = ask_square(board)

        board[sq] = turn
        print_board(board)

        win = winner(board)
        if win is not None:
            if mode == "2" and win == "O":
                print("Computer wins!")
            else:
                print(f"Player {win} wins!")
            break

        if is_draw(board):
            print("It's a draw!")
            break

        turn = "O" if turn == "X" else "X"


if __name__ == "__main__":
    main()
