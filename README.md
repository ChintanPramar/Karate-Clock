# Karate Tournament Scoreboard

A Python-based digital scoreboard for karate tournaments with full scoring, timing, and penalty tracking.

## Features

- **Responsive Design**: Automatically adapts to different screen sizes and resolutions
- **Modern Flat Design**: Complete UI overhaul with contemporary styling and dark theme  
- **Split-screen layout**: Red (AKA) vs Blue (AO) competitors with vibrant modern colors
- **Fullscreen Support**: Press F11 to toggle fullscreen mode for tournaments
- **Smart Keyboard Scoring**: Number keys (1,2,3 for Red, 4,5,6 for Blue) with intelligent input field detection
- **Adjustable timer**: Configurable duration with preset buttons (0.5m-5m) and custom min.sec entry
- **Scoring system**: Scores from 0-9 with modern UI and keyboard shortcuts
- **Automatic winner**: First fighter to reach 9 points wins immediately
- **Penalty tracking**: Modern toggle buttons for C1, C2, C3, HC, H penalties
- **Senshu indicator**: Enhanced senshu circles for first-point advantage
- **Editable fields**: Tournament title, tatami number, and fighter names with modern styling
- **Winner features**:
  - Automatic winner detection (first to 9 points or highest score at timeout)
  - TIE detection (both sides blink when scores are equal at timeout)
  - White border blinking animation for winning side(s)
  - No intrusive popups - clean winner indication

## Requirements

- Python 3.6 or higher
- tkinter (usually included with Python)

## Installation

### Option 1: Standalone Executable (Recommended)
**No Python Installation Required!**

**Windows:**
- Download `KarateScoreboard.exe` from the `dist` folder
- Double-click to run on any Windows 7/8/10/11 system (64-bit)
- File size: ~11 MB

**macOS/Linux:**
- Use the build scripts to create executables for your platform
- See `BUILD_GUIDE.md` for detailed instructions

### Option 2: Run from Source Code
1. Clone or download this repository
2. Install Python 3.8 or higher
3. No additional packages required - uses built-in tkinter

## Usage

### Using the Standalone Executable:
- **Windows**: Double-click `KarateScoreboard.exe`
- **macOS/Linux**: Run `./KarateScoreboard` from terminal
- Press F11 for fullscreen tournament mode
- **No Python installation required!**

### Running from Source:
```bash
python main.py
```

### Building Your Own Executable:
**Windows:**
```batch
build_windows.bat
```

**macOS/Linux:**
```bash
chmod +x build_unix.sh
./build_unix.sh
```

See `BUILD_GUIDE.md` for detailed building instructions.

### Controls

- **Timer**: Use preset buttons (0.5m to 5m) or enter custom duration in min.sec format (e.g., 3.30 = 3:30), then START/PAUSE/RESET
- **Scoring**: Use +/- buttons or quick score buttons (+1, +2, +3)
- **Penalties**: Click penalty buttons to toggle (C1, C2, C3, HC, H)  
- **Senshu**: Click the circle button to mark first-point advantage
- **Winner**: Automatic detection with background blinking animation
- **Reset All**: Clears all scores, penalties, and resets timer

### Keyboard Shortcuts

- **Spacebar**: Start/Pause timer (disabled when typing in input fields)
- **F11**: Toggle fullscreen mode
- **ESC**: Exit fullscreen mode
- **1, 2, 3**: Add 1, 2, or 3 points to Red fighter (disabled when typing)
- **4, 5, 6**: Add 1, 2, or 3 points to Blue fighter (disabled when typing)
- **R**: Reset All (scores, penalties, timer) (disabled when typing)
- **T**: Reset Timer only (disabled when typing)
- **Enter** in any input field: Unfocus input and re-enable shortcuts
- **Enter** in duration field: Updates timer duration and unfocuses (supports min.sec format like 3.30 for 3:30)

### Duration Input Format

- **Preset buttons**: Quick selection (0.5m, 1m, 1.5m, 2m, 2.5m, 3m, 5m)
- **Custom input**: Enter time as min.sec (e.g., "3.30" = 3 minutes 30 seconds, "1.45" = 1 minute 45 seconds)
- Click "Set" button or press Enter to apply custom duration

### Scoring Rules

- Score range: 0-9 points
- **Flexible scoring**: Can score at any time (no timer restrictions)
- **Automatic winner**: First to reach 9 points wins immediately
- **Timeout results**: 
  - Higher score wins (border blinks on winning side)
  - Equal scores = TIE (both sides blink simultaneously)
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