"""
game.py
Contains the main Game class that manages game states (MENU, PLAYING, PAUSED, GAME_OVER),
asset loading, event handling, spawning, collision detection, scoring, and drawing.
"""

import random
import pygame
import settings
from player import Player
from obstacle import Obstacle
from coin import Coin, PowerUp


class Game:
    """Manages the entire Subway Endless Runner game."""

    def __init__(self, screen):
        self.screen = screen
        self.running = True
        self.state = "MENU"

        # Fonts for displaying text (Requirement #5: pygame.font)
        self.title_font = pygame.font.SysFont("arial", 48, bold=True)
        self.heading_font = pygame.font.SysFont("arial", 30, bold=True)
        self.hud_font = pygame.font.SysFont("arial", 22, bold=True)
        self.small_font = pygame.font.SysFont("arial", 18)

        # Load images and sounds
        self.images = {}
        self.sounds = {}
        self.load_assets()

        # Game objects and counters
        self.player = Player(self.images.get("player"))
        self.obstacles = []
        self.coins = []
        self.powerups = []

        self.score = 0
        self.coin_count = 0
        self.high_score = 0
        self.lives = settings.MAX_LIVES
        self.scroll_speed = settings.BASE_SCROLL_SPEED
        self.track_offset = 0.0

        # Spawn timers (in milliseconds)
        self.obstacle_timer = 0
        self.coin_timer = 0
        self.powerup_timer = 0

        # Clickable UI button rectangles
        self.start_btn = pygame.Rect(290, 320, 220, 52)
        self.menu_exit_btn = pygame.Rect(290, 390, 220, 48)
        self.pause_btn = pygame.Rect(685, 12, 100, 34)
        self.resume_btn = pygame.Rect(290, 270, 220, 50)
        self.pause_restart_btn = pygame.Rect(290, 335, 220, 48)
        self.restart_btn = pygame.Rect(290, 355, 220, 50)
        self.gameover_menu_btn = pygame.Rect(290, 420, 220, 46)
        self.gameover_exit_btn = pygame.Rect(290, 480, 220, 46)

    def load_image(self, path, size=None):
        """Safely load an image from disk and optionally resize it."""
        try:
            img = pygame.image.load(path).convert_alpha()
            if size is not None:
                img = pygame.transform.smoothscale(img, size)
            return img
        except pygame.error:
            return None

    def load_sound(self, path):
        """Safely load a WAV sound effect if pygame.mixer is available."""
        try:
            if pygame.mixer.get_init() is not None:
                return pygame.mixer.Sound(path)
        except pygame.error:
            return None
        return None

    def load_assets(self):
        """Load all image and sound files defined in settings.py."""
        self.images["player"] = self.load_image(
            settings.PLAYER_IMAGE_PATH, (settings.PLAYER_WIDTH, settings.PLAYER_HEIGHT)
        )
        self.images["train"] = self.load_image(
            settings.TRAIN_IMAGE_PATH, (settings.TRAIN_WIDTH, settings.TRAIN_HEIGHT)
        )
        self.images["barrier"] = self.load_image(
            settings.BARRIER_IMAGE_PATH, (settings.BARRIER_WIDTH, settings.BARRIER_HEIGHT)
        )
        self.images["coin"] = self.load_image(
            settings.COIN_IMAGE_PATH, (settings.COIN_SIZE, settings.COIN_SIZE)
        )
        self.images["powerup"] = self.load_image(
            settings.POWERUP_IMAGE_PATH, (settings.POWERUP_SIZE, settings.POWERUP_SIZE)
        )
        self.images["background"] = self.load_image(
            settings.BACKGROUND_IMAGE_PATH, (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
        )

        self.sounds["coin"] = self.load_sound(settings.COIN_SOUND_PATH)
        self.sounds["jump"] = self.load_sound(settings.JUMP_SOUND_PATH)
        self.sounds["crash"] = self.load_sound(settings.CRASH_SOUND_PATH)
        self.sounds["powerup"] = self.load_sound(settings.POWERUP_SOUND_PATH)

    def play_sound(self, name):
        """Play a sound effect by name if it was loaded."""
        sound = self.sounds.get(name)
        if sound is not None:
            sound.play()

    def reset_game(self):
        """Reset all gameplay variables to start a fresh run."""
        self.player = Player(self.images.get("player"))
        self.obstacles = []
        self.coins = []
        self.powerups = []
        self.score = 0
        self.coin_count = 0
        self.lives = settings.MAX_LIVES
        self.scroll_speed = settings.BASE_SCROLL_SPEED
        self.obstacle_timer = 0
        self.coin_timer = 0
        self.powerup_timer = 0

    def handle_events(self, events):
        """Process keyboard and mouse events based on the current game state."""
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
                return

            if event.type == pygame.KEYDOWN:
                self.handle_key_down(event.key)

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.handle_mouse_click(event.pos)

    def handle_key_down(self, key):
        """Handle keyboard presses for MENU, PLAYING, PAUSED, and GAME_OVER."""
        if self.state == "MENU":
            if key == pygame.K_RETURN or key == pygame.K_SPACE:
                self.reset_game()
                self.state = "PLAYING"
            elif key == pygame.K_ESCAPE:
                self.running = False

        elif self.state == "PLAYING":
            if key == pygame.K_LEFT or key == pygame.K_a:
                self.player.move_left()
            elif key == pygame.K_RIGHT or key == pygame.K_d:
                self.player.move_right()
            elif key == pygame.K_UP or key == pygame.K_w or key == pygame.K_SPACE:
                if self.player.jump():
                    self.play_sound("jump")
            elif key == pygame.K_p:
                self.state = "PAUSED"

        elif self.state == "PAUSED":
            if key == pygame.K_p or key == pygame.K_SPACE:
                self.state = "PLAYING"
            elif key == pygame.K_r:
                self.reset_game()
                self.state = "PLAYING"
            elif key == pygame.K_ESCAPE:
                self.state = "MENU"

        elif self.state == "GAME_OVER":
            if key == pygame.K_r or key == pygame.K_RETURN:
                self.reset_game()
                self.state = "PLAYING"
            elif key == pygame.K_m:
                self.state = "MENU"
            elif key == pygame.K_ESCAPE:
                self.running = False

    def handle_mouse_click(self, pos):
        """Handle left mouse clicks on UI buttons."""
        if self.state == "MENU":
            if self.start_btn.collidepoint(pos):
                self.reset_game()
                self.state = "PLAYING"
            elif self.menu_exit_btn.collidepoint(pos):
                self.running = False

        elif self.state == "PLAYING":
            if self.pause_btn.collidepoint(pos):
                self.state = "PAUSED"

        elif self.state == "PAUSED":
            if self.resume_btn.collidepoint(pos):
                self.state = "PLAYING"
            elif self.pause_restart_btn.collidepoint(pos):
                self.reset_game()
                self.state = "PLAYING"

        elif self.state == "GAME_OVER":
            if self.restart_btn.collidepoint(pos):
                self.reset_game()
                self.state = "PLAYING"
            elif self.gameover_menu_btn.collidepoint(pos):
                self.state = "MENU"
            elif self.gameover_exit_btn.collidepoint(pos):
                self.running = False

    def spawn_obstacles(self):
        """
        Spawn 1 or 2 obstacles in random lanes.
        Always leaves at least 1 of the 3 lanes open so the player is never trapped.
        """
        available_lanes = [0, 1, 2]
        random.shuffle(available_lanes)

        # Choose 1 obstacle most of the time, or 2 obstacles as speed increases
        count = 1
        if self.scroll_speed > 6.5 and random.random() < 0.45:
            count = 2

        for i in range(count):
            lane = available_lanes[i]
            if random.random() < 0.45:
                obs_type = "train"
                img = self.images.get("train")
            else:
                obs_type = "barrier"
                img = self.images.get("barrier")
            self.obstacles.append(Obstacle(lane, obs_type, img))

    def spawn_coins(self):
        """Spawn a small row of coins in a lane that is clear at the top."""
        lane = random.randint(0, 2)
        # Check if an obstacle is near the top in this lane
        for obs in self.obstacles:
            if obs.lane_index == lane and obs.y < 140:
                return

        coin_img = self.images.get("coin")
        num_coins = random.randint(2, 4)
        for i in range(num_coins):
            y_pos = -40 - (i * 46)
            self.coins.append(Coin(lane, y_pos, coin_img))

    def spawn_powerup(self):
        """Spawn a shield power-up in a random lane."""
        lane = random.randint(0, 2)
        pwr_img = self.images.get("powerup")
        self.powerups.append(PowerUp(lane, -50, pwr_img))

    def update(self, dt_ms):
        """Update all game objects, collisions, and score when state is PLAYING."""
        if self.state != "PLAYING":
            return

        # Gradually increase scroll speed up to MAX_SCROLL_SPEED
        if self.scroll_speed < settings.MAX_SCROLL_SPEED:
            self.scroll_speed = min(
                settings.MAX_SCROLL_SPEED,
                self.scroll_speed + settings.SPEED_INCREMENT,
            )

        # Scroll track sleepers smoothly
        self.track_offset = (self.track_offset + self.scroll_speed) % 50

        # Increase distance score over time
        self.score = self.score + 1

        # Update player
        self.player.update(dt_ms)

        # Spawn obstacles faster as speed increases
        self.obstacle_timer = self.obstacle_timer + dt_ms
        current_spawn_ms = max(620, int(settings.OBSTACLE_SPAWN_MS - (self.scroll_speed - 5.0) * 65))
        if self.obstacle_timer >= current_spawn_ms:
            self.obstacle_timer = 0
            self.spawn_obstacles()

        # Spawn coins
        self.coin_timer = self.coin_timer + dt_ms
        if self.coin_timer >= settings.COIN_SPAWN_MS:
            self.coin_timer = 0
            self.spawn_coins()

        # Spawn shield power-ups
        self.powerup_timer = self.powerup_timer + dt_ms
        if self.powerup_timer >= settings.POWERUP_SPAWN_MS:
            self.powerup_timer = 0
            self.spawn_powerup()

        # Update obstacles and remove off-screen ones
        active_obstacles = []
        for obs in self.obstacles:
            obs.update(self.scroll_speed)
            if not obs.is_off_screen():
                active_obstacles.append(obs)
        self.obstacles = active_obstacles

        # Update coins and remove off-screen ones
        active_coins = []
        for coin in self.coins:
            coin.update(self.scroll_speed)
            if not coin.is_off_screen():
                active_coins.append(coin)
        self.coins = active_coins

        # Update power-ups and remove off-screen ones
        active_powerups = []
        for pwr in self.powerups:
            pwr.update(self.scroll_speed)
            if not pwr.is_off_screen():
                active_powerups.append(pwr)
        self.powerups = active_powerups

        # Check collisions
        self.check_collisions()

    def check_collisions(self):
        """Check collisions between the player, coins, power-ups, and obstacles."""
        player_rect = self.player.get_rect()

        # 1. Coin collection
        remaining_coins = []
        for coin in self.coins:
            if player_rect.colliderect(coin.get_rect()):
                self.coin_count = self.coin_count + 1
                self.score = self.score + 10
                self.play_sound("coin")
            else:
                remaining_coins.append(coin)
        self.coins = remaining_coins

        # 2. Power-up collection
        remaining_powerups = []
        for pwr in self.powerups:
            if player_rect.colliderect(pwr.get_rect()):
                self.player.activate_shield()
                self.play_sound("powerup")
            else:
                remaining_powerups.append(pwr)
        self.powerups = remaining_powerups

        # 3. Obstacle collisions
        remaining_obstacles = []
        for obs in self.obstacles:
            if player_rect.colliderect(obs.get_rect()):
                # Jumping clears low barriers safely
                if obs.can_jump_over and self.player.is_jumping:
                    remaining_obstacles.append(obs)
                    continue

                # Ignore if player is briefly invincible after a previous hit
                if self.player.invincible_timer > 0:
                    remaining_obstacles.append(obs)
                    continue

                # Shield absorbs the crash
                if self.player.has_shield:
                    self.player.has_shield = False
                    self.player.shield_timer = 0
                    self.player.invincible_timer = 1200
                    self.play_sound("crash")
                    continue

                # Otherwise lose 1 life
                self.lives = self.lives - 1
                self.player.invincible_timer = 1500
                self.play_sound("crash")

                if self.lives <= 0:
                    if self.score > self.high_score:
                        self.high_score = self.score
                    self.state = "GAME_OVER"
                    return
            else:
                remaining_obstacles.append(obs)
        self.obstacles = remaining_obstacles

    def draw_tracks(self):
        """Draw the subway background, scrolling wooden sleepers, and steel rails."""
        bg = self.images.get("background")
        if bg is not None:
            self.screen.blit(bg, (0, 0))
        else:
            self.screen.fill(settings.DARK_BG)
            pygame.draw.rect(self.screen, settings.PLATFORM_COLOR, (0, 0, 170, settings.SCREEN_HEIGHT))
            pygame.draw.rect(self.screen, settings.PLATFORM_COLOR, (630, 0, 170, settings.SCREEN_HEIGHT))

        # Draw scrolling wooden sleepers and steel rails for each of the 3 lanes
        for center_x in settings.LANE_CENTERS:
            y = -50 + int(self.track_offset)
            while y < settings.SCREEN_HEIGHT + 20:
                pygame.draw.rect(
                    self.screen,
                    settings.SLEEPER_COLOR,
                    (center_x - 48, y, 96, 12),
                    border_radius=3,
                )
                y = y + 50

            # Left and right steel rails in each lane
            pygame.draw.line(
                self.screen,
                settings.RAIL_COLOR,
                (center_x - 36, 0),
                (center_x - 36, settings.SCREEN_HEIGHT),
                4,
            )
            pygame.draw.line(
                self.screen,
                settings.RAIL_COLOR,
                (center_x + 36, 0),
                (center_x + 36, settings.SCREEN_HEIGHT),
                4,
            )

    def draw_hud(self):
        """Draw score, coins, lives, speed, and pause button at the top of the screen."""
        # Top translucent-style dark bar
        pygame.draw.rect(self.screen, settings.DARK_PANEL, (0, 0, settings.SCREEN_WIDTH, 58))
        pygame.draw.line(self.screen, settings.TEAL, (0, 58), (settings.SCREEN_WIDTH, 58), 2)

        score_text = self.hud_font.render(f"Score: {self.score}", True, settings.WHITE)
        coin_text = self.hud_font.render(f"Coins: {self.coin_count}", True, settings.YELLOW)
        speed_mult = self.scroll_speed / settings.BASE_SCROLL_SPEED
        speed_text = self.small_font.render(f"Speed: {speed_mult:.1f}x", True, settings.TEAL)

        self.screen.blit(score_text, (16, 16))
        self.screen.blit(coin_text, (180, 16))
        self.screen.blit(speed_text, (330, 19))

        # Draw lives as red circles (hearts/health indicators)
        lives_label = self.small_font.render("Lives:", True, settings.WHITE)
        self.screen.blit(lives_label, (460, 19))
        for i in range(settings.MAX_LIVES):
            color = settings.RED if i < self.lives else settings.GRAY
            pygame.draw.circle(self.screen, color, (525 + i * 26, 29), 9)

        # Draw active shield indicator if player has shield
        if self.player.has_shield:
            sec_left = max(1, (self.player.shield_timer + 999) // 1000)
            shield_text = self.small_font.render(f"SHIELD {sec_left}s", True, settings.TEAL)
            self.screen.blit(shield_text, (16, 68))

        # Pause button
        self.draw_button(self.pause_btn, "Pause (P)", settings.BLUE)

    def draw_button(self, rect, text, color):
        """Draw a rounded button with centered text."""
        pygame.draw.rect(self.screen, color, rect, border_radius=10)
        pygame.draw.rect(self.screen, settings.WHITE, rect, 2, border_radius=10)
        label = self.small_font.render(text, True, settings.WHITE)
        label_rect = label.get_rect(center=rect.center)
        self.screen.blit(label, label_rect)

    def draw_menu(self):
        """Draw the Main Menu screen."""
        overlay = pygame.Surface((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((15, 18, 28, 200))
        self.screen.blit(overlay, (0, 0))

        title = self.title_font.render("METRO DASH 2D", True, settings.YELLOW)
        subtitle = self.heading_font.render("Subway Endless Runner", True, settings.WHITE)
        controls1 = self.small_font.render("Controls: Left/Right or A/D to Switch Lanes", True, settings.GRAY)
        controls2 = self.small_font.render("Up / W / SPACE to Jump   |   P to Pause", True, settings.GRAY)
        hint = self.small_font.render("Press ENTER or SPACE to Start", True, settings.TEAL)

        self.screen.blit(title, title.get_rect(center=(400, 130)))
        self.screen.blit(subtitle, subtitle.get_rect(center=(400, 185)))
        self.screen.blit(controls1, controls1.get_rect(center=(400, 240)))
        self.screen.blit(controls2, controls2.get_rect(center=(400, 268)))
        self.screen.blit(hint, hint.get_rect(center=(400, 480)))

        if self.high_score > 0:
            hs = self.hud_font.render(f"Best Score: {self.high_score}", True, settings.YELLOW)
            self.screen.blit(hs, hs.get_rect(center=(400, 530)))

        self.draw_button(self.start_btn, "Start Game", settings.GREEN)
        self.draw_button(self.menu_exit_btn, "Exit", settings.RED)

    def draw_pause(self):
        """Draw the Pause overlay screen."""
        overlay = pygame.Surface((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((15, 18, 28, 175))
        self.screen.blit(overlay, (0, 0))

        title = self.title_font.render("PAUSED", True, settings.YELLOW)
        info = self.small_font.render("Press P or SPACE to Resume", True, settings.WHITE)
        self.screen.blit(title, title.get_rect(center=(400, 180)))
        self.screen.blit(info, info.get_rect(center=(400, 230)))

        self.draw_button(self.resume_btn, "Resume", settings.GREEN)
        self.draw_button(self.pause_restart_btn, "Restart", settings.ORANGE)

    def draw_game_over(self):
        """Draw the Game Over screen with final stats and restart/exit buttons."""
        overlay = pygame.Surface((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((25, 12, 16, 205))
        self.screen.blit(overlay, (0, 0))

        title = self.title_font.render("GAME OVER", True, settings.RED)
        score_lbl = self.heading_font.render(f"Final Score: {self.score}", True, settings.WHITE)
        coins_lbl = self.hud_font.render(f"Coins Collected: {self.coin_count}", True, settings.YELLOW)
        best_lbl = self.hud_font.render(f"High Score: {self.high_score}", True, settings.TEAL)
        hint_lbl = self.small_font.render("Press R or ENTER to Play Again", True, settings.GRAY)

        self.screen.blit(title, title.get_rect(center=(400, 120)))
        self.screen.blit(score_lbl, score_lbl.get_rect(center=(400, 190)))
        self.screen.blit(coins_lbl, coins_lbl.get_rect(center=(400, 235)))
        self.screen.blit(best_lbl, best_lbl.get_rect(center=(400, 275)))
        self.screen.blit(hint_lbl, hint_lbl.get_rect(center=(400, 320)))

        self.draw_button(self.restart_btn, "Restart (R)", settings.GREEN)
        self.draw_button(self.gameover_menu_btn, "Main Menu (M)", settings.BLUE)
        self.draw_button(self.gameover_exit_btn, "Exit", settings.RED)

    def draw(self):
        """Draw the current frame depending on the game state."""
        self.draw_tracks()

        # Draw coins, power-ups, obstacles, and player
        for coin in self.coins:
            coin.draw(self.screen)
        for pwr in self.powerups:
            pwr.draw(self.screen)
        for obs in self.obstacles:
            obs.draw(self.screen)
        self.player.draw(self.screen)

        if self.state == "PLAYING":
            self.draw_hud()
        elif self.state == "MENU":
            self.draw_menu()
        elif self.state == "PAUSED":
            self.draw_hud()
            self.draw_pause()
        elif self.state == "GAME_OVER":
            self.draw_hud()
            self.draw_game_over()

        pygame.display.flip()
