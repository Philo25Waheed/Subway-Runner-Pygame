"""
obstacle.py
Defines the Obstacle class for trains and track barriers.
Obstacles spawn above the top of the screen and move downward toward the player.
"""

import pygame
import settings


class Obstacle:
    """Represents a subway train or a low track barrier."""

    def __init__(self, lane_index, obstacle_type, image, y_offset=0):
        self.lane_index = lane_index
        self.obstacle_type = obstacle_type  # "train" or "barrier"
        self.image = image
        self.x = settings.LANE_CENTERS[lane_index]

        if self.obstacle_type == "train":
            self.width = settings.TRAIN_WIDTH
            self.height = settings.TRAIN_HEIGHT
            self.extra_speed = 2.0  # Trains move toward the player faster than barriers
            self.can_jump_over = False
        else:
            self.width = settings.BARRIER_WIDTH
            self.height = settings.BARRIER_HEIGHT
            self.extra_speed = 0.0
            self.can_jump_over = True

        # Start just above the top edge of the screen
        self.y = float(-self.height - y_offset)

    def update(self, scroll_speed):
        """Move the obstacle downward along its lane."""
        self.y = self.y + scroll_speed + self.extra_speed

    def is_off_screen(self):
        """Return True when the obstacle has completely left the bottom of the screen."""
        return self.y > settings.SCREEN_HEIGHT + 40

    def get_rect(self):
        """Return a slightly inset Rect for fair collision detection."""
        margin_x = 6
        margin_y = 6
        return pygame.Rect(
            int(self.x - self.width / 2 + margin_x),
            int(self.y + margin_y),
            self.width - margin_x * 2,
            self.height - margin_y * 2,
        )

    def draw(self, screen):
        """Draw the obstacle sprite and extra Pygame shape details."""
        if self.obstacle_type == "train":
            # Draw subtle headlight cones in front of the train using pygame.draw
            left_beam = [
                (int(self.x - 24), int(self.y + self.height - 6)),
                (int(self.x - 42), int(self.y + self.height + 42)),
                (int(self.x - 6), int(self.y + self.height + 42)),
            ]
            right_beam = [
                (int(self.x + 24), int(self.y + self.height - 6)),
                (int(self.x + 6), int(self.y + self.height + 42)),
                (int(self.x + 42), int(self.y + self.height + 42)),
            ]
            pygame.draw.polygon(screen, (72, 74, 58), left_beam)
            pygame.draw.polygon(screen, (72, 74, 58), right_beam)

        if self.image is not None:
            draw_rect = self.image.get_rect(midtop=(int(self.x), int(self.y)))
            screen.blit(self.image, draw_rect)
        else:
            # Fallback shape drawn with pygame.draw if image is missing
            color = settings.RED if self.obstacle_type == "train" else settings.ORANGE
            rect = pygame.Rect(
                int(self.x - self.width / 2),
                int(self.y),
                self.width,
                self.height,
            )
            pygame.draw.rect(screen, color, rect, border_radius=8)
            pygame.draw.rect(screen, settings.WHITE, rect, 2, border_radius=8)
