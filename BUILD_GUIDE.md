# Karate Scoreboard - Executable Building Guide

This guide explains how to create standalone executables for different operating systems that run without Python installed.

## Prerequisites

- Python 3.8 or higher installed
- PyInstaller package (`pip install pyinstaller`)

## Quick Build (Windows)

**Option 1: Use the automated script (Recommended)**
```batch
build_windows.bat
```

**Option 2: Manual build**
```bash
pyinstaller --onefile --windowed --name="KarateScoreboard" main.py
```

## Alternative Methods for Other Platforms

### macOS/Linux Build Script:
```bash
chmod +x build_unix.sh
./build_unix.sh
```

## Cross-Platform Building

### For macOS:
```bash
# On a Mac system:
pip install pyinstaller
pyinstaller --onefile --windowed --name=KarateScoreboard main.py
```

### For Linux:
```bash
# On a Linux system:
pip install pyinstaller
pyinstaller --onefile --windowed --name=KarateScoreboard main.py
```

## Build Options Explained

- `--onefile`: Creates a single executable file
- `--windowed`: Hides the console window (GUI only)
- `--name=KarateScoreboard`: Sets the executable name
- `--icon=icon.ico`: Adds custom icon (optional)

## File Sizes (Approximate)

- **Windows**: 11-12 MB
- **macOS**: 15-20 MB
- **Linux**: 12-15 MB

## Output Files

After building, you'll find the executable in the `dist/` folder:

- **Windows**: `dist/KarateScoreboard.exe` (~11 MB)
- **macOS**: `dist/KarateScoreboard` (app bundle)
- **Linux**: `dist/KarateScoreboard` (binary)

## Distribution

### Windows
- Share `KarateScoreboard.exe` with anyone
- **No Python installation needed on target systems**
- Works on Windows 7, 8, 10, 11 (64-bit)
- Simply double-click to run

### macOS
- Share the `KarateScoreboard` file
- May need to right-click → Open to bypass Gatekeeper
- Works on macOS 10.12+ (64-bit)

### Linux
- Share the `KarateScoreboard` binary
- Make executable: `chmod +x KarateScoreboard`
- Works on most modern Linux distributions

## Cross-Platform Building

**Important**: You must build on the target platform:
- Build Windows .exe on Windows
- Build macOS app on macOS  
- Build Linux binary on Linux

PyInstaller cannot cross-compile between different operating systems.

## Troubleshooting Build Issues

1. **ModuleNotFoundError**: Ensure all dependencies are installed
2. **Large file size**: Normal for PyInstaller (includes Python runtime)
3. **Antivirus warnings**: Common with PyInstaller executables
4. **Permission errors**: Run terminal as administrator

## Version Updates

When updating the application:
1. Modify source code as needed
2. Test with `python main.py`
3. Rebuild executable with same command
4. Update version info in documentation
5. Test executable on clean system