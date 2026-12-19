import random

# Difficulty settings: (min, max, max attempts)
levels = {
    "1": ("Easy", 1, 50, 10),
    "2": ("Medium", 1, 100, 7),
    "3": ("Hard", 1, 500, 10),
}


def play_game():
    print("Welcome to the Number Guessing Game!")
    print("Pick a difficulty:")
    print("1. Easy (1 to 50, 10 tries)")
    print("2. Medium (1 to 100, 7 tries)")
    print("3. Hard (1 to 500, 10 tries)")

    choice = input("Enter 1, 2, or 3: ").strip()
    while choice not in levels:
        choice = input("Please just enter 1, 2, or 3: ").strip()

    name, low, high, max_tries = levels[choice]
    secret = random.randint(low, high)
    tries = 0

    print(f"\nOkay, {name} mode! I'm thinking of a number between {low} and {high}.")
    print(f"You have {max_tries} tries to guess it.\n")

    while tries < max_tries:
        user_input = input(f"Guess ({low}-{high}): ").strip()

        if user_input == "":
            print("You didn't type anything. Try entering a number.")
            continue

        try:
            guess = int(user_input)
        except ValueError:
            print("That's not a number. Please type digits only.")
            continue

        if guess < low or guess > high:
            print(f"Stay inside {low} to {high}!")
            continue

        tries += 1

        if guess > secret:
            print("Too High")
        elif guess < secret:
            print("Too Low")
        else:
            if tries == 1:
                print(f"Whoa, first try! The number was {secret}!")
            else:
                print(f"Nice! You got it in {tries} attempts. The number was {secret}.")
            return

        print(f"Tries left: {max_tries - tries}\n")

    print(f"Out of tries! The number I picked was {secret}.")


while True:
    play_game()
    again = input("\nPlay again? (y/n): ").strip().lower()
    if again != "y":
        print("Thanks for playing!")
        break
