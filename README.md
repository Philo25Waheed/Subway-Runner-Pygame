# Metro Dash 2D — Subway Endless Runner

An original, beginner-friendly 2D top-down endless runner game built with **Python 3** and **Pygame**, inspired by subway runner games and designed to satisfy all requirements of the official course specification ([Pygame_Game_Project_Requirements.pdf](Pygame_Game_Project_Requirements.pdf)).

---

## Game Features

- **Fixed Top-Down 3-Lane Track**: Three vertical railway lanes with scrolling wooden sleepers, steel rails, and station platforms.
- **Smooth Player Controls**: Switch lanes with `Left`/`Right` or `A`/`D`, and leap over low barriers using `Up`, `W`, or `SPACE`.
- **Obstacles & Power-Ups**: Dodge oncoming subway trains, jump over hazard barriers, collect spinning gold coins, and pick up shield orbs for temporary protection.
- **Fair Procedural Spawning**: Obstacle generation always leaves at least one lane open so the player is never trapped.
- **Increasing Difficulty**: Scroll speed and obstacle spawn rate gradually increase over time.
- **Complete Game States**: Main Menu, Active Gameplay, Pause overlay (`P`), and Game Over screen with High Score tracking and instant Restart (`R` or `ENTER`).
- **Original Graphics & Sound Effects**: Combines `pygame.draw` shapes/colors with original PNG sprites and WAV sound effects (`coin.wav`, `jump.wav`, `crash.wav`, `powerup.wav`).

---

## Technologies Used

- **Python 3** (tested on Python 3.13.7)
- **Pygame** (`pygame 2.6.1`) — `pygame.draw`, `pygame.font`, `pygame.time.Clock`, `pygame.mixer`, `pygame.image`, `pygame.Rect`

---

## Installation & How to Run

1. Make sure Python 3 is installed.
2. Install Pygame:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the game from the project root:
   ```bash
   python main.py
   ```

For detailed Windows setup instructions and troubleshooting, see [Installation Guide](reports/Installation_Guide.md).

---

## Game Controls

| Action | Keys / Input |
| :--- | :--- |
| **Start Game (Menu)** | `ENTER`, `SPACE`, or click **Start Game** |
| **Move Left** | `Left Arrow` or `A` |
| **Move Right** | `Right Arrow` or `D` |
| **Jump (over Barriers)** | `Up Arrow`, `W`, or `SPACE` |
| **Pause / Resume** | `P` or click **Pause (P)** / **Resume** |
| **Restart (Game Over)** | `R`, `ENTER`, or click **Restart (R)** |
| **Main Menu (Game Over)** | `M` or click **Main Menu (M)** |
| **Quit Game** | `ESC` (Menu / Game Over) or click **Exit** |

---

## Project Structure

```text
SubWay_Project/
├── main.py
├── settings.py
├── game.py
├── player.py
├── obstacle.py
├── coin.py
├── requirements.txt
├── README.md
├── Pygame_Game_Project_Requirements.pdf
├── assets/
│   ├── images/
│   │   ├── background.png
│   │   ├── barrier.png
│   │   ├── coin.png
│   │   ├── player.png
│   │   ├── powerup.png
│   │   └── train.png
│   └── sounds/
│       ├── coin.wav
│       ├── crash.wav
│       ├── jump.wav
│       └── powerup.wav
└── reports/
    ├── Project_Report.md
    ├── Code_Explanation.md
    ├── Project_Structure.md
    ├── Installation_Guide.md
    ├── PDF_Requirements_Checklist.md
    └── Final_Compliance_Report.md
```

---

## Documentation Links

- [Project Report](reports/Project_Report.md)
- [Code Explanation](reports/Code_Explanation.md)
- [Project Structure](reports/Project_Structure.md)
- [Installation Guide](reports/Installation_Guide.md)
- [PDF Requirements Checklist](reports/PDF_Requirements_Checklist.md)
- [Final Compliance Report](reports/Final_Compliance_Report.md)

---

## Future Improvements

- Add persistent high score saving to a local JSON or text file.
- Add background music with a mute toggle button.
- Add a coin magnet power-up and multiple selectable runner skins.
