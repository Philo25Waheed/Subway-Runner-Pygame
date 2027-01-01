import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Move Down Continuously")

clock = pygame.time.Clock()

x = 350
y = 0
speed = 5

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move the rectangle downward
    y = y + speed

    # Return to the top when it reaches the bottom
    if y >= 600:
        y = -100

    screen.fill((255, 255, 255))

    pygame.draw.rect(screen, (255, 0, 0), (x, y, 100, 100))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()