# Tic Tac Toe

A console Tic Tac Toe game where you can play with a friend or against the computer.

## How to run it
Requirements: Python 3.10 or newer.
```
python tictactoe.py
```

## How to play
- Pick `1` for 2 players or `2` to play against the computer.
- Squares are numbered 0 to 8 on the 3x3 board.
- X goes first. You can't pick a square that is already taken.

## Tests
```
python -m unittest -v
```
```
Ran 5 tests in 0.001s

OK
```

## Sample game
```
Welcome to Tic Tac Toe!
1. Two players
2. Against computer
Choose mode (1 or 2): 2

 0 | 1 | 2
---+---+---
 3 | 4 | 5
---+---+---
 6 | 7 | 8

Player X's turn:
Pick a square (0-8): 4
Computer (O) chooses square 0
...
Player X wins!
```
Add screenshots of a win and a draw here.

## What I learned
- Storing a 3x3 board in a 9-item list and checking all 8 winning lines
- Making a simple computer player that tries to win first, then blocks, then picks randomly
