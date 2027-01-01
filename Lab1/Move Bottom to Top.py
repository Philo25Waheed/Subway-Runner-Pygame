import pygame

pygame.init()

# Create Game Window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Bottom to Top")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

# Initial Position
x = 350
y = 500

# Movement Speed
speed = 5

# FPS Controller
clock = pygame.time.Clock()

# Game Loop
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update Position
    y = y - speed

    # Clear Screen
    screen.fill(WHITE)

    # Draw Rectangle
    pygame.draw.rect(screen, BLUE, (x, y, 100, 100))

    # Update Display
    pygame.display.flip()

    # Control FPS
    clock.tick(60)

pygame.quit()
