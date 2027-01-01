import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Move Object with Mouse")
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
x = 400
y = 300
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    x, y = pygame.mouse.get_pos()
    screen.fill(WHITE)
    pygame.draw.circle(screen, BLUE, (x, y), 25)
    pygame.display.update()
pygame.quit()