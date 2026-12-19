import random

# Rules table: key beats value
beats = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}

shortcuts = {
    "r": "rock",
    "p": "paper",
    "s": "scissors",
}

choices = ["rock", "paper", "scissors"]


def get_player_move():
    while True:
        move = input("Choose rock, paper, or scissors (r/p/s): ").strip().lower()
        if move in shortcuts:
            return shortcuts[move]
        if move in choices:
            return move
        print("Invalid input. Please type rock, paper, scissors, r, p, or s.")


def play_match():
    player_score = 0
    computer_score = 0
    round_num = 1

    print("\n--- Rock Paper Scissors (Best of 5) ---")
    print("First to 3 wins!\n")

    while player_score < 3 and computer_score < 3:
        print(f"Round {round_num} | Score -> You: {player_score}, Computer: {computer_score}")
        player = get_player_move()
        computer = random.choice(choices)

        print(f"You chose: {player} | Computer chose: {computer}")

        if player == computer:
            print("It's a tie!\n")
        elif beats[player] == computer:
            print("You win this round!\n")
            player_score += 1
        else:
            print("Computer wins this round!\n")
            computer_score += 1

        round_num += 1

    print("Final Score:")
    print(f"You: {player_score} - Computer: {computer_score}")
    if player_score > computer_score:
        print("You won the match!")
    else:
        print("Computer won the match!")


while True:
    play_match()
    again = input("\nDo you want a rematch? (y/n): ").strip().lower()
    if again != "y":
        print("Thanks for playing!")
        break
