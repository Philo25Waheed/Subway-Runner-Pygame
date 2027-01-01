import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Right to Left")
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
x = 700
y = 250
speed = 5

clock = pygame.time.Clock()
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    x = x - speed

    screen.fill(WHITE)
    pygame.draw.rect(screen, YELLOW, (x, y, 100, 100))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
