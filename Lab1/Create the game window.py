
import pygame

# Initialize Pygame
pygame.init()

# Create the game window
screen = pygame.display.set_mode((800, 600))

# Set the window title
pygame.display.set_caption("My First Pygame Window")

# Game Loop
running = True

while running:

    # Handle Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
    screen.fill((255,0,0))
    pygame.display.flip()  # Update the display
# Quit Pygame

pygame.quit()

