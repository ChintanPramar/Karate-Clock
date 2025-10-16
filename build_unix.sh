#!/bin/bash
echo "Building Karate Scoreboard for macOS/Linux..."
echo ""

# Clean previous builds
if [ -d "dist" ]; then
    rm -rf dist
fi
if [ -d "build" ]; then
    rm -rf build
fi
if [ -f "*.spec" ]; then
    rm *.spec
fi

echo "Cleaning complete. Building executable..."
echo ""

# Build the executable
pyinstaller --onefile --windowed --name="KarateScoreboard" main.py

if [ -f "dist/KarateScoreboard" ]; then
    echo ""
    echo "✓ Build successful!"
    echo "✓ Executable created: dist/KarateScoreboard"
    echo "✓ File size: $(ls -lh dist/KarateScoreboard | awk '{print $5}')"
    echo ""
    echo "You can now distribute dist/KarateScoreboard to other systems."
    echo "No Python installation required on target systems."
    echo ""
    echo "To run: ./dist/KarateScoreboard"
    echo "Make executable: chmod +x dist/KarateScoreboard"
    echo ""
else
    echo "✗ Build failed! Check the output above for errors."
fi