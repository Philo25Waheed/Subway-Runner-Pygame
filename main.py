"""
main.py
Entry point of the Metro Dash 2D (Subway Endless Runner) game.
Initializes Pygame, creates the fixed 800x600 window, sets the title,
and runs the main game loop (events -> update -> draw) at 60 FPS.
"""

import pygame
import settings
from game import Game


def main():
    """Initialize Pygame and run the main game loop."""
    pygame.init()

    # Initialize sound mixer safely (works even if a machine has no audio device)
    try:
        pygame.mixer.init()
    except pygame.error:
        pass

    # Create the fixed-size game window and set the window title
    screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
    pygame.display.set_caption(settings.GAME_TITLE)

    # Create a Clock object to control the frame rate (60 FPS)
    clock = pygame.time.Clock()

    # Create the Game controller object
    game = Game(screen)

    # Main game loop: Events -> Update -> Draw
    while game.running:
        dt_ms = clock.tick(settings.FPS)
        events = pygame.event.get()

        game.handle_events(events)
        game.update(dt_ms)
        game.draw()

    pygame.quit()


if __name__ == "__main__":
    main()
