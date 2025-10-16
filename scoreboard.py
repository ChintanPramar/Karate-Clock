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
        
        # Responsive window sizing - get screen dimensions
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        
        # Use 85% of screen size for better responsiveness
        window_width = int(screen_width * 0.85)
        window_height = int(screen_height * 0.85)
        
        # Center the window
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.root.configure(bg="#1e1e1e")  # Modern dark background
        self.root.minsize(1000, 700)  # Reduced minimum size for smaller screens
        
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
        
        # Input focus tracking
        self.input_focused = False
        
        self.setup_ui()
        self.start_timer_update()
        self.setup_keyboard_bindings()
        
    def setup_ui(self):
        """Initialize the user interface with responsive design"""
        # Get screen dimensions for responsive sizing
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Calculate responsive padding based on screen size
        pad_x = max(5, int(screen_width * 0.01))  # 1% of screen width, minimum 5
        pad_y = max(5, int(screen_height * 0.01))  # 1% of screen height, minimum 5
        
        # Main container with responsive styling
        main_frame = tk.Frame(self.root, bg="#1e1e1e")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=pad_x, pady=pad_y)
        
        # Header section
        self.create_header(main_frame)
        
        # Split screen for Red vs Blue with responsive spacing
        split_frame = tk.Frame(main_frame, bg="#1e1e1e")
        split_frame.pack(fill=tk.BOTH, expand=True, pady=(pad_y//2, 0))
        
        # Red side (AKA)
        self.create_competitor_side(split_frame, "RED", "#e74c3c", "left")
        
        # Center controls
        self.create_center_controls(split_frame)
        
        # Blue side (AO)  
        self.create_competitor_side(split_frame, "BLUE", "#3498db", "right")
        
    def create_header(self, parent):
        """Create the header with title and tatami info"""
        header_frame = tk.Frame(parent, bg="#2d2d2d", relief=tk.FLAT, bd=0)
        header_frame.pack(fill=tk.X, pady=(0, 8))
        
        # Very compact header - single row layout
        header_row = tk.Frame(header_frame, bg="#2d2d2d")
        header_row.pack(pady=5)
        
        # Tournament title (smaller and inline)
        self.title_entry = tk.Entry(header_row, font=("Segoe UI", 12, "bold"), width=25,
                                  justify=tk.CENTER, relief=tk.FLAT, bd=0, bg="#3d3d3d", 
                                  fg="white", insertbackground="white")
        self.title_entry.pack(side=tk.LEFT, padx=10)
        self.title_entry.insert(0, "Karate Tournament Championship")
        # Bind Enter key to unfocus and add visual focus feedback
        self.title_entry.bind('<Return>', lambda e: self.root.focus_set())
        self.title_entry.bind('<FocusIn>', lambda e: e.widget.configure(bg="#4d4d4d"))
        self.title_entry.bind('<FocusOut>', lambda e: e.widget.configure(bg="#3d3d3d"))
        
        # Tatami (inline, smaller)
        tk.Label(header_row, text="Tatami:", 
                bg="#2d2d2d", fg="#bdc3c7", font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=(20, 5))
        
        self.tatami_entry = tk.Entry(header_row, font=("Segoe UI", 10, "bold"), width=4,
                                   justify=tk.CENTER, relief=tk.FLAT, bd=0, bg="#3d3d3d",
                                   fg="white", insertbackground="white")
        self.tatami_entry.pack(side=tk.LEFT)
        self.tatami_entry.insert(0, "1")
        # Bind Enter key to unfocus and add visual focus feedback
        self.tatami_entry.bind('<Return>', lambda e: self.root.focus_set())
        self.tatami_entry.bind('<FocusIn>', lambda e: e.widget.configure(bg="#4d4d4d"))
        self.tatami_entry.bind('<FocusOut>', lambda e: e.widget.configure(bg="#3d3d3d"))
        
    def create_competitor_side(self, parent, side_name, color, side):
        """Create responsive competitor side UI (Red or Blue)"""
        # Calculate responsive spacing based on screen size
        screen_width = self.root.winfo_screenwidth()
        responsive_gap = max(4, int(screen_width * 0.005))  # 0.5% of screen width, minimum 4
        
        # Modern side frame with gradient-like effect
        modern_color = "#d32f2f" if side_name == "RED" else "#1976d2"  # More vibrant modern colors
        side_frame = tk.Frame(parent, bg=modern_color, relief=tk.FLAT, bd=0, 
                            highlightthickness=6, highlightbackground=modern_color, 
                            highlightcolor=modern_color)
        if side == "left":
            side_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, responsive_gap))
        else:
            side_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(responsive_gap, 0))
        
        # Responsive spacing based on screen size
        screen_height = self.root.winfo_screenheight()
        header_pady = max(8, int(screen_height * 0.02))  # 2% of screen height, minimum 8
        section_pady = max(8, int(screen_height * 0.015))  # 1.5% of screen height, minimum 8
        
        # Modern side header with responsive typography
        header_frame = tk.Frame(side_frame, bg=modern_color)
        header_frame.pack(pady=header_pady)
        
        # Responsive font sizes
        title_size = max(20, int(screen_height * 0.03))  # Scale with screen height
        subtitle_size = max(10, int(screen_height * 0.015))
        
        # Main title
        header = tk.Label(header_frame, text=f"{side_name}",
                         bg=modern_color, fg="white", font=("Segoe UI", title_size, "bold"))
        header.pack()
        
        # Subtitle
        subtitle = tk.Label(header_frame, text=f"({'AKA' if side_name == 'RED' else 'AO'})",
                          bg=modern_color, fg="#f0f0f0", font=("Segoe UI", subtitle_size))
        subtitle.pack(pady=(2, 0))
        
        # Modern player name section with responsive spacing
        name_frame = tk.Frame(side_frame, bg=modern_color)
        name_frame.pack(pady=section_pady)
        
        tk.Label(name_frame, text="🥋 Fighter", bg=modern_color, fg="#f0f0f0", 
                font=("Segoe UI", 12, "bold")).pack()
        
        name_entry = tk.Entry(name_frame, font=("Segoe UI", 16, "bold"), width=18, 
                            justify=tk.CENTER, relief=tk.FLAT, bd=0, bg="#ffffff", 
                            fg="#2c3e50", insertbackground="#2c3e50")
        name_entry.pack(pady=8)
        name_entry.insert(0, f"{side_name.title()} Fighter")
        # Bind Enter key to unfocus and add visual focus feedback
        name_entry.bind('<Return>', lambda e: self.root.focus_set())
        name_entry.bind('<FocusIn>', lambda e: e.widget.configure(bg="#f0f0f0"))
        name_entry.bind('<FocusOut>', lambda e: e.widget.configure(bg="#ffffff"))
        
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
        """Create responsive scoring controls and display"""
        modern_color = "#d32f2f" if side_name == "RED" else "#1976d2"
        
        # Responsive spacing
        screen_height = self.root.winfo_screenheight()
        section_pady = max(10, int(screen_height * 0.02))  # 2% of screen height
        element_pady = max(8, int(screen_height * 0.015))  # 1.5% of screen height
        
        score_frame = tk.Frame(parent, bg=modern_color)
        score_frame.pack(pady=section_pady)
        
        # Responsive font sizes
        header_size = max(12, int(screen_height * 0.018))
        score_size = max(36, int(screen_height * 0.06))  # Scale score display
        
        # Modern score header with responsive font
        tk.Label(score_frame, text="⚡ SCORE", bg=modern_color, fg="#f0f0f0", 
                font=("Segoe UI", header_size, "bold")).pack()
        
        # Modern score display with responsive styling
        score_var = self.red_score if side_name == "RED" else self.blue_score
        score_display = tk.Label(score_frame, textvariable=score_var, 
                               bg="#ffffff", fg=modern_color, font=("Segoe UI", score_size, "bold"),
                               width=3, relief=tk.FLAT, bd=0, pady=element_pady)
        score_display.pack(pady=element_pady)
        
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
        """Create responsive penalties toggles"""
        modern_color = "#d32f2f" if side_name == "RED" else "#1976d2"
        
        # Responsive spacing
        screen_height = self.root.winfo_screenheight()
        # Use smaller paddings so the Senshu button remains visible on smaller displays
        section_pady = max(4, int(screen_height * 0.008))  # smaller padding
        element_pady = max(2, int(screen_height * 0.006))  # smaller inner padding
        header_size = max(10, int(screen_height * 0.014))  # Responsive font
        
        penalties_frame = tk.Frame(parent, bg=modern_color)
        penalties_frame.pack(pady=section_pady)

        tk.Label(penalties_frame, text="⚠ PENALTIES", bg=modern_color, fg="#f0f0f0",
                font=("Segoe UI", header_size, "bold")).pack()

        penalties_container = tk.Frame(penalties_frame, bg=modern_color)
        # pack with minimal padding to reduce vertical height
        penalties_container.pack(pady=element_pady)

        penalties = self.red_penalties if side_name == "RED" else self.blue_penalties
        penalty_names = ['C1', 'C2', 'C3', 'HC', 'H']

        # Modern penalty buttons in single row
        # create compact penalty buttons (smaller padx/pady)
        for penalty in penalty_names:
            btn = tk.Checkbutton(penalties_container, text=penalty, variable=penalties[penalty],
                               bg="#424242", fg="white", selectcolor="#ff5722",
                               font=("Segoe UI", 9, "bold"), indicatoron=False,
                               width=3, relief=tk.FLAT, bd=0, pady=2)
            btn.pack(side=tk.LEFT, padx=1, pady=1)
    
    def create_sensu_section(self, parent, side_name, color):
        """Create responsive sensu circle toggle"""
        modern_color = "#d32f2f" if side_name == "RED" else "#1976d2"
        # Responsive spacing - minimize vertical spacing to keep Senshu visible
        screen_height = self.root.winfo_screenheight()
        section_pady = max(3, int(screen_height * 0.006))
        element_pady = max(2, int(screen_height * 0.004))
        header_size = max(10, int(screen_height * 0.014))
        button_size = max(14, int(screen_height * 0.02))

        sensu_frame = tk.Frame(parent, bg=modern_color)
        sensu_frame.pack(pady=section_pady)

        tk.Label(sensu_frame, text="🥇 SENSHU", bg=modern_color, fg="#f0f0f0",
                font=("Segoe UI", header_size, "bold")).pack()

        sensu_var = self.red_sensu if side_name == "RED" else self.blue_sensu

        sensu_btn = tk.Checkbutton(sensu_frame, text="●", variable=sensu_var,
                                 bg="#424242", fg="white", selectcolor="#ffc107",
                                 font=("Segoe UI", button_size, "bold"), indicatoron=False,
                                 width=2, height=1, relief=tk.FLAT, bd=0, pady=1)
        sensu_btn.pack(pady=element_pady)

        

    
    def create_center_controls(self, parent):
        """Create responsive center control panel with timer"""
        # Responsive spacing
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        center_padx = max(10, int(screen_width * 0.015))  # 1.5% of screen width
        center_pady = max(5, int(screen_height * 0.01))   # 1% of screen height
        
        center_frame = tk.Frame(parent, bg="#1e1e1e", relief=tk.FLAT, bd=0)
        center_frame.pack(side=tk.LEFT, fill=tk.Y, padx=center_padx, pady=center_pady)
        
        # Responsive timer styling
        timer_pady = max(15, int(screen_height * 0.03))   # 3% of screen height
        timer_padx = max(8, int(screen_width * 0.008))    # 0.8% of screen width
        header_size = max(14, int(screen_height * 0.02))  # Responsive header font
        timer_font_size = max(28, int(screen_height * 0.045))  # Responsive timer font
        
        # Timer section with responsive styling
        timer_frame = tk.Frame(center_frame, bg="#34495e", relief=tk.RAISED, bd=2)
        timer_frame.pack(pady=timer_pady, padx=timer_padx, fill=tk.X)
        
        # Timer header with responsive styling
        header_frame = tk.Frame(timer_frame, bg="#34495e")
        header_frame.pack(pady=(max(10, int(screen_height * 0.015)), max(8, int(screen_height * 0.01))))
        
        tk.Label(header_frame, text="⏱ TIMER", bg="#34495e", fg="#ecf0f1",
                font=("Segoe UI", header_size, "bold")).pack()
        
        # Responsive timer display
        display_frame = tk.Frame(timer_frame, bg="#34495e")
        display_frame.pack(pady=(max(3, int(screen_height * 0.005)), max(10, int(screen_height * 0.015))))
        
        self.timer_display = tk.Label(display_frame, text=self.format_time(self.timer_remaining),
                                    bg="#1a1a1a", fg="#00d4aa", font=("Consolas", timer_font_size, "bold"),
                                    width=7, relief=tk.FLAT, bd=0, 
                                    padx=max(10, int(screen_width * 0.01)), 
                                    pady=max(6, int(screen_height * 0.008)))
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
        # Add visual focus feedback for duration entry
        self.duration_entry.bind('<FocusIn>', lambda e: e.widget.configure(bg="#3c4e60"))
        self.duration_entry.bind('<FocusOut>', lambda e: e.widget.configure(bg="#2c3e50"))
        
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
        """Handle keyboard shortcuts - disabled when input fields are focused"""
        # Check if any input field currently has focus
        focused_widget = self.root.focus_get()
        if isinstance(focused_widget, tk.Entry):
            # If an Entry widget has focus, only handle Enter key to unfocus
            if event.keysym == 'Return':
                self.root.focus_set()  # Remove focus from input field
                return 'break'
            # Let normal typing happen in input fields
            return
            
        # Normal shortcuts when no input field is focused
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
        # Red scoring shortcuts (1, 2, 3)
        elif event.keysym == '1':
            self.adjust_score("RED", 1)
            return 'break'
        elif event.keysym == '2':
            self.adjust_score("RED", 2)
            return 'break'
        elif event.keysym == '3':
            self.adjust_score("RED", 3)
            return 'break'
        # Blue scoring shortcuts (4, 5, 6)
        elif event.keysym == '4':
            self.adjust_score("BLUE", 1)
            return 'break'
        elif event.keysym == '5':
            self.adjust_score("BLUE", 2)
            return 'break'
        elif event.keysym == '6':
            self.adjust_score("BLUE", 3)
            return 'break'
        # Reset shortcuts
        elif event.keysym.lower() == 'r':
            self.reset_all()
            return 'break'
        elif event.keysym.lower() == 't':
            self.reset_timer()
            return 'break'

        # Penalty shortcuts
        # Red penalties: a, s, d, f, g => C1, C2, C3, HC, H
        if event.keysym.lower() in ('a', 's', 'd', 'f', 'g'):
            mapping = {'a': 'C1', 's': 'C2', 'd': 'C3', 'f': 'HC', 'g': 'H'}
            penalty = mapping[event.keysym.lower()]
            self.toggle_penalty('RED', penalty)
            return 'break'

        # Blue penalties: z, x, c, v, b => C1, C2, C3, HC, H
        if event.keysym.lower() in ('z', 'x', 'c', 'v', 'b'):
            mapping = {'z': 'C1', 'x': 'C2', 'c': 'C3', 'v': 'HC', 'b': 'H'}
            penalty = mapping[event.keysym.lower()]
            self.toggle_penalty('BLUE', penalty)
            return 'break'

        # Senshu shortcuts: red 'u', blue 'i'
        if event.keysym.lower() == 'u':
            self.toggle_senshu('RED')
            return 'break'
        if event.keysym.lower() == 'i':
            self.toggle_senshu('BLUE')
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

    def toggle_penalty(self, side, penalty_name):
        """Toggle a penalty checkbox programmatically"""
        if side == 'RED':
            penalty_var = self.red_penalties.get(penalty_name)
        else:
            penalty_var = self.blue_penalties.get(penalty_name)
        if penalty_var is not None:
            penalty_var.set(not penalty_var.get())

    def toggle_senshu(self, side):
        """Toggle senshu for given side and ensure only one senshu active"""
        if side == 'RED':
            self.red_sensu.set(not self.red_sensu.get())
            if self.red_sensu.get():
                self.blue_sensu.set(False)
        else:
            self.blue_sensu.set(not self.blue_sensu.get())
            if self.blue_sensu.get():
                self.red_sensu.set(False)
    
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
        """Stop winner blinking animation and restore original border colors"""
        self.winner_blink_active = False
        
        # Always restore both frames to their default colors (safer approach)
        self.red_side_frame.configure(highlightbackground="#d32f2f", highlightcolor="#d32f2f")
        self.blue_side_frame.configure(highlightbackground="#1976d2", highlightcolor="#1976d2")
        
        # Clear winner side reference
        if hasattr(self, 'winner_side'):
            delattr(self, 'winner_side')
    
    def blink_winner_border(self, side):
        # Winner blinking animation with white border (color only, no size change)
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
    
    def start_tie_blink(self):
        """Start tie blinking animation for both sides"""
        self.winner_blink_active = True
        self.winner_side = "TIE"
        # Store original colors for both sides
        self.original_red_color = "#d32f2f"
        self.original_blue_color = "#1976d2"
        self.blink_tie_borders()
    
    def blink_tie_borders(self):
        """Animate both borders blinking simultaneously for tie"""
        if not self.winner_blink_active:
            return
        
        # Get current state of red frame
        red_highlight = self.red_side_frame.cget("highlightbackground")
        
        # Toggle both frames together
        if red_highlight == "white":
            # Restore original colors for both
            self.red_side_frame.configure(highlightbackground=self.original_red_color, 
                                        highlightcolor=self.original_red_color)
            self.blue_side_frame.configure(highlightbackground=self.original_blue_color, 
                                         highlightcolor=self.original_blue_color)
        else:
            # Apply white border to both
            self.red_side_frame.configure(highlightbackground="white", highlightcolor="white")
            self.blue_side_frame.configure(highlightbackground="white", highlightcolor="white")
        
        self.root.after(500, self.blink_tie_borders)
    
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
        """Handle timer finished - auto-detect winner or tie"""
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
        else:
            # Tie - both sides are winners
            self.red_winner.set(True)
            self.blue_winner.set(True)
            self.start_tie_blink()
    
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
        
        # Reset winners and stop any blinking animation
        self.red_winner.set(False)
        self.blue_winner.set(False)
        
        # Stop winner blinking and ensure borders are reset
        self.winner_blink_active = False
        self.red_side_frame.configure(highlightbackground="#d32f2f", highlightcolor="#d32f2f")
        self.blue_side_frame.configure(highlightbackground="#1976d2", highlightcolor="#1976d2")
        
        # Reset timer
        self.reset_timer()