import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Top to Bottom")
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
    y = y + speed

    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, (x, y, 100, 100))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
