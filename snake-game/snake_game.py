"""Snake (pygame).

    python -m pip install pygame
    python snake_game.py
Controls: arrow keys to steer, R to play again after a game over, Esc to quit.
"""
import sys
from pathlib import Path

import pygame

import snake_logic as sl

CELL = 32          # the sprites are 32 x 32
FPS = 10           # moves per second: lower is easier
HERE = Path(__file__).parent
COLOURS = {"bg": (36, 46, 34), "snake": (88, 204, 2), "head": (46, 125, 0), "food": (229, 57, 53), "text": (240, 240, 240)}
HEAD_ANGLES = {sl.RIGHT: 0, sl.UP: 90, sl.LEFT: 180, sl.DOWN: -90}


def load_image(name):
    """Loads sprites/<name>, or returns None if it is missing (then draw coloured squares instead)."""
    try:
        return pygame.image.load(str(HERE / "sprites" / name)).convert_alpha()
    except (pygame.error, FileNotFoundError):
        return None


def load_sound(name):
    """Loads sounds/<name>, or returns None (for example on a computer without sound)."""
    try:
        return pygame.mixer.Sound(str(HERE / "sounds" / name))
    except (pygame.error, FileNotFoundError):
        return None


def draw_text(screen, font, text, centre):
    img = font.render(text, True, COLOURS["text"])
    screen.blit(img, img.get_rect(center=centre))


def main():
    pygame.init()
    screen = pygame.display.set_mode((sl.GRID_W * CELL, sl.GRID_H * CELL))
    pygame.display.set_caption("Snake")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 36)
    images = {name: load_image(name + ".png") for name in ("head", "body", "food", "grass")}
    sounds = {name: load_sound(name + ".wav") for name in ("start", "eat", "game_over")}

    snake = sl.new_snake()
    direction = sl.RIGHT
    food = sl.place_food(snake)
    score = 0
    game_over = False
    if sounds["start"]:
        sounds["start"].play()

    while True:
        # 1. events
        wanted = direction
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if game_over:
                    if event.key == pygame.K_r:
                        snake = sl.new_snake()
                        direction = sl.RIGHT
                        wanted = direction
                        food = sl.place_food(snake)
                        score = 0
                        game_over = False
                        if sounds["start"]:
                            sounds["start"].play()
                else:
                    if event.key == pygame.K_UP:
                        wanted = sl.UP
                    elif event.key == pygame.K_DOWN:
                        wanted = sl.DOWN
                    elif event.key == pygame.K_LEFT:
                        wanted = sl.LEFT
                    elif event.key == pygame.K_RIGHT:
                        wanted = sl.RIGHT

        # 2. update
        if not game_over:
            direction = sl.change_direction(direction, wanted)
            snake, ate, dead = sl.step(snake, direction, food)
            if dead:
                game_over = True
                if sounds["game_over"]:
                    sounds["game_over"].play()
            elif ate:
                score += 1
                food = sl.place_food(snake)
                if sounds["eat"]:
                    sounds["eat"].play()

        # 3. draw
        screen.fill(COLOURS["bg"])
        if images["grass"]:
            for gx in range(sl.GRID_W):
                for gy in range(sl.GRID_H):
                    screen.blit(images["grass"], (gx * CELL, gy * CELL))

        if food is not None:
            fx, fy = food
            if images["food"]:
                screen.blit(images["food"], (fx * CELL, fy * CELL))
            else:
                pygame.draw.rect(screen, COLOURS["food"], (fx * CELL, fy * CELL, CELL, CELL))

        for i, (sx, sy) in enumerate(snake):
            if i == 0:
                if images["head"]:
                    rotated = pygame.transform.rotate(images["head"], HEAD_ANGLES[direction])
                    screen.blit(rotated, (sx * CELL, sy * CELL))
                else:
                    pygame.draw.rect(screen, COLOURS["head"], (sx * CELL, sy * CELL, CELL, CELL))
            else:
                if images["body"]:
                    screen.blit(images["body"], (sx * CELL, sy * CELL))
                else:
                    pygame.draw.rect(screen, COLOURS["snake"], (sx * CELL, sy * CELL, CELL, CELL))

        draw_text(screen, font, f"Score: {score}", (screen.get_width() // 2, 20))
        if game_over:
            draw_text(screen, font, "Game over! Press R to play again", (screen.get_width() // 2, screen.get_height() // 2))
        pygame.display.flip()

        # 4. wait, so the game runs at FPS frames per second
        clock.tick(FPS)


if __name__ == "__main__":
    main()
