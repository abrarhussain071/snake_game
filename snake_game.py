import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600
CELL_SIZE = 20
INFO_HEIGHT = 40

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 180, 0)
DARK_GREEN = (0, 120, 0)
RED = (220, 0, 0)
YELLOW = (255, 220, 0)
GRAY = (80, 80, 80)
BLUE = (0, 120, 255)

# Game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game - Lab 13")

# Font
font = pygame.font.SysFont("arial", 28)
small_font = pygame.font.SysFont("arial", 22)

# Clock controls game speed
clock = pygame.time.Clock()


def draw_text(text, font_style, color, x, y):
    message = font_style.render(text, True, color)
    screen.blit(message, (x, y))


def create_obstacles():
    obstacles = []

    # Horizontal wall
    for x in range(200, 420, CELL_SIZE):
        obstacles.append((x, 220))

    # Vertical wall
    for y in range(320, 500, CELL_SIZE):
        obstacles.append((560, y))

    # Small wall
    for x in range(100, 220, CELL_SIZE):
        obstacles.append((x, 420))

    return obstacles


def random_position(snake_body, obstacles):
    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(INFO_HEIGHT, HEIGHT, CELL_SIZE)

        position = (x, y)

        if position not in snake_body and position not in obstacles:
            return position


def game_over_screen(score):
    screen.fill(BLACK)

    draw_text("GAME OVER", font, RED, WIDTH // 2 - 90, HEIGHT // 2 - 80)
    draw_text(f"Your Score: {score}", small_font, WHITE, WIDTH // 2 - 75, HEIGHT // 2 - 30)
    draw_text("Press R to Restart", small_font, YELLOW, WIDTH // 2 - 90, HEIGHT // 2 + 20)
    draw_text("Press Q to Quit", small_font, YELLOW, WIDTH // 2 - 75, HEIGHT // 2 + 55)

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    main_game()
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()


def main_game():
    # Snake starting position
    snake_x = 100
    snake_y = 100

    # Movement
    change_x = CELL_SIZE
    change_y = 0

    # Snake body
    snake_body = [(snake_x, snake_y)]
    snake_length = 1

    # Score
    score = 0

    # Obstacles
    obstacles = create_obstacles()

    # Fruits
    red_fruit = random_position(snake_body, obstacles)
    yellow_fruit = None

    running = True

    while running:
        # Speed rule
        if score > 100:
            speed = 20
        else:
            speed = 10

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                # Arrow key controls
                if event.key == pygame.K_LEFT and change_x == 0:
                    change_x = -CELL_SIZE
                    change_y = 0

                elif event.key == pygame.K_RIGHT and change_x == 0:
                    change_x = CELL_SIZE
                    change_y = 0

                elif event.key == pygame.K_UP and change_y == 0:
                    change_x = 0
                    change_y = -CELL_SIZE

                elif event.key == pygame.K_DOWN and change_y == 0:
                    change_x = 0
                    change_y = CELL_SIZE

        # Move snake
        snake_x += change_x
        snake_y += change_y

        # Wall collision
        if snake_x < 0 or snake_x >= WIDTH or snake_y < INFO_HEIGHT or snake_y >= HEIGHT:
            game_over_screen(score)

        # New head position
        snake_head = (snake_x, snake_y)
        snake_body.append(snake_head)

        # Keep snake length correct
        if len(snake_body) > snake_length:
            del snake_body[0]

        # Self collision
        if snake_head in snake_body[:-1]:
            game_over_screen(score)

        # Obstacle collision
        if snake_head in obstacles:
            game_over_screen(score)

        # Red fruit collision
        if snake_head == red_fruit:
            score += 10
            snake_length += 1
            red_fruit = random_position(snake_body, obstacles)

        # Yellow fruit appears after score exceeds 150
        if score > 150 and yellow_fruit is None:
            yellow_fruit = random_position(snake_body, obstacles)

        # Yellow fruit collision
        if yellow_fruit is not None and snake_head == yellow_fruit:
            score += 20
            snake_length += 2
            yellow_fruit = random_position(snake_body, obstacles)

        # Draw background
        screen.fill(BLACK)

        # Info bar
        pygame.draw.rect(screen, BLUE, [0, 0, WIDTH, INFO_HEIGHT])
        draw_text(f"Score: {score}", small_font, WHITE, 10, 8)

        if score > 100:
            draw_text("Speed: Double", small_font, WHITE, 180, 8)
        else:
            draw_text("Speed: Normal", small_font, WHITE, 180, 8)

        if score > 150:
            draw_text("Yellow Fruit: Active", small_font, WHITE, 380, 8)
        else:
            draw_text("Yellow Fruit: Locked", small_font, WHITE, 380, 8)

        # Draw red fruit
        pygame.draw.rect(screen, RED, [red_fruit[0], red_fruit[1], CELL_SIZE, CELL_SIZE])

        # Draw yellow fruit
        if yellow_fruit is not None:
            pygame.draw.rect(screen, YELLOW, [yellow_fruit[0], yellow_fruit[1], CELL_SIZE, CELL_SIZE])

        # Draw obstacles
        for obstacle in obstacles:
            pygame.draw.rect(screen, GRAY, [obstacle[0], obstacle[1], CELL_SIZE, CELL_SIZE])

        # Draw snake
        for index, block in enumerate(snake_body):
            if index == len(snake_body) - 1:
                pygame.draw.rect(screen, GREEN, [block[0], block[1], CELL_SIZE, CELL_SIZE])
            else:
                pygame.draw.rect(screen, DARK_GREEN, [block[0], block[1], CELL_SIZE, CELL_SIZE])

        pygame.display.update()
        clock.tick(speed)


# Start game
main_game()