# Quiz Game

A Python quiz game that loads 32 questions from `questions.json`, shuffles them, and saves your high score to a file.

## How to run it
Requirements: Python 3.10 or newer.
```
python quiz.py
```

## How to play
- At the start it shows your saved high score.
- Each question shows numbered options. Type the option number to answer.
- At the end you get your score, percentage, and a new high score if you beat the old one.

## Tests
```
python -m unittest -v
```
```
Ran 6 tests in 0.028s

OK
```

## Sample game
```
Welcome to the Quiz Game!
High score: 0/32

Q1. What does CPU stand for?
  1. Central Processing Unit
  2. Computer Personal Unit
  3. Central Program Utility
  4. Core Processing User
Your answer: 1
Correct!
...
Final score: 26/32 (81%)
Great job!
New high score: 26/32!
```

## What I learned
- Reading questions from a JSON file instead of hardcoding them
- Handling missing or broken files when loading the saved high score
