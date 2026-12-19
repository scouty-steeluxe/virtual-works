"""Number Guessing Game.

Run the game:   python guess.py
Run the tests:  python -m unittest -v test_guess     (test_guess.py must be in the same folder)
"""
import random

LEVELS = {
    "easy": {"low": 1, "high": 50, "attempts": 10},
    "medium": {"low": 1, "high": 100, "attempts": 7},
    "hard": {"low": 1, "high": 500, "attempts": 10},
}


def get_hint(secret, guess):
    """Returns "Too High", "Too Low" or "Correct"."""
    if guess > secret:
        return "Too High"
    if guess < secret:
        return "Too Low"
    return "Correct"


def parse_guess(text, low, high):
    """Returns the guess as an int, or None if text is not a whole number from low to high.
    Letters, empty input, decimals like 12.5 and numbers outside the range all give None."""
    try:
        value = int(text.strip())
    except ValueError:
        return None
    if low <= value <= high:
        return value
    return None


def play(level, secret=None):
    """Plays one game at the given level. secret is only passed by the tests; normally it is random.
    Returns the number of valid guesses used, or None if the player ran out of attempts."""
    settings = LEVELS[level]
    low, high, attempts = settings["low"], settings["high"], settings["attempts"]
    if secret is None:
        secret = random.randint(low, high)
    used = 0
    while used < attempts:
        raw = input(f"Guess a number from {low} to {high}: ")
        guess = parse_guess(raw, low, high)
        if guess is None:
            print(f"Please enter a whole number between {low} and {high}.")
            continue
        used += 1
        hint = get_hint(secret, guess)
        print(hint)
        if hint == "Correct":
            print(f"You got it in {used} attempts!")
            return used
    print(f"Out of attempts! The number was {secret}.")
    return None


def main():
    print("Welcome to the Number Guessing Game!")
    while True:
        print("\nAvailable levels:")
        for name, info in LEVELS.items():
            print(f"  {name}: {info['low']}-{info['high']} ({info['attempts']} attempts)")
        choice = input("Choose a level: ").strip().lower()
        while choice not in LEVELS:
            choice = input("Invalid level. Choose easy, medium, or hard: ").strip().lower()
        play(choice)
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
