# PDF Requirements Checklist

This checklist tracks every requirement extracted from the official project specification: [Pygame_Game_Project_Requirements.pdf](../Pygame_Game_Project_Requirements.pdf).

Status legend:
- **Not Started**
- **In Progress**
- **Completed**
- **Tested**

---

## Mandatory Project Requirements (Section 8 & General Constraints)

| Req # | Original Requirement / Summary | Simple Explanation | How It Will Be Implemented | Responsible File(s) | Implementation Status | Testing Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **REQ-01** | **Drawing Shapes & Colors** (Student 1, Mandatory #1): Build a scene from `pygame.draw` functions with colors; shapes & colors quality and variety. | Use Pygame's drawing functions (rectangles, circles, lines, polygons) and a well-chosen color palette to draw the railway scene, tracks, trains, obstacles, coins, and player. | Drawn 3-lane subway tracks, scrolling sleepers, steel rails, train headlight cones, running shoes, shield rings, HUD bars, lives indicators, and buttons with `pygame.draw`, paired with original PNG sprites. | `game.py`, `player.py`, `obstacle.py`, `coin.py`, `settings.py` | Completed | Tested |
| **REQ-02** | **Object Movement & Animation** (Student 1, Mandatory #2): Animate objects smoothly using a game loop and `pygame.time.Clock` (`clock.tick(60)`). | Make the player, trains, obstacles, coins, and scrolling track sleepers move smoothly at 60 frames per second. | `clock.tick(60)` caps the main loop; `Player.update()` smoothly interpolates lane X and jump scale; `Coin` spins via cosine width scaling; tracks scroll continuously. | `main.py`, `game.py`, `player.py`, `obstacle.py`, `coin.py` | Completed | Tested |
| **REQ-03** | **Keyboard Control & Interactive Game** (Student 2, Mandatory #3): Handle keyboard input to control the game. | Let the player switch lanes, jump, pause, start, and restart using keyboard keys (plus clickable UI buttons). | `Game.handle_key_down()` and `Game.handle_mouse_click()` handle `LEFT`/`RIGHT`/`A`/`D`, `UP`/`W`/`SPACE`, `P`, `ENTER`, `R`, `M`, `ESC`, and UI buttons. | `game.py`, `player.py` | Completed | Tested |
| **REQ-04** | **Obstacles & Collision Detection** (Student 2, Mandatory #4): Detect collisions between game objects and react to them. | Spawn trains, barriers, and coins in the 3 lanes; detect when the player hits an obstacle or collects a coin, and react accordingly. | `Game.check_collisions()` uses `pygame.Rect.colliderect()` for coins, power-ups, barriers (jumpable), and trains; `spawn_obstacles()` always leaves at least 1 lane open. | `game.py`, `obstacle.py`, `coin.py` | Completed | Tested |
| **REQ-05** | **Display Text** (Student 3, Mandatory #5): Display text using `pygame.font`. | Show clear text on screen for the title, instructions, score, coins, lives, pause message, and Game Over summary. | `pygame.font.SysFont()` renders HUD labels, Main Menu instructions, Pause overlay, and Game Over stats via `screen.blit()`. | `game.py`, `settings.py` | Completed | Tested |
| **REQ-06** | **Score System** (Student 3, Mandatory #6): Track score and update it during gameplay. | Count the player's distance score, collected coins, and high score, and increase game speed as the score grows. | Distance score increments `+1` per frame, coins add `+10`, `high_score` updates on Game Over, and `scroll_speed` scales from `5.0` to `12.5`. | `game.py`, `coin.py` | Completed | Tested |
| **REQ-07** | **Game States** (Student 3, Mandatory #7): Manage game states (`MENU`, `PLAYING`, `PAUSED`, `GAME OVER`) following Section 9 flow. | Separate the game into clear screens/states and switch between them on key presses or button clicks. | `self.state` transitions cleanly between `"MENU"`, `"PLAYING"`, `"PAUSED"`, and `"GAME_OVER"` matching Section 9. | `game.py`, `main.py` | Completed | Tested |
| **REQ-08** | **Complete Game** (Student 3, Mandatory #8): Complete, playable 2D game with proper game loop (`events -> update -> draw`), fixed window size, and title. | Put everything together into a polished, bug-free, playable game with clean functions and beginner-friendly comments. | Modular files (`main.py`, `settings.py`, `game.py`, `player.py`, `obstacle.py`, `coin.py`) with `events -> update -> draw` loop and `800 x 600` fixed window. | `main.py`, `game.py`, `settings.py` | Completed | Tested |

---

## Technical Constraints & Bonus Requirements

| Req # | Original Requirement / Summary | Simple Explanation | How It Will Be Implemented | Responsible File(s) | Implementation Status | Testing Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **CON-01** | **Python 3 & Standard `pygame` Only**: Must run with `pip install pygame`; no extra game engines (no Arcade, Pyglet, Godot, Unity). | Only use Python 3's built-in modules (`random`, `os`, `math`) and `pygame`. | `requirements.txt` lists only `pygame>=2.5.0`; no extra game libraries used. | `requirements.txt`, all `.py` files | Completed | Tested |
| **CON-02** | **Original Idea & Artwork**: Do not copy an existing commercial game, its characters, or its artwork. | Create an original subway/metro runner theme with original code-drawn shapes and original generated assets. | Original runner character, train, barrier, coin, power-up, and background sprites generated specifically for this project, combined with `pygame.draw` shapes. | `assets/images/`, `player.py`, `obstacle.py`, `coin.py` | Completed | Tested |
| **CON-03** | **Modular Functions & Comments**: Organize into functions (`display`, `update`, `input`, `collision`, drawing helpers) with meaningful names and comments. | Keep code clean, beginner-friendly, and split into logical functions and classes instead of one giant loop. | Clean single-purpose methods and beginner-friendly comments across all 6 Python modules. | All `.py` files | Completed | Tested |
| **CON-04** | **Fixed Window Size & Title**: Set window title and fixed window size (e.g., `800 x 600`). | Create an 800x600 window with a clear game title. | `pygame.display.set_mode((800, 600))` and `pygame.display.set_caption("Metro Dash 2D - Subway Endless Runner")`. | `settings.py`, `main.py` | Completed | Tested |
| **BON-01** | **Bonus (Optional): Sound Only**: Add sound effects for collision, scoring, or game over using `pygame.mixer`. | Play short sound effects when collecting coins, jumping, and crashing. | Original WAV files (`coin.wav`, `jump.wav`, `crash.wav`, `powerup.wav`) played via `pygame.mixer.Sound` with safe fallback. | `assets/sounds/`, `game.py` | Completed | Tested |
| **DEL-01** | **Deliverables & Documentation**: Source code, documentation/reports, and PDF-ready report summary. | Provide all Python files, assets, `README.md`, and detailed `reports/` documentation. | All source files, assets, `README.md`, and 6 detailed reports in `reports/` created and verified against final code. | `README.md`, `reports/*.md` | Completed | Tested |
