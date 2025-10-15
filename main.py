#!/usr/bin/env python3
"""
Karate Tournament Scoreboard
Main entry point for the application
"""

import tkinter as tk
from scoreboard import KarateScoreboard

def main():
    """Initialize and run the Karate Tournament Scoreboard application"""
    root = tk.Tk()
    app = KarateScoreboard(root)
    root.mainloop()

if __name__ == "__main__":
    main()