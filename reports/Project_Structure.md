# Project Structure

This document explains every folder and file in the **Metro Dash 2D** project and how they work together.

---

## Structure Diagram

```text
SubWay_Project/
│
├── main.py                              # Entry point and 60 FPS game loop
├── settings.py                          # Constants, colors, dimensions, asset paths
├── game.py                              # Game states, spawning, collisions, HUD, menus
├── player.py                            # Player class (lane movement, jump, shield)
├── obstacle.py                          # Obstacle class (trains and barriers)
├── coin.py                              # Coin and PowerUp classes
├── requirements.txt                     # Python package dependency (pygame)
├── README.md                            # Project overview and quick start
├── Pygame_Game_Project_Requirements.pdf # Official course specification PDF
│
├── assets/
│   ├── images/
│   │   ├── background.png               # 800x600 top-down subway platforms and track beds
│   │   ├── barrier.png                  # 84x36 hazard barrier obstacle sprite
│   │   ├── coin.png                     # 36x36 gold coin sprite
│   │   ├── player.png                   # 64x64 top-down runner sprite
│   │   ├── powerup.png                  # 40x40 teal shield orb sprite
│   │   └── train.png                    # 90x180 top-down subway train sprite
│   │
│   └── sounds/
│       ├── coin.wav                     # Chime played when collecting a coin
│       ├── crash.wav                    # Impact sound played when hitting an obstacle
│       ├── jump.wav                     # Sweep sound played when jumping
│       └── powerup.wav                  # Arpeggio played when collecting a shield orb
│
└── reports/
    ├── Project_Report.md                # Academic-style project report
    ├── Code_Explanation.md              # Detailed explanation of every Python file
    ├── Project_Structure.md             # This file
    ├── Installation_Guide.md            # Windows setup and troubleshooting guide
    ├── PDF_Requirements_Checklist.md    # Requirement-by-requirement tracking table
    └── Final_Compliance_Report.md       # Final audit against the official PDF
```

---

## How the Files Work Together

1. **`main.py`** starts Pygame, creates the `800 x 600` window using values from **`settings.py`**, and creates a **`Game`** object from **`game.py`**.
2. **`game.py`** loads all PNG images and WAV sounds from **`assets/`**, creates a **`Player`** object from **`player.py`**, and manages lists of **`Obstacle`** objects (**`obstacle.py`**) and **`Coin` / `PowerUp`** objects (**`coin.py`**).
3. On every frame (60 times per second), `main.py` calls:
   - `game.handle_events(events)` to process keyboard and mouse input,
   - `game.update(dt_ms)` to move objects, spawn obstacles/coins, check `pygame.Rect` collisions, and update score/speed,
   - `game.draw()` to render the tracks, objects, HUD, and current screen (`MENU`, `PLAYING`, `PAUSED`, or `GAME_OVER`).
