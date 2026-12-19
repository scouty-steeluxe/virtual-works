"""Number Guessing Game (starter). Complete every TODO, then delete the TODO comments.

Run the game:   python guess.py
Run the tests:  python -m unittest -v test_guess     (test_guess.py must be in the same folder)
"""
import random

# One entry per difficulty level. Each level needs its own range and attempt limit, for example:
#     "easy": {"low": 1, "high": 50, "attempts": 10},
LEVELS = {
    # TODO: add at least two levels (see fair_attempts.md for sensible attempt limits)
}


def get_hint(secret, guess):
    """Returns "Too High", "Too Low" or "Correct"."""
    # TODO
    raise NotImplementedError("get_hint")


def parse_guess(text, low, high):
    """Returns the guess as an int, or None if text is not a whole number from low to high.
    Letters, empty input, decimals like 12.5 and numbers outside the range all give None."""
    # TODO: use int() inside try / except ValueError, then check the range
    raise NotImplementedError("parse_guess")


def play(level, secret=None):
    """Plays one game at the given level. secret is only passed by the tests; normally it is random.
    Returns the number of valid guesses used, or None if the player ran out of attempts."""
    settings = LEVELS[level]
    low, high, attempts = settings["low"], settings["high"], settings["attempts"]
    if secret is None:
        secret = random.randint(low, high)
    used = 0
    # TODO: loop while used < attempts:
    #   - ask with input(f"Guess a number from {low} to {high}: ")
    #   - parse it with parse_guess(); if it is None, print a short message and ask again (do not count it)
    #   - count the guess, print get_hint(); on "Correct" print the number of attempts and return used
    # TODO: when the attempts run out, print the secret number and return None
    raise NotImplementedError("play")


def main():
    # TODO: show the levels, ask which one to play (accept the name in any case), call play(),
    #       then ask "Play again? (y/n)"
    raise NotImplementedError("main")


if __name__ == "__main__":
    main()
