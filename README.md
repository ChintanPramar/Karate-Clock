# Karate Tournament Scoreboard

A Python-based digital scoreboard for karate tournaments with full scoring, timing, and penalty tracking.

## Features

- **Modern Flat Design**: Complete UI overhaul with contemporary styling and dark theme
- **Split-screen layout**: Red (AKA) vs Blue (AO) competitors with vibrant modern colors
- **Fullscreen Support**: Press F11 to toggle fullscreen mode for tournaments
- **Keyboard Scoring**: Quick scoring with number keys (1-3 for Red, 4-6 for Blue)
- **Adjustable timer**: Configurable duration with preset buttons (0.5m-5m) and custom min.sec entry
- **Scoring system**: Scores from 0-9 with modern UI and keyboard shortcuts
- **Automatic winner**: First fighter to reach 9 points wins immediately
- **Penalty tracking**: Modern toggle buttons for C1, C2, C3, HC, H penalties
- **Senshu indicator**: Enhanced senshu circles for first-point advantage
- **Editable fields**: Tournament title, tatami number, and fighter names with modern styling
- **Winner features**:
  - Automatic winner detection (first to 9 points or highest score at timeout)
  - White border blinking animation for winning side
  - No intrusive popups - clean winner indication

## Requirements

- Python 3.6 or higher
- tkinter (usually included with Python)

## Installation

### Option 1: Ready-to-Run Executable (Recommended)
- Download `KarateScoreboard.exe` from the `dist` folder
- No Python installation required
- Double-click to run on any Windows 10/11 system

### Option 2: Run from Source Code
1. Clone or download this repository
2. Install Python 3.8 or higher
3. No additional packages required - uses built-in tkinter

## Usage

### Using the Executable:
- Double-click `KarateScoreboard.exe`
- Press F11 for fullscreen tournament mode

### Running from Source:
```bash
python main.py
```

### Building Your Own Executable:
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name=KarateScoreboard main.py
```

### Controls

- **Timer**: Use preset buttons (0.5m to 5m) or enter custom duration in min.sec format (e.g., 3.30 = 3:30), then START/PAUSE/RESET
- **Scoring**: Use +/- buttons or quick score buttons (+1, +2, +3)
- **Penalties**: Click penalty buttons to toggle (C1, C2, C3, HC, H)  
- **Senshu**: Click the circle button to mark first-point advantage
- **Winner**: Automatic detection with background blinking animation
- **Reset All**: Clears all scores, penalties, and resets timer

### Keyboard Shortcuts

- **Spacebar**: Start/Pause timer
- **F11**: Toggle fullscreen mode
- **ESC**: Exit fullscreen mode
- **1, 2, 3**: Add 1, 2, or 3 points to Red fighter (only when timer is running)
- **4, 5, 6**: Add 1, 2, or 3 points to Blue fighter (only when timer is running)
- **R**: Reset All (scores, penalties, timer)
- **T**: Reset Timer only
- **Enter** in duration field: Updates timer duration (supports min.sec format like 3.30 for 3:30)

### Duration Input Format

- **Preset buttons**: Quick selection (0.5m, 1m, 1.5m, 2m, 2.5m, 3m, 5m)
- **Custom input**: Enter time as min.sec (e.g., "3.30" = 3 minutes 30 seconds, "1.45" = 1 minute 45 seconds)
- Click "Set" button or press Enter to apply custom duration

### Scoring Rules

- Score range: 0-9 points
- **Scoring restriction**: Can only score when timer is running
- **Automatic winner**: First to reach 9 points wins immediately
- **Timeout winner**: Highest score when timer expires wins
- Manual +/- buttons and keyboard shortcuts available

## Technical Details

- Built with Python tkinter for cross-platform compatibility
- Multi-threaded timer for smooth countdown
- Score bounds checking (0-12 range enforced)
- Automatic color changes for low timer warnings
- Winner blinking animation with 500ms intervals

## Customization

You can modify colors, fonts, and layout by editing the `scoreboard.py` file:

- Colors defined in hex format (e.g., `#e74c3c` for red)
- Fonts specified as tuples: `("Arial", size, "bold")`
- Timer duration default is 180 seconds (3 minutes)

## License

Open source - feel free to modify and distribute.