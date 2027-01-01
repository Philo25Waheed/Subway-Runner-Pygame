# Installation Guide (Windows)

This guide explains step by step how to install Python, set up a virtual environment, install Pygame, and run **Metro Dash 2D** on Windows.

---

## 1. Installing Python

1. Go to the official Python website: `https://www.python.org/downloads/`
2. Download the latest **Python 3** installer for Windows.
3. Run the installer.
4. **Important**: Check the box **"Add python.exe to PATH"** at the bottom of the installer before clicking **Install Now**.

---

## 2. Checking the Python Version

Open **Command Prompt** or **PowerShell** and run:

```powershell
python --version
```

You should see output like `Python 3.13.7` (any Python 3.8+ version works well).

---

## 3. Creating a Virtual Environment

Navigate to the project folder (`D:\ACU\CG\SubWay_Project`) and create a virtual environment named `.venv`:

```powershell
cd D:\ACU\CG\SubWay_Project
python -m venv .venv
```

---

## 4. Activating the Virtual Environment on Windows

In PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or in Command Prompt (`cmd.exe`):

```cmd
.venv\Scripts\activate.bat
```

Once activated, you will see `(.venv)` at the start of your terminal prompt.

---

## 5. Installing Pygame & Requirements

With the virtual environment active, install the project dependencies from `requirements.txt`:

```powershell
pip install -r requirements.txt
```

Or install Pygame directly:

```powershell
pip install pygame
```

---

## 6. Running the Project

Run the main entry point from the project root folder:

```powershell
python main.py
```

The `800 x 600` game window titled **"Metro Dash 2D - Subway Endless Runner"** will open.

---

## 7. Troubleshooting Common Errors

- **`'python' is not recognized as an internal or external command`**:
  Python was not added to PATH during installation. Re-run the Python installer and check **"Add python.exe to PATH"**, or use `py main.py`.
- **`ModuleNotFoundError: No module named 'pygame'`**:
  Make sure your virtual environment is activated and you ran `pip install -r requirements.txt` inside the same Python environment you are using to run `main.py`.
- **PowerShell execution policy error when activating `.venv`**:
  Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` once in PowerShell, then activate again.

---

## 8. Fixing Missing Image or Sound Errors

- All image paths (`assets/images/*.png`) and sound paths (`assets/sounds/*.wav`) are built relative to `settings.py` using `os.path.dirname(os.path.abspath(__file__))`.
- Always keep the `assets/` folder in the same directory as `main.py` and `settings.py`.
- Even if an image or sound file is accidentally deleted or an audio device is unavailable, `game.py` safely catches `pygame.error` and falls back to `pygame.draw` shapes (or silent mode) so the game never crashes.
