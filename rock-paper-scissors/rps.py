"""Rock Paper Scissors.

Run the game:   python rps.py
Run the tests:  python -m unittest -v test_rps
Best of 5 here means: the first to win 3 rounds wins the match; draws are played again.
"""
import random

MOVES = ("rock", "paper", "scissors")

# What each move beats.
BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}

SHORTCUTS = {
    "r": "rock",
    "p": "paper",
    "s": "scissors",
}


def normalize(text):
    """Turns what the player typed into a move: "r", "R", " Rock " -> "rock". Returns None for anything else."""
    cleaned = text.strip().lower()
    if cleaned in SHORTCUTS:
        return SHORTCUTS[cleaned]
    if cleaned in MOVES:
        return cleaned
    return None


def computer_move():
    """A fair random move."""
    return random.choice(MOVES)


def decide(player, computer):
    """Returns "player", "computer" or "draw". Use BEATS, not a long chain of if statements."""
    if player == computer:
        return "draw"
    if BEATS[player] == computer:
        return "player"
    return "computer"


def play_match(wins_needed=3):
    """Plays rounds until someone has wins_needed wins. Returns "player" or "computer"."""
    player_wins = computer_wins = 0
    while player_wins < wins_needed and computer_wins < wins_needed:
        player = normalize(input("Rock, paper or scissors? "))
        while player is None:
            print("Invalid move. Enter rock, paper, scissors, r, p, or s.")
            player = normalize(input("Rock, paper or scissors? "))

        comp = computer_move()
        result = decide(player, comp)
        print(f"You chose {player}, computer chose {comp} -> {result}")

        if result == "player":
            player_wins += 1
        elif result == "computer":
            computer_wins += 1

        print(f"Score: you {player_wins} - {computer_wins} computer")

    return "player" if player_wins == wins_needed else "computer"


def main():
    print("Welcome to Rock Paper Scissors (Best of 5)!")
    while True:
        winner = play_match()
        if winner == "player":
            print("You won the match!")
        else:
            print("Computer won the match!")
        again = input("Rematch? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
