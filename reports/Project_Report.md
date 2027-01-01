# Project Report: Metro Dash 2D (Subway Endless Runner)

## 1. Project Title
**Metro Dash 2D — A Top-Down Subway Endless Runner in Python & Pygame**

## 2. Introduction
This project is a complete 2D top-down endless runner game developed in Python 3 using the Pygame library. It was built for educational purposes to demonstrate core 2D game programming concepts—including shape drawing, object movement and animation, keyboard/mouse input, collision detection, text rendering, score tracking, and state management—in a clean, beginner-friendly codebase.

## 3. Project Overview
The player controls an original top-down runner character sprinting along a three-lane subway railway. Trains and hazard barriers move down the tracks toward the player, while gold coins and shield power-ups appear along the lanes. The player must switch lanes and jump over low barriers to survive as long as possible while the game speed steadily increases.

## 4. Project Objectives
- Implement all 8 mandatory requirements and technical constraints defined in `Pygame_Game_Project_Requirements.pdf`.
- Use beginner-friendly Python concepts (variables, lists, loops, functions, simple classes) without complex abstractions.
- Organize the code cleanly across modular files (`main.py`, `settings.py`, `game.py`, `player.py`, `obstacle.py`, `coin.py`).
- Provide original visuals combining `pygame.draw` shapes/colors with original PNG sprites and WAV sound effects.

## 5. Problem Description
Creating a responsive endless runner requires coordinating multiple moving objects at a steady frame rate, preventing unfair obstacle patterns (such as blocking all three lanes simultaneously), handling accurate hitboxes, and cleanly separating Menu, Playing, Paused, and Game Over screens.

## 6. Proposed Solution
We structured the game around a central `Game` controller (`game.py`) driven by a 60 FPS `events -> update -> draw` loop in `main.py`. Lanes are represented by three fixed X-coordinates (`[255, 400, 545]`), obstacle spawning guarantees at least one open lane at all times, and collisions use slightly inset `pygame.Rect` hitboxes for fair gameplay.

## 7. Game Description
- **Camera**: Fixed top-down view (`800 x 600` window).
- **Lanes**: 3 vertical railway lanes with scrolling sleepers and steel rails.
- **Obstacles**: Fast-moving subway trains (must dodge by switching lanes) and low hazard barriers (can dodge or jump over).
- **Collectibles**: Gold coins (+10 score, +1 coin) and Shield orbs (5 seconds / 1-hit protection).
- **Lives**: The player starts with 3 lives (`MAX_LIVES = 3`), with brief post-hit invincibility frames.

## 8. Technologies Used
- **Python 3.13.7**
- **Pygame 2.6.1** (`pygame.display`, `pygame.draw`, `pygame.font`, `pygame.time.Clock`, `pygame.image`, `pygame.transform`, `pygame.mixer`, `pygame.Rect`)

## 9. Why Python Was Selected
Python has clean, readable syntax that lets beginners focus on game logic rather than boilerplate. It is also the required language in the official project specification.

## 10. Why Pygame Was Selected
Pygame is a lightweight, well-documented 2D library for Python that provides direct access to drawing shapes, loading images, playing sounds, reading keyboard/mouse events, and controlling frame rates—and it is the required library in the official PDF.

## 11. Game Features
- 3-lane smooth movement (`Left`/`Right` or `A`/`D`)
- Jump mechanic (`Up`/`W`/`SPACE`) that clears low barriers
- Animated running feet, spinning coins, pulsing shield aura, and scrolling tracks
- Dynamic difficulty progression (`BASE_SCROLL_SPEED = 5.0` up to `MAX_SCROLL_SPEED = 12.5`)
- HUD showing Score, Coins, Speed multiplier, Lives, active Shield timer, and Pause button
- Full Menu, Pause, and Game Over screens with High Score tracking

## 12. Game Mechanics
- **Distance Score**: Increments by `+1` every frame during `PLAYING` plus `+10` per collected coin.
- **Difficulty**: `scroll_speed` increases by `0.0015` per frame, and obstacle spawn intervals shorten as speed rises (clamped at a minimum of `620 ms`).
- **Shield & Lives**: A shield absorbs one obstacle hit; otherwise, a collision deducts 1 life and grants `1500 ms` of blinking invincibility. Reaching `0` lives transitions to `GAME_OVER`.

## 13. Game Controls
- `Left Arrow` / `A`: Move one lane left
- `Right Arrow` / `D`: Move one lane right
- `Up Arrow` / `W` / `SPACE`: Jump over barriers
- `P`: Pause / Resume
- `ENTER` / `SPACE` (Menu): Start Game
- `R` / `ENTER` (Game Over): Restart
- `M` (Game Over): Return to Main Menu
- `ESC`: Quit (Menu / Game Over) or return to Menu (Paused)

## 14. Game Flow
`MENU` -> (`ENTER`/`SPACE`/Start) -> `PLAYING` <-> (`P`/Pause/Resume) <-> `PAUSED`  
`PLAYING` -> (`lives == 0`) -> `GAME_OVER` -> (`R`/`ENTER`/Restart) -> `PLAYING` (or `M` -> `MENU`)

## 15. Project Architecture
The project separates configuration (`settings.py`), entity models (`player.py`, `obstacle.py`, `coin.py`), game orchestration (`game.py`), and the entry point loop (`main.py`).

## 16. Project Structure
See [Project_Structure.md](Project_Structure.md) for the complete folder tree and file descriptions.

## 17. Implementation Details
Each module uses simple classes and methods. Collisions are evaluated with `pygame.Rect.colliderect()`, animations use `math.sin()` and `math.cos()` with frame counters, and assets are loaded safely with `pygame.draw` fallbacks.

## 18. Challenges and Solutions
- **Preventing Impossible Obstacles**: `spawn_obstacles()` shuffles `[0, 1, 2]` and spawns at most 2 obstacles per wave, guaranteeing 1 clear lane.
- **Balancing Top-Down Jumping**: Since the camera is top-down, jumping scales the player sprite up using `math.sin(progress * math.pi)` and shifts it upward while keeping its ground shadow fixed, clearly showing height.

## 19. Testing
Automated verification (`scratch/test_game.py`) and direct `main.py` execution confirmed all 6 PNGs and 4 WAVs load, all state transitions work, obstacle spawning never blocks all 3 lanes, barrier jumping works, shield absorption works, speed increases over time, and restart resets all counters.

## 20. Limitations
- High score is stored in memory for the current session (not saved to disk after closing the window).
- Audio requires a working sound device (safely falls back to silent mode if unavailable).

## 21. Future Improvements
- Save high scores to a local file.
- Add background music with a volume/mute toggle.
- Add additional collectible power-ups (e.g., coin magnet).

## 22. Conclusion
**Metro Dash 2D** fulfills every mandatory requirement and constraint of the official Pygame project specification while remaining simple, modular, and easy for a beginner Python student to understand and present.
