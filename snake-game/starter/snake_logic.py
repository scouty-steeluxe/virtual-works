"""Snake logic (starter): everything the game needs, without pygame, so it can be tested.
Complete every TODO, then run:  python -m unittest -v test_snake_logic

Positions are (x, y) grid cells: x grows to the right, y grows downwards. The snake is a list of cells
and snake[0] is the head.
"""
import random

GRID_W, GRID_H = 20, 15
UP, DOWN, LEFT, RIGHT = (0, -1), (0, 1), (-1, 0), (1, 0)


def new_snake():
    """A snake of 3 cells in the middle of the grid, heading right (the head is the right-most cell)."""
    x, y = GRID_W // 2, GRID_H // 2
    return [(x, y), (x - 1, y), (x - 2, y)]


def change_direction(current, wanted):
    """Returns wanted, unless it is the exact opposite of current (a snake cannot reverse into itself)."""
    # TODO
    raise NotImplementedError("change_direction")


def step(snake, direction, food):
    """Moves the snake one cell. Returns (new_snake, ate, dead):
    - the new head is the old head plus direction;
    - ate is True when the new head is on the food: then the snake keeps its tail (it grows by one cell);
      otherwise the last cell is removed, so the length stays the same;
    - dead is True when the new head is outside the grid or on the snake's body after the move
      (the cell the tail just left is free when the snake did not eat)."""
    # TODO
    raise NotImplementedError("step")


def place_food(snake, rng=random):
    """A random cell that is not on the snake, or None if the snake fills the whole grid."""
    # TODO: build the list of free cells, then rng.choice(...)
    raise NotImplementedError("place_food")
