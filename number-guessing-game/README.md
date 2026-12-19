# Number Guessing Game

A simple Python guessing game where the computer picks a random number and gives you hints until you guess it or run out of tries.

## How to run it
Requirements: Python 3.10 or newer.
```
python guess.py
```

## How to play
- Pick a difficulty: `easy` (1 to 50, 10 tries), `medium` (1 to 100, 7 tries), or `hard` (1 to 500, 10 tries).
- Type a number in that range. Letters, blank input, or numbers outside the range won't crash the game or waste a try.

## Tests
```
python -m unittest -v
```
```
Ran 6 tests in 0.001s

OK
```

## Sample game
```
Welcome to the Number Guessing Game!

Available levels:
  easy: 1-50 (10 attempts)
  medium: 1-100 (7 attempts)
  hard: 1-500 (10 attempts)
Choose a level: medium
Guess a number from 1 to 100: 50
Too Low
Guess a number from 1 to 100: 75
Too High
Guess a number from 1 to 100: 63
Too Low
Guess a number from 1 to 100: 69
Correct!
You got it in 4 attempts!
Play again? (y/n): n
Thanks for playing!
```

## What I learned
- How to break a program into smaller functions so it's easier to test
- Using try/except around `int()` so bad input doesn't crash the game
