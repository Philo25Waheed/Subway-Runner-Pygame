"""
settings.py
Stores all game constants, colors, sizes, speeds, and file paths.
Keeping settings in one file makes it easy to adjust the game without
searching through all the code.
"""

import os

# --- Window Settings ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
GAME_TITLE = "Metro Dash 2D - Subway Endless Runner"

# --- Lane Settings (3 vertical lanes centered on screen) ---
# Left lane center = 255, Middle lane center = 400, Right lane center = 545
LANE_CENTERS = [255, 400, 545]
LANE_WIDTH = 130
TRACK_LEFT = 190
TRACK_RIGHT = 610

# --- Colors (RGB tuples) ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
DARK_BG = (38, 43, 56)
PLATFORM_COLOR = (58, 66, 86)
RAIL_COLOR = (180, 190, 205)
SLEEPER_COLOR = (95, 72, 55)
YELLOW = (241, 196, 15)
RED = (231, 76, 60)
GREEN = (46, 204, 113)
BLUE = (52, 152, 219)
TEAL = (26, 188, 156)
ORANGE = (230, 126, 34)
GRAY = (149, 165, 166)
DARK_PANEL = (22, 26, 36)

# --- Player Settings ---
PLAYER_WIDTH = 56
PLAYER_HEIGHT = 56
PLAYER_Y = 485
LANE_SWITCH_SPEED = 14
JUMP_DURATION = 36  # Frames the jump lasts (0.6 seconds at 60 FPS)
MAX_LIVES = 3

# --- Speed & Difficulty Settings ---
BASE_SCROLL_SPEED = 5.0
MAX_SCROLL_SPEED = 12.5
SPEED_INCREMENT = 0.0015  # Speed increases gradually every frame

# --- Obstacle & Collectible Sizes ---
TRAIN_WIDTH = 86
TRAIN_HEIGHT = 170
BARRIER_WIDTH = 82
BARRIER_HEIGHT = 34
COIN_SIZE = 34
POWERUP_SIZE = 38

# --- Spawning Intervals (in milliseconds) ---
OBSTACLE_SPAWN_MS = 1150
COIN_SPAWN_MS = 750
POWERUP_SPAWN_MS = 9000
SHIELD_DURATION_MS = 5000

# --- Asset Paths ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, "assets", "images")
SOUNDS_DIR = os.path.join(BASE_DIR, "assets", "sounds")

PLAYER_IMAGE_PATH = os.path.join(IMAGES_DIR, "player.png")
TRAIN_IMAGE_PATH = os.path.join(IMAGES_DIR, "train.png")
BARRIER_IMAGE_PATH = os.path.join(IMAGES_DIR, "barrier.png")
COIN_IMAGE_PATH = os.path.join(IMAGES_DIR, "coin.png")
POWERUP_IMAGE_PATH = os.path.join(IMAGES_DIR, "powerup.png")
BACKGROUND_IMAGE_PATH = os.path.join(IMAGES_DIR, "background.png")

COIN_SOUND_PATH = os.path.join(SOUNDS_DIR, "coin.wav")
JUMP_SOUND_PATH = os.path.join(SOUNDS_DIR, "jump.wav")
CRASH_SOUND_PATH = os.path.join(SOUNDS_DIR, "crash.wav")
POWERUP_SOUND_PATH = os.path.join(SOUNDS_DIR, "powerup.wav")
