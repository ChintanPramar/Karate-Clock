# 🥋 Karate Tournament Scoreboard - Executable Distribution

## 📦 What's Included

This distribution contains a standalone executable version of the Karate Tournament Scoreboard that can run on any Windows system without requiring Python installation.

### Files:
- **KarateScoreboard.exe** - Main application (11.2 MB)
- **README.md** - Complete documentation
- **DISTRIBUTION_INFO.txt** - Quick setup guide

## 🖥️ System Requirements

- **Operating System**: Windows 10/11 (64-bit recommended)
- **Memory**: 4GB RAM minimum
- **Display**: 1200x800 resolution or higher
- **No Python installation required**
- **No additional dependencies needed**

## 🚀 Installation & Usage

### Simple Setup:
1. Download and extract all files to any folder
2. Double-click `KarateScoreboard.exe` to run
3. That's it! No installation process needed

### First Run:
- The application may take a few seconds to start (one-time extraction)
- Windows Defender might scan the file (this is normal)
- If prompted, allow the application to run

## 🎮 Quick Start Guide

### Tournament Mode:
1. **Press F11** for fullscreen presentation mode
2. **Enter fighter names** and tournament details
3. **Set timer duration** using preset buttons or custom time
4. **Press SPACE** to start the match timer

### Scoring (Only when timer is running):
- **Keys 1, 2, 3**: Add 1, 2, or 3 points to Red fighter
- **Keys 4, 5, 6**: Add 1, 2, or 3 points to Blue fighter
- **Click buttons**: Alternative to keyboard scoring

### Match Control:
- **SPACE**: Start/Pause timer
- **T**: Reset timer only
- **R**: Reset everything (scores, penalties, timer)
- **ESC**: Exit fullscreen mode

## 🏆 Tournament Features

- **Professional timer** with customizable duration
- **Automatic winner detection** at 9 points
- **Penalty tracking** (C1, C2, C3, HC, H)
- **Senshu indicator** for first-point advantage
- **Winner highlighting** with border animation
- **Split-screen Red vs Blue** layout

## 🔧 Troubleshooting

### If the app won't start:
1. **Run as Administrator** (right-click → Run as administrator)
2. **Check Windows Defender** - add folder to exceptions if needed
3. **Verify system requirements** - ensure Windows 10/11
4. **Restart computer** if other applications are interfering

### Performance Tips:
- **Close other applications** for best performance during tournaments
- **Use fullscreen mode** (F11) for presentations
- **Ensure stable power supply** during important matches

## 📱 Cross-Platform Notes

### Current Version:
- **Windows**: ✅ Native executable included
- **macOS**: ⚠️ Would need separate build with PyInstaller on Mac
- **Linux**: ⚠️ Would need separate build with PyInstaller on Linux

### For Other Operating Systems:
To create executables for macOS or Linux, you would need to:
1. Install Python 3.8+ on the target OS
2. Install dependencies: `pip install pyinstaller`
3. Run: `pyinstaller --onefile --windowed main.py`

## 📋 Technical Details

### Build Information:
- **Built with**: PyInstaller 6.16.0
- **Python Version**: 3.13.6
- **GUI Framework**: tkinter (built-in)
- **Executable Size**: ~11.2 MB
- **Startup Time**: 2-3 seconds (cold start)

### Security:
- **Code Signed**: Not digitally signed (may trigger antivirus warnings)
- **Open Source**: All source code available in project repository
- **No Network Access**: Application runs completely offline
- **No Data Collection**: No telemetry or user data collection

## 🎯 Distribution

### For Tournament Organizers:
1. **Copy the `dist` folder** to a USB drive
2. **Extract on tournament computers** as needed
3. **Test before events** to ensure compatibility
4. **Keep backup copies** on multiple devices

### Sharing with Others:
- **Zip the dist folder** for easy sharing
- **Include this README** for user guidance
- **Test on target systems** before important events
- **Provide technical support contact** if needed

## 📞 Support

For technical support or questions:
- Check the main README.md for detailed documentation
- Review keyboard shortcuts in the application header
- Verify system requirements match your setup

---

**Version**: 1.0 (October 2025)  
**Built for**: Windows 10/11 64-bit  
**License**: Open Source  
**Created with**: Python + PyInstaller