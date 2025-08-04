import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Brick Breaker")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Paddle settings
paddle_width, paddle_height = 100, 10
paddle_speed = 7

# Ball settings
ball_size = 10
ball_speed_x, ball_speed_y = 4, -4

# Brick settings
brick_rows, brick_cols = 5, 7
brick_width, brick_height = WIDTH // brick_cols - 5, 30


def create_bricks():
    bricks = []
    for row in range(brick_rows):
        for col in range(brick_cols):
            brick_x = col * (brick_width + 5) + 20
            brick_y = row * (brick_height + 5) + 50
            bricks.append(pygame.Rect(brick_x, brick_y, brick_width, brick_height))
    return bricks


def display_message(text, color, size, position):
    font = pygame.font.Font(None, size)
    message = font.render(text, True, color)
    screen.blit(message, position)


def brick_breaker():
    paddle_x, paddle_y = WIDTH // 2 - paddle_width // 2, HEIGHT - 50
    ball_x, ball_y = WIDTH // 2, HEIGHT // 2
    ball_speed_x, ball_speed_y = 4, -4
    bricks = create_bricks()
    score = 0
    font = pygame.font.Font(None, 36)

    running = True
    game_over = False

    while running:
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and game_over:
                if event.key == pygame.K_r:  # Restart if 'R' is pressed
                    brick_breaker()
                if event.key == pygame.K_q:  # Quit if 'Q' is pressed
                    running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and paddle_x > 0:
            paddle_x -= paddle_speed
        if keys[pygame.K_RIGHT] and paddle_x < WIDTH - paddle_width:
            paddle_x += paddle_speed

        if not game_over:
            ball_x += ball_speed_x
            ball_y += ball_speed_y

            # Ball collision with walls
            if ball_x <= 0 or ball_x >= WIDTH - ball_size:
                ball_speed_x *= -1
            if ball_y <= 0:
                ball_speed_y *= -1

            # Ball collision with paddle
            if paddle_x < ball_x < paddle_x + paddle_width and paddle_y < ball_y < paddle_y + paddle_height:
                ball_speed_y *= -1

            # Ball collision with bricks
            for brick in bricks[:]:
                if brick.collidepoint(ball_x, ball_y):
                    bricks.remove(brick)
                    ball_speed_y *= -1
                    score += 10

            # Draw elements
            pygame.draw.rect(screen, BLUE, (paddle_x, paddle_y, paddle_width, paddle_height))
            pygame.draw.ellipse(screen, WHITE, (ball_x, ball_y, ball_size, ball_size))

            for brick in bricks:
                pygame.draw.rect(screen, RED, brick)

            # Display score
            score_text = font.render(f"Score: {score}", True, YELLOW)
            screen.blit(score_text, (10, 10))

            # Check game conditions
            if ball_y > HEIGHT:
                game_over = True

            if not bricks:
                game_over = True

        if game_over:
            screen.fill(BLACK)  # Clear screen
            display_message("Press 'R' to Restart or 'Q' to Quit", YELLOW, 50, (WIDTH // 4, HEIGHT // 2))

        pygame.display.flip()
        pygame.time.delay(20)


brick_breaker()
pygame.quit()