# Number Guessing Game

A simple Python guessing game where the computer picks a random number and gives you hints ("Too High" or "Too Low") until you guess it or run out of tries.

## Difficulty Levels

- **Easy:** 1 to 50 (10 tries)
- **Medium:** 1 to 100 (7 tries)
- **Hard:** 1 to 500 (10 tries)

## How to Run

Make sure you have Python installed, then run:

```bash
python number_guessing_game.py
```

## Sample Game

```text
Welcome to the Number Guessing Game!
Pick a difficulty:
1. Easy (1 to 50, 10 tries)
2. Medium (1 to 100, 7 tries)
3. Hard (1 to 500, 10 tries)
Enter 1, 2, or 3: 2

Okay, Medium mode! I'm thinking of a number between 1 and 100.
You have 7 tries to guess it.

Guess (1-100): hello
That's not a number. Please type digits only.
Guess (1-100): 
You didn't type anything. Try entering a number.
Guess (1-100): 50
Too Low
Tries left: 6

Guess (1-100): 80
Too High
Tries left: 5

Guess (1-100): 64
Nice! You got it in 3 attempts. The number was 64.

Play again? (y/n): n
Thanks for playing!
```
