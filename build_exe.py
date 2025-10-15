#!/usr/bin/env python3
"""
Build script for creating executable of Karate Tournament Scoreboard
"""

import os
import subprocess
import sys
import shutil

def build_executable():
    """Build the executable using PyInstaller"""
    
    print("🥋 Building Karate Tournament Scoreboard Executable...")
    print("=" * 60)
    
    # Clean previous builds
    if os.path.exists("dist"):
        print("🧹 Cleaning previous build...")
        shutil.rmtree("dist")
    
    if os.path.exists("build"):
        shutil.rmtree("build")
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--onefile",                    # Single executable file
        "--windowed",                   # No console window (for GUI apps)
        "--name=KarateTournamentScoreboard",  # Name of the executable
        "--icon=karate.ico",           # Icon file (if available)
        "--add-data=README.md;.",      # Include README
        "main.py"                      # Main Python file
    ]
    
    # Remove icon parameter if icon file doesn't exist
    if not os.path.exists("karate.ico"):
        cmd.remove("--icon=karate.ico")
        print("ℹ️  No icon file found, building without custom icon")
    
    try:
        print("🔨 Running PyInstaller...")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Build successful!")
            print(f"📁 Executable created in: {os.path.abspath('dist')}")
            
            # List created files
            if os.path.exists("dist"):
                files = os.listdir("dist")
                print("\n📋 Created files:")
                for file in files:
                    file_path = os.path.join("dist", file)
                    size = os.path.getsize(file_path) / (1024 * 1024)  # MB
                    print(f"   • {file} ({size:.1f} MB)")
            
            print("\n🎉 Ready to distribute! The executable can run on any Windows system.")
            
        else:
            print("❌ Build failed!")
            print("Error output:", result.stderr)
            
    except FileNotFoundError:
        print("❌ PyInstaller not found! Please install it first:")
        print("   pip install pyinstaller")
        return False
    
    return result.returncode == 0

def create_distribution_info():
    """Create distribution information file"""
    
    info_content = """# Karate Tournament Scoreboard - Distribution

## Files Included:
- KarateTournamentScoreboard.exe - Main application executable
- README.md - Application documentation

## System Requirements:
- Windows 10/11 (64-bit recommended)
- No Python installation required
- Minimum 4GB RAM
- Display resolution: 1200x800 or higher

## Installation:
1. Extract all files to a folder of your choice
2. Double-click KarateTournamentScoreboard.exe to run
3. No additional installation required

## Usage:
- Press F11 for fullscreen mode during tournaments
- Use keyboard shortcuts for quick scoring (1-6 keys)
- SPACE to start/pause timer
- R to reset all, T to reset timer only

## Troubleshooting:
- If the app doesn't start, try running as administrator
- Ensure Windows Defender or antivirus isn't blocking the executable
- For support, refer to the README.md file

## Version Information:
Built with PyInstaller for cross-platform compatibility.
Original Python source code available in the project repository.
"""
    
    with open("dist/DISTRIBUTION_INFO.txt", "w", encoding="utf-8") as f:
        f.write(info_content)
    
    print("📄 Created distribution info file")

if __name__ == "__main__":
    success = build_executable()
    
    if success:
        create_distribution_info()
        print("\n🚀 Distribution package ready!")
        print("   Share the 'dist' folder contents with users.")
    else:
        sys.exit(1)