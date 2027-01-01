import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mouse Controls")

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    mouse_x, mouse_y = pygame.mouse.get_pos()

    screen.fill(WHITE)

    pygame.draw.circle(
        screen, BLUE, (mouse_x, mouse_y), 25
    )

    pygame.display.update()

pygame.quit()