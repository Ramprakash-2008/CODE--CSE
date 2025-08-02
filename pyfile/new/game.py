import pygame, random, sys

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)
 
# Colors
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)

# Bird setup
bird = pygame.Rect(100, 250, 30, 30)
gravity = 0
jump_strength = -10
score = 0

# Pipes setup
pipe_width = 60
gap = 150
pipes = []

def create_pipe():
    top_height = random.randint(100, 400)
    bottom_y = top_height + gap
    top_pipe = pygame.Rect(400, 0, pipe_width, top_height)
    bottom_pipe = pygame.Rect(400, bottom_y, pipe_width, 600 - bottom_y)
    return [top_pipe, bottom_pipe]

# Game loop
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            gravity = jump_strength

    # Bird movement
    gravity += 0.5
    bird.y += int(gravity)
    pygame.draw.rect(screen, BLUE, bird)

    # Add new pipes
    if len(pipes) == 0 or pipes[-1][0].x < 250:
        pipes.append(create_pipe())

    # Move pipes and draw them
    for pipe_pair in pipes:
        for pipe in pipe_pair:
            pipe.x -= 4
            pygame.draw.rect(screen, GREEN, pipe)

    # Remove pipes that went off screen
    pipes = [pair for pair in pipes if pair[0].x + pipe_width > 0]

    # Collision detection
    for pipe_pair in pipes:
        for pipe in pipe_pair:
            if bird.colliderect(pipe):
                print("Game Over! Final Score:", score)
                pygame.quit(); sys.exit()

    # Check if bird goes out of screen
    if bird.y < 0 or bird.y > 600:
        print("Game Over! Final Score:", score)
        pygame.quit(); sys.exit()

    # Scoring
    for pipe_pair in pipes:
        if pipe_pair[0].x + pipe_width == bird.x:
            score += 1

    # Display score
    score_text = font.render(str(score), True, (0, 0, 0))
    screen.blit(score_text, (200, 20))

    # Update display and tick
    pygame.display.update()
    clock.tick(30)
