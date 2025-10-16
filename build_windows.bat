@echo off
echo Building Karate Scoreboard for Windows...
echo.

REM Clean previous builds
if exist "dist" rmdir /s /q "dist"
if exist "build" rmdir /s /q "build"
if exist "*.spec" del "*.spec"

echo Cleaning complete. Building executable...
echo.

REM Build the executable
pyinstaller --onefile --windowed --name="KarateScoreboard" main.py

if exist "dist\KarateScoreboard.exe" (
    echo.
    echo ✓ Build successful!
    echo ✓ Executable created: dist\KarateScoreboard.exe
    for %%I in ("dist\KarateScoreboard.exe") do echo ✓ File size: %%~zI bytes ^(~%%~zI bytes^)
    echo.
    echo You can now distribute dist\KarateScoreboard.exe to any Windows system.
    echo No Python installation required on target systems.
    echo.
) else (
    echo ✗ Build failed! Check the output above for errors.
)

pause