"""Snake logic: everything the game needs, without pygame, so it can be tested.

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
    if current[0] + wanted[0] == 0 and current[1] + wanted[1] == 0:
        return current
    return wanted


def step(snake, direction, food):
    """Moves the snake one cell. Returns (new_snake, ate, dead):
    - the new head is the old head plus direction;
    - ate is True when the new head is on the food: then the snake keeps its tail (it grows by one cell);
      otherwise the last cell is removed, so the length stays the same;
    - dead is True when the new head is outside the grid or on the snake's body after the move
      (the cell the tail just left is free when the snake did not eat)."""
    head_x, head_y = snake[0]
    new_head = (head_x + direction[0], head_y + direction[1])
    ate = new_head == food
    body = snake if ate else snake[:-1]
    out_of_bounds = not (0 <= new_head[0] < GRID_W and 0 <= new_head[1] < GRID_H)
    dead = out_of_bounds or (new_head in body)
    return [new_head] + body, ate, dead


def place_food(snake, rng=random):
    """A random cell that is not on the snake, or None if the snake fills the whole grid."""
    occupied = set(snake)
    free = [
        (x, y)
        for x in range(GRID_W)
        for y in range(GRID_H)
        if (x, y) not in occupied
    ]
    if not free:
        return None
    return rng.choice(free)
