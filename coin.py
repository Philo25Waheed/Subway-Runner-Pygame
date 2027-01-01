"""
coin.py
Defines the Coin and PowerUp classes for collectible items on the tracks.
"""

import math
import pygame
import settings


class Coin:
    """A gold coin that the player can collect for bonus points."""

    def __init__(self, lane_index, y_pos, image):
        self.lane_index = lane_index
        self.x = settings.LANE_CENTERS[lane_index]
        self.y = float(y_pos)
        self.size = settings.COIN_SIZE
        self.image = image
        self.anim_timer = 0

    def update(self, scroll_speed):
        """Move the coin downward with the track and advance its animation."""
        self.y = self.y + scroll_speed
        self.anim_timer = self.anim_timer + 1

    def is_off_screen(self):
        """Return True when the coin has passed below the screen."""
        return self.y > settings.SCREEN_HEIGHT + 40

    def get_rect(self):
        """Return the collision Rect for the coin."""
        return pygame.Rect(
            int(self.x - self.size / 2),
            int(self.y - self.size / 2),
            self.size,
            self.size,
        )

    def draw(self, screen):
        """Draw the coin with a gentle pulsing width to look like it is spinning."""
        # Simple spin illusion by scaling width with a cosine wave
        spin_factor = 0.55 + 0.45 * abs(math.cos(self.anim_timer * 0.12))
        draw_w = max(8, int(self.size * spin_factor))
        draw_h = self.size

        if self.image is not None:
            scaled = pygame.transform.smoothscale(self.image, (draw_w, draw_h))
            rect = scaled.get_rect(center=(int(self.x), int(self.y)))
            screen.blit(scaled, rect)
        else:
            # Fallback coin drawn with pygame.draw
            pygame.draw.ellipse(
                screen,
                settings.YELLOW,
                (int(self.x - draw_w / 2), int(self.y - draw_h / 2), draw_w, draw_h),
            )


class PowerUp:
    """A shield orb that protects the player from one collision or for 5 seconds."""

    def __init__(self, lane_index, y_pos, image):
        self.lane_index = lane_index
        self.x = settings.LANE_CENTERS[lane_index]
        self.y = float(y_pos)
        self.size = settings.POWERUP_SIZE
        self.image = image
        self.pulse_timer = 0

    def update(self, scroll_speed):
        """Move the power-up downward and update its pulsing glow."""
        self.y = self.y + scroll_speed
        self.pulse_timer = self.pulse_timer + 1

    def is_off_screen(self):
        """Return True when the power-up has left the bottom of the screen."""
        return self.y > settings.SCREEN_HEIGHT + 40

    def get_rect(self):
        """Return the collision Rect for the power-up."""
        return pygame.Rect(
            int(self.x - self.size / 2),
            int(self.y - self.size / 2),
            self.size,
            self.size,
        )

    def draw(self, screen):
        """Draw the power-up with a pulsing teal ring."""
        aura_radius = int(self.size * 0.6 + 4 * math.sin(self.pulse_timer * 0.15))
        pygame.draw.circle(screen, settings.TEAL, (int(self.x), int(self.y)), aura_radius, 2)

        if self.image is not None:
            rect = self.image.get_rect(center=(int(self.x), int(self.y)))
            screen.blit(self.image, rect)
        else:
            pygame.draw.circle(screen, settings.TEAL, (int(self.x), int(self.y)), self.size // 2)
