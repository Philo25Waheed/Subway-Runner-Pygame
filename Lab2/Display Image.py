import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Display Image")

WHITE = (255, 255, 255)

player_image = pygame.image.load("D:\\2026-2027\\Computer Graphics I\\code\\Pygame lab2\\player.png")
player_image = pygame.transform.scale(player_image, (50, 50))

x = 350
y = 250

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)

    screen.blit(player_image, (x, y))

    pygame.display.update()

pygame.quit()