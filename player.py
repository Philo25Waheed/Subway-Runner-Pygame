"""
player.py
Defines the Player class for the top-down runner character.
Handles lane switching, smooth horizontal movement, jumping,
running animation, and shield protection.
"""

import math
import pygame
import settings


class Player:
    """Represents the runner controlled by the player."""

    def __init__(self, image):
        # Start in the middle lane (index 1 out of 0, 1, 2)
        self.lane_index = 1
        self.x = float(settings.LANE_CENTERS[self.lane_index])
        self.y = float(settings.PLAYER_Y)
        self.width = settings.PLAYER_WIDTH
        self.height = settings.PLAYER_HEIGHT
        self.image = image

        # Jumping state
        self.is_jumping = False
        self.jump_frame = 0
        self.jump_scale = 1.0

        # Running animation timer (used to animate feet)
        self.anim_timer = 0

        # Invincibility after hitting an obstacle (if player still has lives)
        self.invincible_timer = 0

        # Shield power-up state
        self.has_shield = False
        self.shield_timer = 0

    def move_left(self):
        """Switch one lane to the left if not already on the leftmost lane."""
        if self.lane_index > 0:
            self.lane_index = self.lane_index - 1

    def move_right(self):
        """Switch one lane to the right if not already on the rightmost lane."""
        if self.lane_index < len(settings.LANE_CENTERS) - 1:
            self.lane_index = self.lane_index + 1

    def jump(self):
        """Start a jump if the player is currently on the ground."""
        if not self.is_jumping:
            self.is_jumping = True
            self.jump_frame = 0
            return True
        return False

    def activate_shield(self):
        """Turn on the protective shield for a few seconds."""
        self.has_shield = True
        self.shield_timer = settings.SHIELD_DURATION_MS

    def update(self, dt_ms):
        """Update player position, jump animation, running cycle, and timers."""
        # 1. Smoothly slide toward the target lane center X
        target_x = settings.LANE_CENTERS[self.lane_index]
        diff = target_x - self.x
        if abs(diff) <= settings.LANE_SWITCH_SPEED:
            self.x = float(target_x)
        elif diff > 0:
            self.x = self.x + settings.LANE_SWITCH_SPEED
        else:
            self.x = self.x - settings.LANE_SWITCH_SPEED

        # 2. Update jump animation (smooth arc using sine wave)
        if self.is_jumping:
            self.jump_frame = self.jump_frame + 1
            progress = self.jump_frame / settings.JUMP_DURATION
            if progress >= 1.0:
                self.is_jumping = False
                self.jump_frame = 0
                self.jump_scale = 1.0
            else:
                # Grow slightly larger at the peak of the jump (top-down height effect)
                self.jump_scale = 1.0 + 0.35 * math.sin(progress * math.pi)

        # 3. Advance running animation timer
        self.anim_timer = self.anim_timer + 1

        # 4. Count down invincibility frames
        if self.invincible_timer > 0:
            self.invincible_timer = max(0, self.invincible_timer - dt_ms)

        # 5. Count down shield power-up timer
        if self.has_shield:
            self.shield_timer = self.shield_timer - dt_ms
            if self.shield_timer <= 0:
                self.has_shield = False
                self.shield_timer = 0

    def get_rect(self):
        """Return a slightly smaller hitbox Rect for fair collision detection."""
        margin_x = 10
        margin_y = 10
        rect_w = self.width - margin_x * 2
        rect_h = self.height - margin_y * 2
        return pygame.Rect(
            int(self.x - rect_w / 2),
            int(self.y - rect_h / 2),
            rect_w,
            rect_h,
        )

    def draw(self, screen):
        """Draw the player character, animated feet, shadow, and shield."""
        # Blink effect while invincible after a hit
        if self.invincible_timer > 0 and (self.invincible_timer // 100) % 2 == 0:
            return

        # Draw ground shadow (stays on the ground even when jumping)
        shadow_rect = pygame.Rect(int(self.x - 20), int(self.y - 12), 40, 36)
        pygame.draw.ellipse(screen, (20, 22, 30), shadow_rect)

        # Draw animated running shoes when on the ground
        if not self.is_jumping:
            step = math.sin(self.anim_timer * 0.35) * 7
            left_foot_y = int(self.y + 14 + step)
            right_foot_y = int(self.y + 14 - step)
            pygame.draw.ellipse(screen, settings.WHITE, (int(self.x - 14), left_foot_y, 10, 14))
            pygame.draw.ellipse(screen, settings.WHITE, (int(self.x + 4), right_foot_y, 10, 14))

        # Draw player sprite (scaled up when jumping) or fallback shapes
        draw_w = int(self.width * self.jump_scale)
        draw_h = int(self.height * self.jump_scale)
        # Shift slightly upward when jumping to enhance the leap feeling
        jump_offset_y = int((self.jump_scale - 1.0) * 35)

        if self.image is not None:
            scaled = pygame.transform.smoothscale(self.image, (draw_w, draw_h))
            draw_rect = scaled.get_rect(center=(int(self.x), int(self.y - jump_offset_y)))
            screen.blit(scaled, draw_rect)
        else:
            # Fallback drawn with pygame.draw if image is missing
            pygame.draw.circle(
                screen,
                settings.BLUE,
                (int(self.x), int(self.y - jump_offset_y)),
                draw_w // 2,
            )
            pygame.draw.circle(
                screen,
                settings.RED,
                (int(self.x), int(self.y - jump_offset_y - 4)),
                draw_w // 4,
            )

        # Draw glowing cyan shield ring if shield is active
        if self.has_shield:
            pygame.draw.circle(
                screen,
                settings.TEAL,
                (int(self.x), int(self.y - jump_offset_y)),
                int(draw_w * 0.68),
                3,
            )
