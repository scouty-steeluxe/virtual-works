import random

win_lines = [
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
        row = [board[j] if board[j] != " " else str(j + 1) for j in range(i, i + 3)]
        print(" " + " | ".join(row))
        if i < 6:
            print("---+---+---")
    print()


def check_winner(board, mark):
    for a, b, c in win_lines:
        if board[a] == board[b] == board[c] == mark:
            return True
    return False


def is_full(board):
    return " " not in board


def get_player_move(board, mark):
    while True:
        move = input(f"Player {mark}, pick a square (1-9): ").strip()
        if not move.isdigit():
            print("Please enter a number from 1 to 9.")
            continue
        pos = int(move) - 1
        if pos < 0 or pos > 8:
            print("That number is out of range. Pick 1 to 9.")
            continue
        if board[pos] != " ":
            print("That square is already taken. Pick another one.")
            continue
        return pos


def get_computer_move(board, ai_mark, human_mark):
    free = [i for i in range(9) if board[i] == " "]

    # 1. Win if possible
    for pos in free:
        board[pos] = ai_mark
        if check_winner(board, ai_mark):
            board[pos] = " "
            return pos
        board[pos] = " "

    # 2. Block player if they are about to win
    for pos in free:
        board[pos] = human_mark
        if check_winner(board, human_mark):
            board[pos] = " "
            return pos
        board[pos] = " "

    # 3. Otherwise pick a random free square
    return random.choice(free)


def play_game():
    print("Welcome to Tic Tac Toe!")
    print("1. Play against Computer")
    print("2. Two Players")

    mode = input("Choose mode (1 or 2): ").strip()
    while mode not in ("1", "2"):
        mode = input("Please enter 1 or 2: ").strip()

    board = [" "] * 9
    current = "X"

    while True:
        print_board(board)

        if mode == "1" and current == "O":
            pos = get_computer_move(board, "O", "X")
            print(f"Computer (O) picks square {pos + 1}")
        else:
            pos = get_player_move(board, current)

        board[pos] = current

        if check_winner(board, current):
            print_board(board)
            if mode == "1" and current == "O":
                print("Computer wins!")
            else:
                print(f"Player {current} wins!")
            break

        if is_full(board):
            print_board(board)
            print("It's a draw!")
            break

        current = "O" if current == "X" else "X"


while True:
    play_game()
    again = input("\nPlay again? (y/n): ").strip().lower()
    if again != "y":
        print("Thanks for playing!")
        break
