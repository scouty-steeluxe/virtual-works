"""Tests for snake_logic.py. Put this file next to snake_logic.py and run:
    python -m unittest -v test_snake_logic"""
import random
import unittest

import snake_logic as sl

FAR = (0, 0)   # food somewhere the snake does not reach in these tests


class TestDirection(unittest.TestCase):
    def test_no_reversing(self):
        for current, opposite in [(sl.RIGHT, sl.LEFT), (sl.LEFT, sl.RIGHT), (sl.UP, sl.DOWN), (sl.DOWN, sl.UP)]:
            self.assertEqual(sl.change_direction(current, opposite), current)

    def test_turns_are_allowed(self):
        self.assertEqual(sl.change_direction(sl.RIGHT, sl.UP), sl.UP)
        self.assertEqual(sl.change_direction(sl.RIGHT, sl.DOWN), sl.DOWN)
        self.assertEqual(sl.change_direction(sl.UP, sl.LEFT), sl.LEFT)
        self.assertEqual(sl.change_direction(sl.UP, sl.UP), sl.UP)


class TestMoving(unittest.TestCase):
    def test_moves_one_cell_and_keeps_length(self):
        snake, ate, dead = sl.step([(5, 5), (4, 5), (3, 5)], sl.RIGHT, FAR)
        self.assertEqual(snake, [(6, 5), (5, 5), (4, 5)])
        self.assertFalse(ate)
        self.assertFalse(dead)

    def test_grows_only_when_eating(self):
        snake, ate, dead = sl.step([(5, 5), (4, 5), (3, 5)], sl.RIGHT, (6, 5))
        self.assertTrue(ate)
        self.assertFalse(dead)
        self.assertEqual(snake, [(6, 5), (5, 5), (4, 5), (3, 5)])
        snake, ate, _ = sl.step(snake, sl.DOWN, FAR)
        self.assertFalse(ate)
        self.assertEqual(len(snake), 4)

    def test_turning(self):
        snake, _, dead = sl.step([(5, 5), (4, 5), (3, 5)], sl.UP, FAR)
        self.assertEqual(snake[0], (5, 4))
        self.assertFalse(dead)


class TestCollisions(unittest.TestCase):
    def test_walls(self):
        right, bottom = sl.GRID_W - 1, sl.GRID_H - 1
        for snake, direction in [([(right, 3), (right - 1, 3)], sl.RIGHT), ([(0, 3), (1, 3)], sl.LEFT),
                                 ([(4, 0), (4, 1)], sl.UP), ([(4, bottom), (4, bottom - 1)], sl.DOWN)]:
            with self.subTest(head=snake[0], direction=direction):
                self.assertTrue(sl.step(snake, direction, FAR)[2])

    def test_hitting_itself(self):
        snake = [(5, 5), (6, 5), (6, 6), (5, 6), (4, 6), (4, 5), (4, 4)]   # head at (5, 5), body all around
        self.assertTrue(sl.step(snake, sl.DOWN, FAR)[2])

    def test_following_the_tail_is_allowed(self):
        snake = [(1, 1), (2, 1), (2, 2), (1, 2)]   # a 2 x 2 loop: moving down enters the cell the tail leaves
        self.assertFalse(sl.step(snake, sl.DOWN, FAR)[2])


class TestFood(unittest.TestCase):
    def test_never_on_the_snake(self):
        snake = [(x, 7) for x in range(sl.GRID_W)] + [(x, 8) for x in range(sl.GRID_W)]
        rng = random.Random(5)
        for _ in range(300):
            food = sl.place_food(snake, rng)
            self.assertNotIn(food, snake)
            self.assertTrue(0 <= food[0] < sl.GRID_W and 0 <= food[1] < sl.GRID_H)

    def test_last_free_cell_and_full_grid(self):
        cells = [(x, y) for y in range(sl.GRID_H) for x in range(sl.GRID_W)]
        self.assertEqual(sl.place_food(cells[1:]), cells[0])
        self.assertIsNone(sl.place_food(cells))

    def test_new_snake(self):
        snake = sl.new_snake()
        self.assertEqual(len(snake), 3)
        self.assertEqual(len(set(snake)), 3)
        for (x1, y1), (x2, y2) in zip(snake, snake[1:]):
            self.assertEqual(abs(x1 - x2) + abs(y1 - y2), 1, "each cell touches the next one")


if __name__ == "__main__":
    unittest.main(verbosity=2)
