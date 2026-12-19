import random
import sys
import pygame

# Grid and window settings
CELL_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20
SCREEN_WIDTH = CELL_SIZE * GRID_WIDTH
SCREEN_HEIGHT = CELL_SIZE * GRID_HEIGHT
FPS = 10

BLACK = (20, 20, 20)
GREEN = (50, 200, 80)
DARK_GREEN = (35, 150, 60)
RED = (220, 60, 60)
WHITE = (240, 240, 240)

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

OPPOSITE = {
    UP: DOWN,
    DOWN: UP,
    LEFT: RIGHT,
    RIGHT: LEFT,
}


def random_food(snake):
    free_cells = [
        (x, y)
        for x in range(GRID_WIDTH)
        for y in range(GRID_HEIGHT)
        if (x, y) not in snake
    ]
    return random.choice(free_cells)


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Snake Game")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 30)
    big_font = pygame.font.SysFont(None, 48)

    def reset_game():
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2
        snake = [(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)]
        direction = RIGHT
        food = random_food(snake)
        return snake, direction, food, 0, False

    snake, direction, food, score, game_over = reset_game()

    while True:
        next_direction = direction

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if game_over:
                    if event.key == pygame.K_r:
                        snake, direction, food, score, game_over = reset_game()
                        next_direction = direction
                    elif event.key in (pygame.K_q, pygame.K_ESCAPE):
                        pygame.quit()
                        sys.exit()
                else:
                    if event.key == pygame.K_UP and direction != OPPOSITE[UP]:
                        next_direction = UP
                    elif event.key == pygame.K_DOWN and direction != OPPOSITE[DOWN]:
                        next_direction = DOWN
                    elif event.key == pygame.K_LEFT and direction != OPPOSITE[LEFT]:
                        next_direction = LEFT
                    elif event.key == pygame.K_RIGHT and direction != OPPOSITE[RIGHT]:
                        next_direction = RIGHT

        if not game_over:
            direction = next_direction
            head_x, head_y = snake[0]
            dx, dy = direction
            new_head = (head_x + dx, head_y + dy)

            # Check wall or self collision
            hit_wall = (
                new_head[0] < 0
                or new_head[0] >= GRID_WIDTH
                or new_head[1] < 0
                or new_head[1] >= GRID_HEIGHT
            )
            if hit_wall or new_head in snake:
                game_over = True
            else:
                snake.insert(0, new_head)
                if new_head == food:
                    score += 1
                    food = random_food(snake)
                else:
                    snake.pop()

        # Draw everything
        screen.fill(BLACK)

        # Food
        fx, fy = food
        pygame.draw.rect(
            screen, RED, (fx * CELL_SIZE, fy * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )

        # Snake
        for i, (sx, sy) in enumerate(snake):
            color = GREEN if i == 0 else DARK_GREEN
            pygame.draw.rect(
                screen, color, (sx * CELL_SIZE, sy * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            )

        # Score
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        if game_over:
            over_text = big_font.render("Game Over!", True, RED)
            info_text = font.render(
                f"Final Score: {score}  |  Press R to Restart or Q to Quit", True, WHITE
            )
            screen.blit(
                over_text,
                over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20)),
            )
            screen.blit(
                info_text,
                info_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20)),
            )

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()
