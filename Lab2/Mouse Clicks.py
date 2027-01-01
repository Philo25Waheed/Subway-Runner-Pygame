import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mouse Clicks")
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    left, middle, right = pygame.mouse.get_pressed()
    screen.fill((255, 255, 255))
    if left:
        pygame.draw.circle(screen, (255, 0, 0), (200, 200), 50)
    if right:
        pygame.draw.circle(screen, (0, 0, 255), (200, 200), 50)
    pygame.display.update()
pygame.quit()
