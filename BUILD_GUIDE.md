# Build Instructions for Karate Tournament Scoreboard

## Quick Build (Windows)

1. **Install PyInstaller** (if not already installed):
   ```bash
   pip install pyinstaller
   ```

2. **Build executable**:
   ```bash
   pyinstaller --onefile --windowed --name=KarateScoreboard main.py
   ```

3. **Find executable** in the `dist` folder

## Alternative Methods

### Using the build script:
```bash
python build_exe.py
```

### Using the batch file (Windows):
```
build.bat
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

## Distribution

After building, the `dist` folder contains everything needed for distribution:
- Copy the entire `dist` folder for sharing
- No additional files or dependencies required
- Users can run the executable directly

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