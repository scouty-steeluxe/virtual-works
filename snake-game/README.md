# Snake

A Snake game made with `pygame` using sprites and sound effects, with the game logic kept in `snake_logic.py`.

## How to run it
Requirements: Python 3.10 or newer, plus `pygame`.
```
python -m pip install pygame
python snake_game.py
```

## How to play
- Use the arrow keys to move around (you can't reverse straight into yourself).
- Eat food to grow longer and get points.
- Don't hit the walls or your own body.
- Press `R` to restart after game over, or `Esc` to quit.

## Tests
```
python -m unittest -v
```
```
Ran 11 tests in 0.006s

OK
```

## Sample game
- Controls: Arrow keys to steer, `R` to restart, `Esc` to quit.
- Gameplay video (Google Drive, anyone with the link can view): (paste your link here)

## What I learned
- Keeping the game logic separate from pygame so it can be unit tested
- Placing food only on free cells and rotating the snake head sprite
