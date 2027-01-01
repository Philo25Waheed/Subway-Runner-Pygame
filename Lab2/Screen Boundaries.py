import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Screen Boundaries")

WHITE = (255, 255, 255)

player_image = pygame.image.load("D:\\2026-2027\\Computer Graphics I\\code\\Pygame lab2\\player.png")
player_image = pygame.transform.scale(player_image, (50, 50))

x = 350
y = 250
speed = 5

clock = pygame.time.Clock()
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= speed

    if keys[pygame.K_RIGHT]:
        x += speed

    if keys[pygame.K_UP]:
        y -= speed

    if keys[pygame.K_DOWN]:
        y += speed

    # Screen Boundaries
    if x < 0:
        x = 0

    if x > 750:
        x = 750

    if y < 0:
        y = 0

    if y > 550:
        y = 550

    screen.fill(WHITE)

    screen.blit(player_image, (x, y))

    pygame.display.update()

    clock.tick(60)

pygame.quit()