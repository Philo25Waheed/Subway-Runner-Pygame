# Code Explanation — Line-by-Line & Module Guide

This document explains every Python file in **Metro Dash 2D**, including its purpose, classes, functions, key variables, Pygame functions, and Python concepts.

---

## 1. `settings.py`

### Why It Exists & Responsibilities
`settings.py` stores all constants (window dimensions, colors, lane positions, speeds, sizes, and file paths) in one central place so they can be changed easily without editing game logic.

### Important Variables
- `SCREEN_WIDTH = 800`, `SCREEN_HEIGHT = 600`, `FPS = 60`, `GAME_TITLE = "Metro Dash 2D - Subway Endless Runner"`
- `LANE_CENTERS = [255, 400, 545]`: The X-coordinates of the 3 vertical lanes.
- Color tuples such as `WHITE = (255, 255, 255)`, `YELLOW = (241, 196, 15)`, `RED = (231, 76, 60)`, `TEAL = (26, 188, 156)`.
- `BASE_SCROLL_SPEED = 5.0`, `MAX_SCROLL_SPEED = 12.5`, `SPEED_INCREMENT = 0.0015`.
- `BASE_DIR = os.path.dirname(os.path.abspath(__file__))`: Finds the folder where `settings.py` lives so asset paths work from any working directory.

### Python Concepts Used
- Module-level constants, lists (`LANE_CENTERS`), tuples (RGB colors), and `os.path.join()` for cross-platform file paths.

---

## 2. `main.py`

### Why It Exists & Responsibilities
`main.py` is the entry point of the program. It initializes Pygame, creates the game window, creates the `Game` object, and runs the 60 FPS game loop.

### Actual Code & Explanation
```python
def main():
    pygame.init()
    try:
        pygame.mixer.init()
    except pygame.error:
        pass

    screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
    pygame.display.set_caption(settings.GAME_TITLE)
    clock = pygame.time.Clock()
    game = Game(screen)

    while game.running:
        dt_ms = clock.tick(settings.FPS)
        events = pygame.event.get()
        game.handle_events(events)
        game.update(dt_ms)
        game.draw()

    pygame.quit()
```
- `pygame.init()`: Starts all Pygame modules (graphics, fonts, events).
- `pygame.mixer.init()`: Starts the audio system inside `try/except` so the game still runs if no audio device is present.
- `pygame.display.set_mode((800, 600))`: Creates the fixed-size `800 x 600` window Surface.
- `pygame.display.set_caption(...)`: Sets the title bar text.
- `clock.tick(60)`: Caps the loop at 60 frames per second and returns `dt_ms` (milliseconds since the last frame).
- `pygame.event.get()`: Collects all keyboard, mouse, and window events for the current frame.

### Communication with Other Files
Imports `settings` for window configuration and `Game` from `game.py`.

---

## 3. `player.py`

### Why It Exists & Responsibilities
Defines the `Player` class, managing lane switching, smooth horizontal sliding, jumping, running animation, invincibility frames, and shield protection.

### Class & Methods
- **`__init__(self, image)`**: Initializes `lane_index = 1` (middle lane), `x`, `y`, `is_jumping`, `jump_frame`, `jump_scale`, `anim_timer`, `invincible_timer`, `has_shield`, and `shield_timer`.
- **`move_left(self)` / `move_right(self)`**: Adjusts `self.lane_index` within `0..2`.
- **`jump(self)`**: Starts a jump if not already jumping and returns `True` so `Game` knows to play `jump.wav`.
- **`activate_shield(self)`**: Sets `has_shield = True` and `shield_timer = settings.SHIELD_DURATION_MS` (`5000` ms).
- **`update(self, dt_ms)`**:
  - Moves `self.x` toward `settings.LANE_CENTERS[self.lane_index]` by `LANE_SWITCH_SPEED` (`14` pixels/frame).
  - Updates jump height using `self.jump_scale = 1.0 + 0.35 * math.sin(progress * math.pi)`.
  - Increments `anim_timer` and counts down `invincible_timer` and `shield_timer`.
- **`get_rect(self)`**: Returns a `pygame.Rect` inset by 10 pixels on each side for fair collision detection.
- **`draw(self, screen)`**: Draws a ground shadow (`pygame.draw.ellipse`), animated running shoes when on the ground, the scaled player sprite (`pygame.transform.smoothscale` + `screen.blit`), and a teal shield ring (`pygame.draw.circle`) when `has_shield` is `True`.

---

## 4. `obstacle.py`

### Why It Exists & Responsibilities
Defines the `Obstacle` class for oncoming subway trains and low hazard barriers.

### Class & Methods
- **`__init__(self, lane_index, obstacle_type, image, y_offset=0)`**:
  - If `obstacle_type == "train"`: `width = 86`, `height = 170`, `extra_speed = 2.0`, `can_jump_over = False`.
  - Otherwise (`"barrier"`): `width = 82`, `height = 34`, `extra_speed = 0.0`, `can_jump_over = True`.
  - Places `self.y` above the top edge (`-self.height - y_offset`).
- **`update(self, scroll_speed)`**: Moves `self.y` downward by `scroll_speed + self.extra_speed`.
- **`is_off_screen(self)`**: Returns `True` when `self.y > settings.SCREEN_HEIGHT + 40`.
- **`get_rect(self)`**: Returns an inset `pygame.Rect` hitbox.
- **`draw(self, screen)`**: For trains, draws two headlight cones using `pygame.draw.polygon()`, then blits the obstacle sprite (or draws a fallback rounded `pygame.draw.rect()`).

---

## 5. `coin.py`

### Why It Exists & Responsibilities
Defines the `Coin` and `PowerUp` classes for collectible items.

### Classes & Methods
- **`Coin`**:
  - `update(self, scroll_speed)` moves the coin down and increments `anim_timer`.
  - `draw(self, screen)` creates a spinning coin effect by varying `draw_w` using `0.55 + 0.45 * abs(math.cos(self.anim_timer * 0.12))` and scaling with `pygame.transform.smoothscale`.
  - `get_rect(self)` returns a `pygame.Rect` centered at `(self.x, self.y)`.
- **`PowerUp`**:
  - `update(self, scroll_speed)` moves the shield orb down and increments `pulse_timer`.
  - `draw(self, screen)` draws a pulsing teal aura ring (`pygame.draw.circle`) around the sprite.

---

## 6. `game.py`

### Why It Exists & Responsibilities
`game.py` is the central coordinator that manages game states (`MENU`, `PLAYING`, `PAUSED`, `GAME_OVER`), asset loading, input handling, spawning, collision detection, scoring, and UI rendering.

### Key Methods
- **`load_image(path, size)` / `load_sound(path)` / `load_assets()`**: Safely load all 6 PNGs and 4 WAVs with `try/except pygame.error` fallbacks.
- **`reset_game()`**: Resets `player`, `obstacles`, `coins`, `powerups`, `score = 0`, `coin_count = 0`, `lives = 3`, and `scroll_speed = 5.0`.
- **`handle_events(events)` / `handle_key_down(key)` / `handle_mouse_click(pos)`**: Route keyboard keys and mouse clicks based on `self.state`.
- **`spawn_obstacles()`**: Shuffles `[0, 1, 2]` and spawns 1 or 2 obstacles so at least 1 lane is always open.
- **`spawn_coins()` / `spawn_powerup()`**: Spawn 2–4 coins in a clear lane or a shield orb.
- **`update(dt_ms)`**: When `state == "PLAYING"`, increases `scroll_speed`, scrolls `track_offset`, adds `+1` distance score per frame, updates entities, removes off-screen objects using simple `for` loops, and calls `check_collisions()`.
- **`check_collisions()`**: Uses `player_rect.colliderect(...)` for coins (`+1` coin, `+10` score), power-ups (`activate_shield()`), and obstacles (checks `can_jump_over and is_jumping`, `invincible_timer`, `has_shield`, or deducts 1 life and triggers `GAME_OVER` at `lives <= 0`).
- **`draw_tracks()` / `draw_hud()` / `draw_menu()` / `draw_pause()` / `draw_game_over()` / `draw_button()`**: Render all visuals using `pygame.draw`, `pygame.font.SysFont().render()`, `pygame.Surface(..., pygame.SRCALPHA)`, and `pygame.display.flip()`.
