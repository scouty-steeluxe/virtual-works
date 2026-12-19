"""Snake (pygame starter). Complete snake_logic.py first, then the TODOs here.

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
                # TODO: pygame.K_UP / K_DOWN / K_LEFT / K_RIGHT set wanted to sl.UP / sl.DOWN / sl.LEFT / sl.RIGHT
                # TODO: when game_over is True, pygame.K_r starts again: new snake, direction, food, score 0
                pass

        # 2. update
        if not game_over:
            direction = sl.change_direction(direction, wanted)
            # TODO: snake, ate, dead = sl.step(snake, direction, food)
            # TODO: if dead: game_over = True and play sounds["game_over"] (if it loaded)
            # TODO: if ate: score += 1, food = sl.place_food(snake), play sounds["eat"]

        # 3. draw
        screen.fill(COLOURS["bg"])
        # TODO: draw images["grass"] in every cell (if it loaded), then the food, then the snake:
        #       screen.blit(image, (x * CELL, y * CELL)), or pygame.draw.rect(screen, colour, (x * CELL, y * CELL, CELL, CELL))
        #       The head image faces right: pygame.transform.rotate(image, 90) faces up, 180 left, -90 down.
        draw_text(screen, font, f"Score: {score}", (screen.get_width() // 2, 20))
        if game_over:
            draw_text(screen, font, "Game over! Press R to play again", (screen.get_width() // 2, screen.get_height() // 2))
        pygame.display.flip()

        # 4. wait, so the game runs at FPS frames per second
        clock.tick(FPS)


if __name__ == "__main__":
    main()
