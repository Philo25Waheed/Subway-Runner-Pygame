import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Up and Down Movement")

WHITE = (255, 255, 255)
RED = (255, 0, 0)

x = 350
y = 0

speed = 5
clock = pygame.time.Clock()

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update Position
    y += speed

    # Change Direction
    if y + 100 >= 600 or y <= 0:
        speed = -speed

    # Clear Screen
    screen.fill(WHITE)

    # Draw Rectangle
    pygame.draw.rect(screen, RED, (x, y, 100, 100))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()