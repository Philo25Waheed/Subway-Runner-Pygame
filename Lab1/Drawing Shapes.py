import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Drawing Shapes")

# Define Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(WHITE)

    # Draw Rectangle
    pygame.draw.rect(screen, RED, (100, 100, 200, 100))

    # Draw Circle
    pygame.draw.circle(screen, BLUE, (400, 200), 50)

    # Draw Line
    pygame.draw.line(screen, GREEN, (100, 350), (600, 450), 5)


    pygame.display.flip()
pygame.quit()