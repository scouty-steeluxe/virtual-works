# Rock Paper Scissors

A best-of-5 Rock Paper Scissors game where you play against the computer.

## How to run it
Requirements: Python 3.10 or newer.
```
python rps.py
```

## How to play
- Type `rock`, `paper`, or `scissors` (or just `r`, `p`, `s`).
- First person to win 3 rounds wins the match. Ties don't count toward the score.

## Tests
```
python -m unittest -v
```
```
Ran 8 tests in 0.002s

OK
```

## Sample game
```
Welcome to Rock Paper Scissors (Best of 5)!
Rock, paper or scissors? r
You chose rock, computer chose scissors -> player
Score: you 1 - 0 computer
Rock, paper or scissors? p
You chose paper, computer chose paper -> draw
Score: you 1 - 0 computer
Rock, paper or scissors? s
You chose scissors, computer chose paper -> player
Score: you 2 - 0 computer
Rock, paper or scissors? r
You chose rock, computer chose scissors -> player
Score: you 3 - 0 computer
You won the match!
Rematch? (y/n): n
Thanks for playing!
```

## What I learned
- Using a dictionary (`BEATS`) to check who wins instead of writing a bunch of if statements
- Cleaning up user input with `.strip()` and `.lower()`
