"""Rock Paper Scissors (starter). Complete every TODO, then delete the TODO comments.

Run the game:   python rps.py
Run the tests:  python -m unittest -v test_rps
Best of 5 here means: the first to win 3 rounds wins the match; draws are played again.
"""
import random

MOVES = ("rock", "paper", "scissors")

# What each move beats. One line per move, for example "rock": "scissors".
BEATS = {
    # TODO
}


def normalize(text):
    """Turns what the player typed into a move: "r", "R", " Rock " -> "rock". Returns None for anything else."""
    # TODO: strip spaces, lower case, accept r / p / s and the full words
    raise NotImplementedError("normalize")


def computer_move():
    """A fair random move."""
    # TODO: random.choice
    raise NotImplementedError("computer_move")


def decide(player, computer):
    """Returns "player", "computer" or "draw". Use BEATS, not a long chain of if statements."""
    # TODO
    raise NotImplementedError("decide")


def play_match(wins_needed=3):
    """Plays rounds until someone has wins_needed wins. Returns "player" or "computer"."""
    player_wins = computer_wins = 0
    # TODO: loop until someone reaches wins_needed:
    #   - ask "Rock, paper or scissors? " and use normalize(); if it is None, say so and ask again
    #   - get computer_move(), print both moves and the result of decide()
    #   - update the score (draws change nothing) and print it, for example "Score: you 2 - 1 computer"
    # TODO: return the winner of the match
    raise NotImplementedError("play_match")


def main():
    # TODO: play a match, show the final result, then ask "Rematch? (y/n)" and repeat on y
    raise NotImplementedError("main")


if __name__ == "__main__":
    main()
