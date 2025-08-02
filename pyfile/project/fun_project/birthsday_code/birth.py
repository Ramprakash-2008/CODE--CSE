import pygame
import random
import sys

# ====== Get User Input ======
name = input("Enter the name of the birthday person: ")
dob = input("Enter their date of birth (e.g., 30 June): ")
wish = input("Enter your custom wish: ")

# ====== Initialize Pygame ======
pygame.init()
screen = pygame.display.set_mode((700, 500))
pygame.display.set_caption("🎂 Birthday Card")
clock = pygame.time.Clock()

# Optional music
try:
    pygame.mixer.music.load("happy_birthday.mp3")  # Put this in the same folder
    pygame.mixer.music.play(-1)
except:
    print("Music file not found. Continuing without music.")

# ====== Colors and Fonts ======
WHITE = (255, 255, 255)
COLORS = [(255,182,193), (135,206,250), (255,255,102), (186,85,211), (255,160,122)]
font_big = pygame.font.SysFont("comicsansms", 40, bold=True)
font_small = pygame.font.SysFont("arial", 24)
balloons = []

# ====== Function to create balloons ======
def create_balloon():
    x = random.randint(20, 680)
    y = 500
    color = random.choice(COLORS)
    return [x, y, color]

# ====== Main Loop ======
while True:
    screen.fill(WHITE)

    # Quit handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Create balloons randomly
    if random.randint(0, 10) == 0:
        balloons.append(create_balloon())

    # Update balloons
    for b in balloons:
        b[1] -= 2
        pygame.draw.circle(screen, b[2], (b[0], b[1]), 20)

    # Render text
    title = font_big.render(f"🎉 Happy Birthday, {name}! 🎉", True, (255, 20, 147))
    screen.blit(title, (50, 50))

    dob_text = font_small.render(f"DOB: {dob}", True, (0, 0, 0))
    screen.blit(dob_text, (270, 110))

    wish_text = font_small.render(wish, True, (0, 102, 102))
    screen.blit(wish_text, (100, 150))

    pygame.display.update()
    clock.tick(60)
