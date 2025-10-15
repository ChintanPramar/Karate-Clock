"""
Karate Tournament Scoreboard GUI Application
Built with tkinter for tournament scoring and timing
"""

import tkinter as tk
from tkinter import ttk
import threading
import time

class KarateScoreboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Karate Tournament Scoreboard")
        self.root.geometry("1400x900")
        self.root.configure(bg="#1e1e1e")  # Modern dark background
        self.root.minsize(1200, 800)  # Set minimum size
        
        # Application state
        self.timer_duration = 180  # 3 minutes default
        self.timer_remaining = self.timer_duration
        self.timer_running = False
        self.timer_thread = None
        
        # Scores (0-12 range)
        self.red_score = tk.IntVar(value=0)
        self.blue_score = tk.IntVar(value=0)
        
        # Penalties
        self.red_penalties = {
            'C1': tk.BooleanVar(),
            'C2': tk.BooleanVar(), 
            'C3': tk.BooleanVar(),
            'HC': tk.BooleanVar(),
            'H': tk.BooleanVar()
        }
        self.blue_penalties = {
            'C1': tk.BooleanVar(),
            'C2': tk.BooleanVar(),
            'C3': tk.BooleanVar(), 
            'HC': tk.BooleanVar(),
            'H': tk.BooleanVar()
        }
        
        # Sensu flags
        self.red_sensu = tk.BooleanVar()
        self.blue_sensu = tk.BooleanVar()
        
        # Winner state
        self.red_winner = tk.BooleanVar()
        self.blue_winner = tk.BooleanVar()
        self.winner_blink_active = False
        
        # Fullscreen state
        self.is_fullscreen = False
        
        self.setup_ui()
        self.start_timer_update()
        self.setup_keyboard_bindings()
        
    def setup_ui(self):
        """Initialize the user interface"""
        # Main container with modern styling
        main_frame = tk.Frame(self.root, bg="#1e1e1e")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Header section
        self.create_header(main_frame)
        
        # Split screen for Red vs Blue with modern spacing
        split_frame = tk.Frame(main_frame, bg="#1e1e1e")
        split_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        # Red side (AKA)
        self.create_competitor_side(split_frame, "RED", "#e74c3c", "left")
        
        # Center controls
        self.create_center_controls(split_frame)
        
        # Blue side (AO)  
        self.create_competitor_side(split_frame, "BLUE", "#3498db", "right")
        
    def create_header(self, parent):
        """Create the header with title and tatami info"""
        header_frame = tk.Frame(parent, bg="#2d2d2d", relief=tk.FLAT, bd=0)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Main header container
        header_container = tk.Frame(header_frame, bg="#2d2d2d")
        header_container.pack(pady=15)
        
        # Tournament title section with modern styling
        title_section = tk.Frame(header_container, bg="#2d2d2d")
        title_section.pack(pady=(10, 15))
        
        tk.Label(title_section, text="🥋 Tournament", 
                bg="#2d2d2d", fg="#bdc3c7", font=("Segoe UI", 14, "bold")).pack()
        
        self.title_entry = tk.Entry(title_section, font=("Segoe UI", 16, "bold"), width=35,
                                  justify=tk.CENTER, relief=tk.FLAT, bd=0, bg="#3d3d3d", 
                                  fg="white", insertbackground="white")
        self.title_entry.pack(pady=8)
        self.title_entry.insert(0, "Karate Tournament Championship")
        
        # Tatami and controls section
        controls_section = tk.Frame(header_container, bg="#2d2d2d")
        controls_section.pack()
        
        # Tatami entry with modern styling
        tatami_container = tk.Frame(controls_section, bg="#2d2d2d")
        tatami_container.pack(side=tk.LEFT, padx=20)
        
        tk.Label(tatami_container, text="🏟 Tatami", 
                bg="#2d2d2d", fg="#bdc3c7", font=("Segoe UI", 12, "bold")).pack()
        
        self.tatami_entry = tk.Entry(tatami_container, font=("Segoe UI", 14, "bold"), width=8,
                                   justify=tk.CENTER, relief=tk.FLAT, bd=0, bg="#3d3d3d",
                                   fg="white", insertbackground="white")
        self.tatami_entry.pack(pady=5)
        self.tatami_entry.insert(0, "1")
        
        # Keyboard shortcuts info with modern styling
        shortcuts_container = tk.Frame(controls_section, bg="#2d2d2d")
        shortcuts_container.pack(side=tk.RIGHT, padx=20)
        
        tk.Label(shortcuts_container, text="⌨ Shortcuts", 
                bg="#2d2d2d", fg="#bdc3c7", font=("Segoe UI", 12, "bold")).pack()
        
        shortcuts_text = tk.Label(shortcuts_container, 
                                text="SPACE: Timer  •  1-3: Red  •  4-6: Blue  •  R: Reset All  •  T: Timer Reset\nF11: Fullscreen  •  ESC: Exit Fullscreen",
                                bg="#2d2d2d", fg="#95a5a6", font=("Segoe UI", 9))
        shortcuts_text.pack(pady=5)
        
    def create_competitor_side(self, parent, side_name, color, side):
        """Create competitor side UI (Red or Blue)"""
        # Modern side frame with gradient-like effect
        modern_color = "#d32f2f" if side_name == "RED" else "#1976d2"  # More vibrant modern colors
        side_frame = tk.Frame(parent, bg=modern_color, relief=tk.FLAT, bd=0, 
                            highlightthickness=6, highlightbackground=modern_color, 
                            highlightcolor=modern_color)
        if side == "left":
            side_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))
        else:
            side_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(8, 0))
        
        # Modern side header with better typography
        header_frame = tk.Frame(side_frame, bg=modern_color)
        header_frame.pack(pady=20)
        
        # Main title
        header = tk.Label(header_frame, text=f"{side_name}",
                         bg=modern_color, fg="white", font=("Segoe UI", 28, "bold"))
        header.pack()
        
        # Subtitle
        subtitle = tk.Label(header_frame, text=f"({'AKA' if side_name == 'RED' else 'AO'})",
                          bg=modern_color, fg="#f0f0f0", font=("Segoe UI", 14))
        subtitle.pack(pady=(2, 0))
        
        # Modern player name section
        name_frame = tk.Frame(side_frame, bg=modern_color)
        name_frame.pack(pady=15)
        
        tk.Label(name_frame, text="🥋 Fighter", bg=modern_color, fg="#f0f0f0", 
                font=("Segoe UI", 12, "bold")).pack()
        
        name_entry = tk.Entry(name_frame, font=("Segoe UI", 16, "bold"), width=18, 
                            justify=tk.CENTER, relief=tk.FLAT, bd=0, bg="#ffffff", 
                            fg="#2c3e50", insertbackground="#2c3e50")
        name_entry.pack(pady=8)
        name_entry.insert(0, f"{side_name.title()} Fighter")
        
        if side_name == "RED":
            self.red_name_entry = name_entry
        else:
            self.blue_name_entry = name_entry
            
        # Score display and controls
        self.create_score_section(side_frame, side_name, color)
        
        # Penalties section
        self.create_penalties_section(side_frame, side_name, color)
        
        # Sensu section
        self.create_sensu_section(side_frame, side_name, color)
        
        # Store side frame reference for background blinking
        if side_name == "RED":
            self.red_side_frame = side_frame
        else:
            self.blue_side_frame = side_frame
        
    def create_score_section(self, parent, side_name, color):
        """Create scoring controls and display"""
        modern_color = "#d32f2f" if side_name == "RED" else "#1976d2"
        score_frame = tk.Frame(parent, bg=modern_color)
        score_frame.pack(pady=25)
        
        # Modern score header
        tk.Label(score_frame, text="⚡ SCORE", bg=modern_color, fg="#f0f0f0", 
                font=("Segoe UI", 16, "bold")).pack()
        
        # Modern score display with better styling
        score_var = self.red_score if side_name == "RED" else self.blue_score
        score_display = tk.Label(score_frame, textvariable=score_var, 
                               bg="#ffffff", fg=modern_color, font=("Segoe UI", 56, "bold"),
                               width=3, relief=tk.FLAT, bd=0, pady=15)
        score_display.pack(pady=15)
        
        # Modern control buttons with better spacing
        controls_frame = tk.Frame(score_frame, bg=modern_color)
        controls_frame.pack(pady=10)
        
        # Smaller +/- buttons with modern styling
        tk.Button(controls_frame, text="−", font=("Segoe UI", 14, "bold"),
                 command=lambda: self.adjust_score(side_name, -1),
                 bg="#424242", fg="white", width=3, height=1, relief=tk.FLAT, bd=0).pack(side=tk.LEFT, padx=3)
        
        tk.Button(controls_frame, text="+", font=("Segoe UI", 14, "bold"),
                 command=lambda: self.adjust_score(side_name, 1),
                 bg="#4caf50", fg="white", width=3, height=1, relief=tk.FLAT, bd=0).pack(side=tk.LEFT, padx=3)
        
        # Modern quick score buttons
        quick_frame = tk.Frame(score_frame, bg=modern_color)
        quick_frame.pack(pady=15)
        
        for points in [1, 2, 3]:
            tk.Button(quick_frame, text=f"+{points}", font=("Segoe UI", 12, "bold"),
                     command=lambda p=points: self.adjust_score(side_name, p),
                     bg="#ff9800", fg="white", width=4, height=1, 
                     relief=tk.FLAT, bd=0, pady=4).pack(side=tk.LEFT, padx=3)
        
    def create_penalties_section(self, parent, side_name, color):
        """Create penalties toggles"""
        modern_color = "#d32f2f" if side_name == "RED" else "#1976d2"
        penalties_frame = tk.Frame(parent, bg=modern_color)
        penalties_frame.pack(pady=15)
        
        tk.Label(penalties_frame, text="⚠ PENALTIES", bg=modern_color, fg="#f0f0f0",
                font=("Segoe UI", 12, "bold")).pack()
        
        penalties_container = tk.Frame(penalties_frame, bg=modern_color)
        penalties_container.pack(pady=8)
        
        penalties = self.red_penalties if side_name == "RED" else self.blue_penalties
        penalty_names = ['C1', 'C2', 'C3', 'HC', 'H']
        
        # Modern penalty buttons in single row
        for penalty in penalty_names:
            btn = tk.Checkbutton(penalties_container, text=penalty, variable=penalties[penalty],
                               bg="#424242", fg="white", selectcolor="#ff5722",
                               font=("Segoe UI", 10, "bold"), indicatoron=False,
                               width=4, relief=tk.FLAT, bd=0, pady=4)
            btn.pack(side=tk.LEFT, padx=2)
    
    def create_sensu_section(self, parent, side_name, color):
        """Create sensu circle toggle"""
        modern_color = "#d32f2f" if side_name == "RED" else "#1976d2"
        sensu_frame = tk.Frame(parent, bg=modern_color)
        sensu_frame.pack(pady=20)
        
        tk.Label(sensu_frame, text="🥇 SENSHU", bg=modern_color, fg="#f0f0f0",
                font=("Segoe UI", 12, "bold")).pack()
        
        sensu_var = self.red_sensu if side_name == "RED" else self.blue_sensu
        
        sensu_btn = tk.Checkbutton(sensu_frame, text="●", variable=sensu_var,
                                 bg="#424242", fg="white", selectcolor="#ffc107",
                                 font=("Segoe UI", 24, "bold"), indicatoron=False,
                                 width=4, height=1, relief=tk.FLAT, bd=0, pady=5)
        sensu_btn.pack(pady=8)
        

    
    def create_center_controls(self, parent):
        """Create center control panel with timer"""
        center_frame = tk.Frame(parent, bg="#1e1e1e", relief=tk.FLAT, bd=0)
        center_frame.pack(side=tk.LEFT, fill=tk.Y, padx=20, pady=10)
        
        # Timer section with modern styling
        timer_frame = tk.Frame(center_frame, bg="#34495e", relief=tk.RAISED, bd=2)
        timer_frame.pack(pady=30, padx=10, fill=tk.X)
        
        # Timer header with modern styling
        header_frame = tk.Frame(timer_frame, bg="#34495e")
        header_frame.pack(pady=(15, 10))
        
        tk.Label(header_frame, text="⏱ TIMER", bg="#34495e", fg="#ecf0f1",
                font=("Segoe UI", 18, "bold")).pack()
        
        # Modern timer display with better styling
        display_frame = tk.Frame(timer_frame, bg="#34495e")
        display_frame.pack(pady=(5, 15))
        
        self.timer_display = tk.Label(display_frame, text=self.format_time(self.timer_remaining),
                                    bg="#1a1a1a", fg="#00d4aa", font=("Consolas", 42, "bold"),
                                    width=7, relief=tk.FLAT, bd=0, padx=15, pady=8)
        self.timer_display.pack()
        
        # Modern duration controls
        duration_frame = tk.Frame(timer_frame, bg="#34495e")
        duration_frame.pack(pady=(10, 15), padx=15)
        
        # Duration header
        tk.Label(duration_frame, text="⚙ Duration", bg="#34495e", fg="#bdc3c7",
                font=("Segoe UI", 12, "bold")).pack(pady=(0, 8))
        
        # Preset duration buttons with modern styling
        preset_container = tk.Frame(duration_frame, bg="#34495e")
        preset_container.pack(pady=5)
        
        preset_frame1 = tk.Frame(preset_container, bg="#34495e")
        preset_frame1.pack(pady=2)
        
        preset_frame2 = tk.Frame(preset_container, bg="#34495e")
        preset_frame2.pack(pady=2)
        
        # Modern preset buttons - first row
        for minutes in [0.5, 1.5, 2.5]:
            text = f"{minutes}m"
            tk.Button(preset_frame1, text=text, 
                     command=lambda m=minutes: self.set_duration_minutes(m),
                     bg="#5dade2", fg="white", font=("Segoe UI", 9, "bold"),
                     width=4, relief=tk.FLAT, bd=0, pady=3).pack(side=tk.LEFT, padx=2)
        
        # Modern preset buttons - second row
        for minutes in [1, 2, 3, 5]:
            tk.Button(preset_frame2, text=f"{minutes}m", 
                     command=lambda m=minutes: self.set_duration_minutes(m),
                     bg="#5dade2", fg="white", font=("Segoe UI", 9, "bold"),
                     width=4, relief=tk.FLAT, bd=0, pady=3).pack(side=tk.LEFT, padx=2)
        
        # Modern custom duration entry
        custom_frame = tk.Frame(duration_frame, bg="#34495e")
        custom_frame.pack(pady=(8, 5))
        
        tk.Label(custom_frame, text="Custom:", bg="#34495e", fg="#bdc3c7",
                font=("Segoe UI", 10, "bold")).pack()
        
        entry_frame = tk.Frame(custom_frame, bg="#34495e")
        entry_frame.pack(pady=5)
        
        self.duration_var = tk.StringVar(value="3.00")
        self.duration_entry = tk.Entry(entry_frame, textvariable=self.duration_var,
                                width=8, font=("Consolas", 11), justify=tk.CENTER,
                                relief=tk.FLAT, bd=0, bg="#2c3e50", fg="white",
                                insertbackground="white")
        self.duration_entry.pack(side=tk.LEFT, padx=2)
        self.duration_entry.bind('<Return>', self.update_timer_duration)
        
        tk.Button(entry_frame, text="SET", 
                 command=self.on_set_duration_click,
                 bg="#e67e22", fg="white", font=("Segoe UI", 9, "bold"),
                 width=4, relief=tk.FLAT, bd=0, pady=2).pack(side=tk.LEFT, padx=2)
        
        # Modern timer control buttons
        controls_frame = tk.Frame(timer_frame, bg="#34495e")
        controls_frame.pack(pady=(15, 20))
        
        button_style = {
            "font": ("Segoe UI", 11, "bold"),
            "width": 10,
            "relief": tk.FLAT,
            "bd": 0,
            "pady": 6
        }
        
        self.start_btn = tk.Button(controls_frame, text="▶ START", 
                                 command=self.start_timer,
                                 bg="#27ae60", fg="white", **button_style)
        self.start_btn.pack(pady=3)
        
        self.pause_btn = tk.Button(controls_frame, text="⏸ PAUSE", 
                                 command=self.pause_timer,
                                 bg="#f39c12", fg="white", **button_style)
        self.pause_btn.pack(pady=3)
        
        self.reset_btn = tk.Button(controls_frame, text="🔄 RESET", 
                                 command=self.reset_timer,
                                 bg="#e74c3c", fg="white", **button_style)
        self.reset_btn.pack(pady=3)
        
        # Modern Reset All button - positioned better
        reset_all_frame = tk.Frame(center_frame, bg="#1e1e1e")
        reset_all_frame.pack(pady=20)
        
        tk.Button(reset_all_frame, text="🔄 RESET ALL", 
                 command=self.reset_all,
                 bg="#8e44ad", fg="white", font=("Segoe UI", 12, "bold"),
                 width=12, relief=tk.FLAT, bd=0, pady=6).pack()
    
    def setup_keyboard_bindings(self):
        """Setup keyboard shortcuts"""
        self.root.bind('<Key>', self.on_key_press)
        self.root.focus_set()  # Make sure root can receive key events
    
    def on_key_press(self, event):
        """Handle keyboard shortcuts"""
        if event.keysym == 'space':
            self.toggle_timer()
            return 'break'  # Prevent default space behavior
        elif event.keysym == 'F11':
            self.toggle_fullscreen()
            return 'break'
        elif event.keysym == 'Escape':
            if self.is_fullscreen:
                self.toggle_fullscreen()
            return 'break'
        # Red scoring shortcuts (1, 2, 3) - only when timer is running
        elif event.keysym == '1' and self.timer_running:
            self.adjust_score("RED", 1)
            return 'break'
        elif event.keysym == '2' and self.timer_running:
            self.adjust_score("RED", 2)
            return 'break'
        elif event.keysym == '3' and self.timer_running:
            self.adjust_score("RED", 3)
            return 'break'
        # Blue scoring shortcuts (4, 5, 6) - only when timer is running
        elif event.keysym == '4' and self.timer_running:
            self.adjust_score("BLUE", 1)
            return 'break'
        elif event.keysym == '5' and self.timer_running:
            self.adjust_score("BLUE", 2)
            return 'break'
        elif event.keysym == '6' and self.timer_running:
            self.adjust_score("BLUE", 3)
            return 'break'
        # Reset shortcuts
        elif event.keysym.lower() == 'r':
            self.reset_all()
            return 'break'
        elif event.keysym.lower() == 't':
            self.reset_timer()
            return 'break'
    
    def toggle_timer(self):
        """Toggle timer start/pause with spacebar"""
        if self.timer_running:
            self.pause_timer()
        else:
            self.start_timer()
    
    def toggle_fullscreen(self):
        """Toggle fullscreen mode with F11"""
        self.is_fullscreen = not self.is_fullscreen
        self.root.attributes('-fullscreen', self.is_fullscreen)
        if not self.is_fullscreen:
            self.root.geometry("1200x800")  # Restore original size
    
    def adjust_score(self, side, amount):
        """Adjust score with bounds checking (0-9) and auto-winner at 9"""
        # Only allow scoring when timer is running
        if not self.timer_running:
            return
            
        if side == "RED":
            new_score = max(0, min(9, self.red_score.get() + amount))
            self.red_score.set(new_score)
            if new_score == 9:
                self.declare_winner("RED")
        else:
            new_score = max(0, min(9, self.blue_score.get() + amount))
            self.blue_score.set(new_score)
            if new_score == 9:
                self.declare_winner("BLUE")
    
    def declare_winner(self, side):
        """Declare a winner and stop timer"""
        self.timer_running = False
        if side == "RED":
            self.red_winner.set(True)
            self.blue_winner.set(False)
            self.start_winner_blink("RED")
        else:
            self.blue_winner.set(True)
            self.red_winner.set(False)
            self.start_winner_blink("BLUE")
    
    def start_winner_blink(self, side):
        """Start winner border blinking animation"""
        self.winner_blink_active = True
        self.winner_side = side
        # Store original border color (same as background)
        self.original_border_color = "#d32f2f" if side == "RED" else "#1976d2"
        self.blink_winner_border(side)
    
    def stop_winner_blink(self):
        """Stop winner blinking animation and restore original border color"""
        self.winner_blink_active = False
        if hasattr(self, 'winner_side'):
            frame = self.red_side_frame if self.winner_side == "RED" else self.blue_side_frame
            frame.configure(highlightbackground=self.original_border_color, 
                          highlightcolor=self.original_border_color)
    
    def blink_winner_border(self, side):
        """Animate winner border blinking with white border (color only, no size change)"""
        if not self.winner_blink_active:
            return
            
        frame = self.red_side_frame if side == "RED" else self.blue_side_frame
        current_highlight = frame.cget("highlightbackground")
        
        # Toggle between original color and white border (same dimensions)
        if current_highlight == "white":
            # Restore original border color
            frame.configure(highlightbackground=self.original_border_color, 
                          highlightcolor=self.original_border_color)
        else:
            # Apply white border (same size, just color change)
            frame.configure(highlightbackground="white", highlightcolor="white")
        
        self.root.after(500, lambda: self.blink_winner_border(side))
    
    def format_time(self, seconds):
        """Format time as MM:SS"""
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{minutes:02d}:{seconds:02d}"
    
    def set_duration_minutes(self, minutes):
        """Set timer duration using preset buttons"""
        # Convert to min.sec format for display
        total_seconds = int(minutes * 60)
        mins = total_seconds // 60
        secs = total_seconds % 60
        self.duration_var.set(f"{mins}.{secs:02d}")
        self.timer_duration = total_seconds
        if not self.timer_running:
            self.timer_remaining = self.timer_duration
    
    def update_timer_duration(self, event=None):
        """Update timer duration from entry - supports min.sec format"""
        try:
            duration_str = self.duration_var.get().strip()
            if '.' in duration_str:
                # Parse min.sec format (e.g., "3.30" = 3 minutes 30 seconds)
                parts = duration_str.split('.')
                minutes = int(parts[0])
                seconds = int(parts[1]) if len(parts) > 1 and parts[1] else 0
                self.timer_duration = minutes * 60 + seconds
            else:
                # Parse as decimal minutes (e.g., "3.5" = 3.5 minutes)
                minutes = float(duration_str)
                self.timer_duration = int(minutes * 60)
            
            if not self.timer_running:
                self.timer_remaining = self.timer_duration
                
            # Unfocus the entry widget
            self.root.focus_set()
                
        except (ValueError, IndexError):
            pass  # Ignore invalid duration input
    
    def on_set_duration_click(self):
        """Handle Set button click - update duration and unfocus input"""
        self.update_timer_duration()
        self.duration_entry.selection_clear()
        self.root.focus_set()
    
    def start_timer(self):
        """Start the countdown timer"""
        if not self.timer_running:
            self.timer_running = True
            self.timer_thread = threading.Thread(target=self.timer_countdown)
            self.timer_thread.daemon = True
            self.timer_thread.start()
    
    def pause_timer(self):
        """Pause the countdown timer"""
        self.timer_running = False
    
    def reset_timer(self):
        """Reset timer to initial duration"""
        self.timer_running = False
        self.timer_remaining = self.timer_duration
    
    def timer_countdown(self):
        """Timer countdown thread"""
        while self.timer_running and self.timer_remaining > 0:
            time.sleep(1)
            if self.timer_running:
                self.timer_remaining -= 1
        
        if self.timer_remaining <= 0:
            self.timer_running = False
            self.root.after(0, self.on_timer_finished)
    
    def on_timer_finished(self):
        """Handle timer finished - auto-detect winner"""
        red_score = self.red_score.get()
        blue_score = self.blue_score.get()
        
        if red_score > blue_score:
            self.red_winner.set(True)
            self.blue_winner.set(False)
            self.start_winner_blink("RED")
        elif blue_score > red_score:
            self.blue_winner.set(True)
            self.red_winner.set(False)
            self.start_winner_blink("BLUE")
    
    def start_timer_update(self):
        """Start timer display update loop"""
        self.update_timer_display()
    
    def update_timer_display(self):
        """Update timer display"""
        self.timer_display.config(text=self.format_time(self.timer_remaining))
        
        # Change color when time is low
        if self.timer_remaining <= 30:
            self.timer_display.config(fg="#ff0000")
        elif self.timer_remaining <= 60:
            self.timer_display.config(fg="#ffff00")
        else:
            self.timer_display.config(fg="#00ff00")
        
        self.root.after(100, self.update_timer_display)
    
    def reset_all(self):
        """Reset all scores, penalties, and timer"""
        # Reset scores
        self.red_score.set(0)
        self.blue_score.set(0)
        
        # Reset penalties
        for penalty_dict in [self.red_penalties, self.blue_penalties]:
            for penalty_var in penalty_dict.values():
                penalty_var.set(False)
        
        # Reset sensu
        self.red_sensu.set(False)
        self.blue_sensu.set(False)
        
        # Reset winners
        self.red_winner.set(False)
        self.blue_winner.set(False)
        self.stop_winner_blink()
        
        # Reset timer
        self.reset_timer()