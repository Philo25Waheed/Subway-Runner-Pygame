# Final Compliance Report

This report compares the final implemented **Metro Dash 2D** project against every mandatory requirement, technical constraint, and deliverable in [Pygame_Game_Project_Requirements.pdf](../Pygame_Game_Project_Requirements.pdf).

---

## 1. Mandatory Requirements Compliance (Section 8)

| Req # | Requirement | Implementation Details | Responsible File(s) | Testing Performed | Final Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Drawing Shapes & Colors | Uses `pygame.draw.rect`, `circle`, `ellipse`, `line`, and `polygon` for tracks, sleepers, rails, headlight cones, running shoes, shield rings, HUD, and buttons, alongside original PNG sprites. | `game.py`, `player.py`, `obstacle.py`, `coin.py`, `settings.py` | Verified rendering across all 4 states (`MENU`, `PLAYING`, `PAUSED`, `GAME_OVER`). | **Compliant & Tested** |
| **2** | Object Movement & Animation | Main loop capped at `clock.tick(60)`; smooth lane interpolation, sine-wave jump scale, cosine coin spin, pulsing power-up aura, and continuous track scrolling. | `main.py`, `game.py`, `player.py`, `obstacle.py`, `coin.py` | Verified smooth lane interpolation, jump cycle, and scroll updates over 120+ frames. | **Compliant & Tested** |
| **3** | Keyboard Control & Interactive Game | `LEFT`/`A`, `RIGHT`/`D`, `UP`/`W`/`SPACE`, `P`, `ENTER`, `R`, `M`, `ESC` plus clickable UI buttons. | `game.py`, `player.py` | Tested all keyboard transitions and controls in `test_game.py`. | **Compliant & Tested** |
| **4** | Obstacles & Collision Detection | `Obstacle` (`train` and jumpable `barrier`), `Coin`, and `PowerUp` with `pygame.Rect.colliderect()` detection and guaranteed 1+ open lane per wave. | `game.py`, `obstacle.py`, `coin.py` | Tested 100 spawn waves for open lanes, barrier jump-over, shield absorption, and fatal collisions. | **Compliant & Tested** |
| **5** | Display Text | `pygame.font.SysFont()` renders title, instructions, Score, Coins, Speed, Lives, Shield timer, Pause, and Game Over stats. | `game.py`, `settings.py` | Verified all text surfaces render without error in all 4 states. | **Compliant & Tested** |
| **6** | Score System | Distance score (`+1`/frame), coin bonus (`+10`/coin), `high_score` tracking, and increasing `scroll_speed` (`5.0` to `12.5`). | `game.py`, `coin.py` | Verified score increment, coin bonus, speed increase, and reset on restart. | **Compliant & Tested** |
| **7** | Game States | Implements `MENU`, `PLAYING`, `PAUSED`, and `GAME_OVER` following Section 9 transitions. | `game.py`, `main.py` | Tested `MENU -> PLAYING -> PAUSED -> PLAYING -> GAME_OVER -> PLAYING`. | **Compliant & Tested** |
| **8** | Complete Game | Proper `events -> update -> draw` loop, fixed `800 x 600` window, title caption, modular files, beginner-friendly comments. | `main.py`, `game.py`, `settings.py` | Verified `main.main()` startup, loop execution, and clean `pygame.quit()` exit. | **Compliant & Tested** |

---

## 2. Technical Constraints & Bonus Check

- **Python 3 & Standard `pygame` Only**: Verified (`requirements.txt` contains only `pygame>=2.5.0`).
- **Original Idea & Artwork**: All sprites (`assets/images/*.png`) and sounds (`assets/sounds/*.wav`) are 100% original assets created for this project—no commercial game assets or code were copied.
- **Priority Adjustment (PDF vs. Prompt)**: The prompt suggested external commercial-style assets, while the PDF forbids copying commercial artwork and emphasizes `pygame.draw` shapes and colors. We prioritized the PDF by creating original top-down sprites and combining them with rich `pygame.draw` scene elements.
- **Bonus (Sound Only)**: Implemented 4 original WAV sound effects (`coin.wav`, `jump.wav`, `crash.wav`, `powerup.wav`) via `pygame.mixer.Sound`.

---

## 3. Limitations & Submission Notes

- **PDF Report Export**: The official PDF deliverable (Section 5) asks for a **1–2 page PDF report** with screenshots and team member roles (`GroupNumber_Project.zip`). All written content is ready in `reports/Project_Report.md` and `reports/Final_Compliance_Report.md`; the student/group should fill in their group member names/roles, capture live screenshots on their desktop, and export the 1–2 page summary to PDF before zipping.
- **Headless Test Environment**: Automated tests ran using `SDL_VIDEODRIVER=dummy` and `SDL_AUDIODRIVER=dummy` to verify all logic, rendering calls, and asset loading without a physical display. Running `python main.py` on Windows opens the interactive `800 x 600` window with live audio.
