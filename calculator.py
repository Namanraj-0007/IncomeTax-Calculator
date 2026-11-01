# ©️ Made By Namandip Raj
"""
Advanced 4K & 3D Income Tax Calculator & Financial Studio - FY 2024-25 / FY 2025-26
Ultra-High-Definition (4K DPI-Aware) & 3D Tactile Interface:
- Per-Monitor High-DPI (4K/Retina) Sharpness & Vector Typography
- 3D Neumorphic / Tactile Beveled Cards, Sunken Digital Data Wells, & 3D Elevated Buttons
- Genuine Matplotlib 3D Volumetric Projections (bar3d, lighting, perspective depth)
- Union Budget 2024 (Finance Act 2024) Precision Tax Engine
  * Standard Deduction: ₹75,000 (New) / ₹50,000 (Old)
  * Section 87A Rebate: Income up to ₹7.75 Lakhs (salaried) pays ₹0 Tax!
  * Section 87A Marginal Relief calculation
  * Capital Gains Tax Studio: Equity STCG @ 20% & Equity LTCG @ 12.5% (>₹1.25L exemption)
  * Presumptive Taxation: Section 44ADA (Professionals @ 50%) & Section 44AD (Businesses @ 6%/8%)
  * Section 80CCD(2) Employer NPS up to 14% for all employers in both regimes
  * Family Pension Deduction up to ₹25,000
- 3D Live Comparison Slider & Quick Amount Chips (₹5L - ₹1Cr)
- Wealth Calculators: SIP, Lumpsum, PPF, NPS, Loan EMI
- Multi-format Exports: Branded PDF, Excel, JSON, and Clipboard Copy

©️ Made By Namandip Raj
"""

import os
import sys
import tempfile
import webbrowser
from typing import Dict, Any, List
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import datetime

# Enable Windows 4K / High-DPI Per-Monitor Awareness
try:
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # Per-monitor DPI aware (Windows 8.1+)
except Exception:
    try:
        import ctypes
        ctypes.windll.user32.SetProcessDPIAware()  # Windows Vista/7/8 fallback
    except Exception:
        pass

# Ensure writable matplotlib config directory in restricted environments
os.environ.setdefault('MPLCONFIGDIR', os.path.join(tempfile.gettempdir(), 'matplotlib_incometax_3d'))

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # Genuine 3D Projection Engine
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from tax_engine import TaxEngine, FinancialCalculators, LegalTaxSavingEngine
from report_generator import ReportGenerator


class VirtualKeypad3D(tk.Toplevel):
    """Accessible 3D floating tactile numeric keypad for touchscreens and quick entry."""

    def __init__(self, master, target_entry, colors):
        super().__init__(master)
        self.title("3D Numeric Keypad")
        self.geometry("280x300")
        self.resizable(False, False)
        self.target = target_entry
        self.attributes('-topmost', True)
        self.configure(bg=colors["card_bg"])

        buttons = [
            ['7', '8', '9'],
            ['4', '5', '6'],
            ['1', '2', '3'],
            ['0', '.', '00']
        ]

        frame = tk.Frame(self, bg=colors["card_bg"], padx=10, pady=10)
        frame.pack(fill='both', expand=True)

        for r, row in enumerate(buttons):
            for c, char in enumerate(row):
                btn = tk.Button(
                    frame, text=char, width=5, font=("Segoe UI", 11, "bold"),
                    bg=colors["stat_bg"], fg=colors["fg"], activebackground=colors["accent"],
                    activeforeground="#ffffff", relief="raised", bd=3, cursor="hand2",
                    command=lambda ch=char: self._insert(ch)
                )
                btn.grid(row=r, column=c, padx=4, pady=4, sticky='nsew')

        ctrl_frame = tk.Frame(frame, bg=colors["card_bg"])
        ctrl_frame.grid(row=4, column=0, columnspan=3, pady=8, sticky='ew')

        tk.Button(ctrl_frame, text="⌫ Del", font=("Segoe UI", 9, "bold"), bg=colors["stat_bg"], fg=colors["fg"],
                  relief="raised", bd=2, command=self._backspace, cursor="hand2").pack(side='left', expand=True, fill='x', padx=2)
        tk.Button(ctrl_frame, text="Clear", font=("Segoe UI", 9, "bold"), bg=colors["stat_bg"], fg=colors["fg"],
                  relief="raised", bd=2, command=self._clear, cursor="hand2").pack(side='left', expand=True, fill='x', padx=2)
        tk.Button(ctrl_frame, text="✓ Done", font=("Segoe UI", 9, "bold"), bg=colors["accent"], fg="#ffffff",
                  relief="raised", bd=2, command=self.destroy, cursor="hand2").pack(side='right', expand=True, fill='x', padx=2)

        for i in range(4):
            frame.rowconfigure(i, weight=1)
        for j in range(3):
            frame.columnconfigure(j, weight=1)

    def _insert(self, char):
        if self.target:
            self.target.insert(tk.INSERT, char)

    def _backspace(self):
        if self.target:
            pos = self.target.index(tk.INSERT)
            if pos > 0:
                self.target.delete(pos - 1)

    def _clear(self):
        if self.target:
            self.target.delete(0, tk.END)


class IncomeTaxCalculator:
    """Flagship 4K & 3D Indian Income Tax Calculator & Financial Advisory Application."""

    THEMES = {
        "3D Cyberpunk Obsidian": {
            "bg": "#090d16",
            "card_bg": "#131b2e",
            "card_shadow": "#05080e",
            "card_light": "#1e2c4a",
            "fg": "#f1f5f9",
            "accent": "#00f0ff",
            "accent_hover": "#00bcd4",
            "card_border": "#00f0ff",
            "chart_bg": "#131b2e",
            "chart_text": "#f1f5f9",
            "stat_bg": "#1c263e",
            "well_bg": "#0a0f1b",
            "highlight_win": "#10b981",
            "highlight_loss": "#f43f5e"
        },
        "3D Midnight Sapphire": {
            "bg": "#070f1e",
            "card_bg": "#0d1b33",
            "card_shadow": "#030812",
            "card_light": "#172b50",
            "fg": "#eef2ff",
            "accent": "#38bdf8",
            "accent_hover": "#0284c7",
            "card_border": "#3b82f6",
            "chart_bg": "#0d1b33",
            "chart_text": "#eef2ff",
            "stat_bg": "#152a4e",
            "well_bg": "#081224",
            "highlight_win": "#34d399",
            "highlight_loss": "#fb7185"
        },
        "3D Emerald Platinum": {
            "bg": "#04140d",
            "card_bg": "#0a261a",
            "card_shadow": "#020a06",
            "card_light": "#123f2c",
            "fg": "#f0fdf4",
            "accent": "#10b981",
            "accent_hover": "#059669",
            "card_border": "#059669",
            "chart_bg": "#0a261a",
            "chart_text": "#f0fdf4",
            "stat_bg": "#113827",
            "well_bg": "#05160e",
            "highlight_win": "#10b981",
            "highlight_loss": "#ef4444"
        },
        "3D Royal Amethyst": {
            "bg": "#11091d",
            "card_bg": "#201337",
            "card_shadow": "#090410",
            "card_light": "#331f55",
            "fg": "#faf5ff",
            "accent": "#c084fc",
            "accent_hover": "#a855f7",
            "card_border": "#9333ea",
            "chart_bg": "#201337",
            "chart_text": "#faf5ff",
            "stat_bg": "#2c1b4b",
            "well_bg": "#130922",
            "highlight_win": "#4ade80",
            "highlight_loss": "#f87171"
        },
        "3D Studio Platinum (Light)": {
            "bg": "#eef2f6",
            "card_bg": "#ffffff",
            "card_shadow": "#cbd5e1",
            "card_light": "#ffffff",
            "fg": "#0f172a",
            "accent": "#2563eb",
            "accent_hover": "#1d4ed8",
            "card_border": "#94a3b8",
            "chart_bg": "#ffffff",
            "chart_text": "#0f172a",
            "stat_bg": "#e2e8f0",
            "well_bg": "#f8fafc",
            "highlight_win": "#059669",
            "highlight_loss": "#dc2626"
        },
        "3D Crimson Titanium": {
            "bg": "#151012",
            "card_bg": "#24181c",
            "card_shadow": "#0c0809",
            "card_light": "#38252c",
            "fg": "#fff1f2",
            "accent": "#f43f5e",
            "accent_hover": "#e11d48",
            "card_border": "#e11d48",
            "chart_bg": "#24181c",
            "chart_text": "#fff1f2",
            "stat_bg": "#332128",
            "well_bg": "#170f12",
            "highlight_win": "#10b981",
            "highlight_loss": "#f43f5e"
        }
    }

    def __init__(self, root):
        self.root = root
        self.root.title("Income Tax Calculator - FY 2024-25 | Made By Namandip Raj")
        self.root.geometry("1360x860")
        self.root.minsize(1120, 720)

        # Application state
        self.current_theme_name = "3D Cyberpunk Obsidian"
        self.user_data = {
            'name': 'Namandip Raj',
            'contact': '9876543210',
            'email': 'naman@example.com',
            'pan': 'ABCDE1234F'
        }
        self.last_comparison = None
        self.last_salary_analysis = None
        self.chart_canvas = None
        self.is_updating_slider = False

        self.style = ttk.Style()
        self._apply_theme(self.current_theme_name)
        self._setup_ui()

        # Load preset for immediate calculation
        self._load_preset("💼 Mid-Tech (₹15 LPA)")

    def _apply_theme(self, theme_name: str):
        """Applies 3D beveled and high-DPI contrast visual styling across widgets."""
        self.current_theme_name = theme_name
        colors = self.THEMES[theme_name]
        is_dark = "Light" not in theme_name

        self.root.configure(bg=colors["bg"])
        self.style.theme_use('clam')

        self.style.configure(".", background=colors["bg"], foreground=colors["fg"], font=("Segoe UI", 10))
        self.style.configure("TFrame", background=colors["bg"])
        self.style.configure("Card.TFrame", background=colors["card_bg"], relief="raised", borderwidth=2)
        self.style.configure("TLabel", background=colors["bg"], foreground=colors["fg"], font=("Segoe UI", 10))
        self.style.configure("Card.TLabel", background=colors["card_bg"], foreground=colors["fg"], font=("Segoe UI", 10))
        self.style.configure("Title.TLabel", font=("Segoe UI", 16, "bold"), foreground=colors["accent"], background=colors["bg"])
        self.style.configure("Subtitle.TLabel", font=("Segoe UI", 10, "italic"), foreground=colors["fg"], background=colors["bg"])
        self.style.configure("Header.TLabel", font=("Segoe UI", 12, "bold"), foreground=colors["accent"], background=colors["card_bg"])
        self.style.configure("Highlight.TLabel", font=("Segoe UI", 11, "bold"), foreground=colors["accent"], background=colors["card_bg"])

        # 3D Tactile Buttons
        self.style.configure("TButton", font=("Segoe UI", 9, "bold"), background=colors["stat_bg"], foreground=colors["fg"],
                             relief="raised", borderwidth=2)
        self.style.map("TButton",
                       background=[('active', colors["accent"]), ('pressed', colors["accent_hover"])],
                       foreground=[('active', '#ffffff'), ('pressed', '#ffffff')],
                       relief=[('pressed', 'sunken'), ('active', 'raised')])

        self.style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"), background=colors["accent"], foreground="#ffffff",
                             relief="raised", borderwidth=2)
        self.style.map("Accent.TButton",
                       background=[('active', colors["accent_hover"]), ('pressed', colors["accent_hover"])],
                       foreground=[('active', '#ffffff')],
                       relief=[('pressed', 'sunken'), ('active', 'raised')])

        self.style.configure("Chip.TButton", font=("Segoe UI", 8, "bold"), background=colors["stat_bg"], foreground=colors["accent"],
                             relief="raised", borderwidth=1)
        self.style.map("Chip.TButton", relief=[('pressed', 'sunken')])

        # 3D Inset Entries
        self.style.configure("TEntry", fieldbackground=colors["well_bg"], foreground=colors["fg"], insertcolor=colors["fg"],
                             relief="sunken", borderwidth=2)
        self.style.configure("TCombobox", fieldbackground=colors["well_bg"], foreground=colors["fg"], arrowcolor=colors["accent"],
                             relief="sunken", borderwidth=2)

        # 3D Tab Notebook
        self.style.configure("TNotebook", background=colors["bg"], tabmargins=[3, 6, 3, 0], relief="flat")
        self.style.configure("TNotebook.Tab", background=colors["stat_bg"], foreground=colors["fg"],
                             padding=[14, 6], font=("Segoe UI", 9, "bold"), relief="raised", borderwidth=2)
        self.style.map("TNotebook.Tab",
                       background=[("selected", colors["card_bg"]), ("active", colors["accent"])],
                       foreground=[("selected", colors["accent"]), ("active", "#ffffff")],
                       relief=[("selected", "ridge")])

        # 3D LabelFrames
        self.style.configure("TLabelframe", background=colors["card_bg"], foreground=colors["accent"], borderwidth=2, relief="groove")
        self.style.configure("TLabelframe.Label", background=colors["card_bg"], foreground=colors["accent"], font=("Segoe UI", 10, "bold"))

        # 3D Horizontal Scale
        self.style.configure("Horizontal.TScale", background=colors["card_bg"], troughcolor=colors["well_bg"])

        if hasattr(self, 'chart_frame') and self.chart_frame.winfo_children():
            self._render_current_chart()

    def _setup_ui(self):
        """Constructs the high-definition 4K & 3D UI hierarchy."""
        # Top 3D Header Bar
        top_bar = tk.Frame(self.root, bg=self.THEMES[self.current_theme_name]["card_bg"], bd=2, relief="raised", padx=14, pady=8)
        top_bar.pack(side=tk.TOP, fill=tk.X, padx=8, pady=(8, 4))

        title_frame = tk.Frame(top_bar, bg=self.THEMES[self.current_theme_name]["card_bg"])
        title_frame.pack(side=tk.LEFT)

        app_title = tk.Label(title_frame, text="Income Tax Calculator",
                             font=("Segoe UI", 16, "bold"), fg=self.THEMES[self.current_theme_name]["accent"],
                             bg=self.THEMES[self.current_theme_name]["card_bg"])
        app_title.pack(anchor="w")
        app_sub = tk.Label(title_frame, text="4K Ultra-Sharp | Union Budget 2024 (Finance Act 2024) | FY 2024-25 & FY 2025-26 | ©️ Made By Namandip Raj",
                           font=("Segoe UI", 9, "italic"), fg=self.THEMES[self.current_theme_name]["fg"],
                           bg=self.THEMES[self.current_theme_name]["card_bg"])
        app_sub.pack(anchor="w")

        # Top Controls: Theme & Quick Actions
        theme_frame = tk.Frame(top_bar, bg=self.THEMES[self.current_theme_name]["card_bg"])
        theme_frame.pack(side=tk.RIGHT)

        tk.Label(theme_frame, text="🎨 3D Theme:", font=("Segoe UI", 9, "bold"),
                 fg=self.THEMES[self.current_theme_name]["fg"], bg=self.THEMES[self.current_theme_name]["card_bg"]).pack(side=tk.LEFT, padx=4)
        self.theme_var = tk.StringVar(value=self.current_theme_name)
        theme_combo = ttk.Combobox(theme_frame, textvariable=self.theme_var, values=list(self.THEMES.keys()),
                                   state="readonly", width=22)
        theme_combo.pack(side=tk.LEFT, padx=4)
        theme_combo.bind("<<ComboboxSelected>>", lambda e: self._on_theme_selected())

        ttk.Button(theme_frame, text="🌐 4K 3D Web Studio", style="Accent.TButton", command=self.open_web_studio).pack(side=tk.LEFT, padx=4)
        ttk.Button(theme_frame, text="📋 Copy Summary", command=self._copy_summary_to_clipboard).pack(side=tk.LEFT, padx=4)
        ttk.Button(theme_frame, text="ℹ️ Tax Guide", command=lambda: self.notebook.select(self.tab_guide)).pack(side=tk.LEFT, padx=4)

        # Tabbed Notebook
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=8, pady=4)

        # Tabs
        self.tab_compare = ttk.Frame(self.notebook)
        self.tab_advanced = ttk.Frame(self.notebook)
        self.tab_capital_gains = ttk.Frame(self.notebook)
        self.tab_presumptive = ttk.Frame(self.notebook)
        self.tab_advisor = ttk.Frame(self.notebook)
        self.tab_salary = ttk.Frame(self.notebook)
        self.tab_invest = ttk.Frame(self.notebook)
        self.tab_charts = ttk.Frame(self.notebook)
        self.tab_guide = ttk.Frame(self.notebook)
        self.tab_profile = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_compare, text="📊 3D Live Compare")
        self.notebook.add(self.tab_advanced, text="📝 Deductions Studio")
        self.notebook.add(self.tab_capital_gains, text="📈 Capital Gains (Budget '24)")
        self.notebook.add(self.tab_presumptive, text="💼 Freelancer / 44ADA")
        self.notebook.add(self.tab_advisor, text="🛡️ Legal Tax Saver & Advisor")
        self.notebook.add(self.tab_salary, text="🏢 Salary & In-Hand")
        self.notebook.add(self.tab_invest, text="💰 Wealth Calculators")
        self.notebook.add(self.tab_charts, text="📉 3D Visual Analytics")
        self.notebook.add(self.tab_guide, text="📚 Tax Slabs & Rules")
        self.notebook.add(self.tab_profile, text="👤 Export & Profile")

        # Build tabs
        self._build_tab_compare()
        self._build_tab_advanced()
        self._build_tab_capital_gains()
        self._build_tab_presumptive()
        self._build_tab_advisor()
        self._build_tab_salary()
        self._build_tab_invest()
        self._build_tab_charts()
        self._build_tab_guide()
        self._build_tab_profile()

        # 3D Status Bar
        colors = self.THEMES[self.current_theme_name]
        self.status_var = tk.StringVar(value="Ready | 4K DPI-Aware Active | 3D Volumetric Engine Ready | ©️ Made By Namandip Raj")
        self.status_bar = tk.Label(self.root, textvariable=self.status_var, relief="sunken", bd=2,
                                   font=("Segoe UI", 9), anchor="w", padx=10, pady=4,
                                   bg=colors["well_bg"], fg=colors["fg"])
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def _on_theme_selected(self):
        self._apply_theme(self.theme_var.get())
        colors = self.THEMES[self.current_theme_name]
        self.status_bar.configure(bg=colors["well_bg"], fg=colors["fg"])
        self._render_current_chart()

    # -------------------------------------------------------------
    # TAB 1: 3D LIVE COMPARE DASHBOARD
    # -------------------------------------------------------------
    def _build_tab_compare(self):
        tab = self.tab_compare
        main_paned = ttk.PanedWindow(tab, orient=tk.HORIZONTAL)
        main_paned.pack(fill='both', expand=True, padx=6, pady=6)

        colors = self.THEMES[self.current_theme_name]

        # Left Column: Inputs, Sliders, Chips & Presets
        left_card = tk.Frame(main_paned, bg=colors["card_bg"], bd=3, relief="raised", padx=14, pady=12)
        main_paned.add(left_card, weight=1)

        # Quick Presets
        ttk.Label(left_card, text="⚡ 3D Quick Personas (1-Click Load):", style="Header.TLabel").pack(anchor="w", pady=(0, 4))
        p_frame = ttk.Frame(left_card)
        p_frame.pack(fill='x', pady=(0, 8))

        presets = [
            "🎓 Fresher (₹6 LPA)",
            "💼 Mid-Tech (₹15 LPA)",
            "🚀 Senior Lead (₹30 LPA)",
            "👑 Executive (₹75 LPA)",
            "💻 Consultant (44ADA)"
        ]
        for p in presets:
            btn = ttk.Button(p_frame, text=p, command=lambda name=p: self._load_preset(name))
            btn.pack(side=tk.TOP, fill='x', pady=1.5)

        ttk.Separator(left_card, orient='horizontal').pack(fill='x', pady=6)

        # Tax Controls
        ttk.Label(left_card, text="⚙️ Tax Parameters:", style="Header.TLabel").pack(anchor="w", pady=(0, 4))
        params_form = ttk.Frame(left_card)
        params_form.pack(fill='x', pady=2)

        ttk.Label(params_form, text="Financial Year:").grid(row=0, column=0, sticky='w', pady=3)
        self.fy_var = tk.StringVar(value="2024-25")
        fy_cb = ttk.Combobox(params_form, textvariable=self.fy_var, values=["2024-25", "2023-24"], state="readonly", width=14)
        fy_cb.grid(row=0, column=1, sticky='e', pady=3)
        fy_cb.bind("<<ComboboxSelected>>", lambda e: self.calculate_quick_tax())

        ttk.Label(params_form, text="Taxpayer Category:").grid(row=1, column=0, sticky='w', pady=3)
        self.taxpayer_var = tk.StringVar(value="Salaried")
        type_cb = ttk.Combobox(params_form, textvariable=self.taxpayer_var,
                               values=["Salaried", "Self-Employed / Business", "Senior (60-80)", "Super Senior (80+)"],
                               state="readonly", width=14)
        type_cb.grid(row=1, column=1, sticky='e', pady=3)
        type_cb.bind("<<ComboboxSelected>>", lambda e: self.calculate_quick_tax())

        # Gross Income Input + 3D Wells
        ttk.Label(left_card, text="Gross Annual Income (₹):", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(8, 2))

        inc_top = ttk.Frame(left_card)
        inc_top.pack(fill='x', pady=(0, 4))
        self.quick_income_entry = ttk.Entry(inc_top, width=15, font=("Segoe UI", 12, "bold"))
        self.quick_income_entry.pack(side=tk.LEFT, fill='x', expand=True)
        self.quick_income_entry.bind("<KeyRelease>", self._on_income_entry_change)
        ttk.Button(inc_top, text="⌨", width=3, command=lambda: VirtualKeypad3D(self.root, self.quick_income_entry, self.THEMES[self.current_theme_name])).pack(side=tk.LEFT, padx=3)

        # Quick Amount Chips
        chips_frame = ttk.Frame(left_card)
        chips_frame.pack(fill='x', pady=(0, 6))
        chips = [
            ("5L", 500_000), ("7.5L", 750_000), ("10L", 1_000_000), ("12L", 1_200_000),
            ("15L", 1_500_000), ("20L", 2_000_000), ("30L", 3_000_000), ("50L", 5_000_000)
        ]
        row_f = None
        for i, (txt, val) in enumerate(chips):
            if i % 4 == 0:
                row_f = ttk.Frame(chips_frame)
                row_f.pack(fill='x', pady=1)
            btn = ttk.Button(row_f, text=f"₹{txt}", style="Chip.TButton", command=lambda v=val: self._set_income_val(v))
            btn.pack(side=tk.LEFT, expand=True, fill='x', padx=1)

        # Interactive Slider
        self.income_slider_var = tk.DoubleVar(value=1500000)
        self.income_slider = ttk.Scale(left_card, from_=100000, to=10000000, variable=self.income_slider_var,
                                       orient='horizontal', command=self._on_slider_move)
        self.income_slider.pack(fill='x', pady=(2, 8))

        # Total Deductions Input
        ttk.Label(left_card, text="Total Deductions (₹, for Old Regime):", font=("Segoe UI", 10)).pack(anchor="w", pady=(4, 2))
        ded_f = ttk.Frame(left_card)
        ded_f.pack(fill='x', pady=(0, 6))
        self.quick_ded_entry = ttk.Entry(ded_f, width=15, font=("Segoe UI", 10))
        self.quick_ded_entry.pack(side=tk.LEFT, fill='x', expand=True)
        self.quick_ded_entry.bind("<KeyRelease>", lambda e: self.calculate_quick_tax())
        ttk.Button(ded_f, text="⌨", width=3, command=lambda: VirtualKeypad3D(self.root, self.quick_ded_entry, self.THEMES[self.current_theme_name])).pack(side=tk.LEFT, padx=3)

        # Compute Button
        calc_btn = ttk.Button(left_card, text="🚀 Compute & Compare Regimes", style="Accent.TButton", command=self.calculate_quick_tax)
        calc_btn.pack(fill='x', pady=8)

        ttk.Button(left_card, text="📝 Detailed Deductions Studio ➔", command=lambda: self.notebook.select(self.tab_advanced)).pack(fill='x')

        # Right Column: 3D Comparison Dashboard Cards
        right_card = tk.Frame(main_paned, bg=colors["card_bg"], bd=3, relief="raised", padx=14, pady=12)
        main_paned.add(right_card, weight=2)

        # 3D Winner Announcement Plate
        self.winner_plate = tk.Frame(right_card, bg=colors["well_bg"], bd=3, relief="sunken", padx=10, pady=8)
        self.winner_plate.pack(fill='x', pady=(0, 10))

        self.winner_banner = tk.Label(self.winner_plate, text="Calculating comparison...",
                                      font=("Segoe UI", 13, "bold"), fg=colors["accent"], bg=colors["well_bg"])
        self.winner_banner.pack(fill='x')

        # Side-by-Side 3D Regime Pods
        cards_frame = tk.Frame(right_card, bg=colors["card_bg"])
        cards_frame.pack(fill='both', expand=True)

        # Old Regime 3D Box
        self.old_box = tk.LabelFrame(cards_frame, text="🏛️ Old Tax Regime (With Deductions)",
                                     font=("Segoe UI", 11, "bold"), fg=colors["accent"], bg=colors["card_bg"],
                                     bd=3, relief="groove", padx=10, pady=8)
        self.old_box.pack(side=tk.LEFT, fill='both', expand=True, padx=(0, 6))

        self.old_labels = {}
        for key, text in [
            ('gross', 'Gross Income:'),
            ('std_ded', 'Standard Deduction:'),
            ('other_ded', 'Chapter VI-A Deductions:'),
            ('taxable', 'Net Taxable Income:'),
            ('slab_tax', 'Tax at Slab Rates:'),
            ('rebate', 'Section 87A Rebate:'),
            ('surcharge_cess', 'Surcharge & Cess (4%):'),
            ('total_tax', 'Total Tax Payable:'),
            ('tax_rate', 'Effective Tax Rate:'),
            ('in_hand', 'Monthly Take-Home Pay:')
        ]:
            row = tk.Frame(self.old_box, bg=colors["card_bg"])
            row.pack(fill='x', pady=2.5)
            tk.Label(row, text=text, font=("Segoe UI", 9), fg=colors["fg"], bg=colors["card_bg"]).pack(side=tk.LEFT)

            # 3D Sunken Well for numbers
            val_well = tk.Frame(row, bg=colors["well_bg"], bd=1, relief="sunken", padx=6, pady=1)
            val_well.pack(side=tk.RIGHT)
            lbl = tk.Label(val_well, text="₹0", font=("Segoe UI", 10, "bold"), fg=colors["accent"], bg=colors["well_bg"])
            lbl.pack()
            self.old_labels[key] = lbl

        # New Regime 3D Box
        self.new_box = tk.LabelFrame(cards_frame, text="✨ New Tax Regime (Budget 2024)",
                                     font=("Segoe UI", 11, "bold"), fg=colors["highlight_win"], bg=colors["card_bg"],
                                     bd=3, relief="groove", padx=10, pady=8)
        self.new_box.pack(side=tk.RIGHT, fill='both', expand=True, padx=(6, 0))

        self.new_labels = {}
        for key, text in [
            ('gross', 'Gross Income:'),
            ('std_ded', 'Standard Deduction (₹75k):'),
            ('other_ded', 'Allowable Deductions:'),
            ('taxable', 'Net Taxable Income:'),
            ('slab_tax', 'Tax at Slab Rates:'),
            ('rebate', 'Section 87A Rebate:'),
            ('marginal', 'Marginal Relief (u/s 87A):'),
            ('surcharge_cess', 'Surcharge & Cess (4%):'),
            ('total_tax', 'Total Tax Payable:'),
            ('tax_rate', 'Effective Tax Rate:'),
            ('in_hand', 'Monthly Take-Home Pay:')
        ]:
            row = tk.Frame(self.new_box, bg=colors["card_bg"])
            row.pack(fill='x', pady=2.5)
            tk.Label(row, text=text, font=("Segoe UI", 9), fg=colors["fg"], bg=colors["card_bg"]).pack(side=tk.LEFT)

            val_well = tk.Frame(row, bg=colors["well_bg"], bd=1, relief="sunken", padx=6, pady=1)
            val_well.pack(side=tk.RIGHT)
            lbl = tk.Label(val_well, text="₹0", font=("Segoe UI", 10, "bold"), fg=colors["highlight_win"], bg=colors["well_bg"])
            lbl.pack()
            self.new_labels[key] = lbl

        # Action bar under comparison
        action_bar = tk.Frame(right_card, bg=colors["card_bg"])
        action_bar.pack(fill='x', pady=(10, 0))
        ttk.Button(action_bar, text="💡 Smart Tax Advisor", command=lambda: self.notebook.select(self.tab_advisor)).pack(side=tk.LEFT, padx=3)
        ttk.Button(action_bar, text="📉 3D Visual Graphs", command=lambda: self.notebook.select(self.tab_charts)).pack(side=tk.LEFT, padx=3)
        ttk.Button(action_bar, text="📄 Export PDF Report", style="Accent.TButton", command=self.export_pdf).pack(side=tk.RIGHT, padx=3)

    def _set_income_val(self, val: float):
        self.is_updating_slider = True
        self.quick_income_entry.delete(0, tk.END)
        self.quick_income_entry.insert(0, str(int(val)))
        self.income_slider_var.set(val)
        self.is_updating_slider = False
        self.calculate_quick_tax()

    def _on_slider_move(self, val):
        if not self.is_updating_slider:
            v = int(float(val))
            self.quick_income_entry.delete(0, tk.END)
            self.quick_income_entry.insert(0, str(v))
            self.calculate_quick_tax()

    def _on_income_entry_change(self, event=None):
        try:
            val = float(self.quick_income_entry.get().replace(',', '').strip() or 0)
            if 100000 <= val <= 10000000:
                self.is_updating_slider = True
                self.income_slider_var.set(val)
                self.is_updating_slider = False
            self.calculate_quick_tax()
        except ValueError:
            pass

    # -------------------------------------------------------------
    # TAB 2: DETAILED DEDUCTIONS STUDIO
    # -------------------------------------------------------------
    def _build_tab_advanced(self):
        tab = self.tab_advanced
        canvas = tk.Canvas(tab, bg=self.THEMES[self.current_theme_name]["bg"], highlightthickness=0)
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas, padding=12)

        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

        def _on_canvas_configure(e):
            canvas.itemconfig(canvas_window, width=e.width)
        canvas.bind("<Configure>", _on_canvas_configure)
        canvas.configure(yscrollcommand=scrollbar.set)

        # 1. Income Breakdown
        inc_sec = ttk.LabelFrame(scrollable_frame, text="1. Salary Breakdown & Allowances (₹)", padding=10)
        inc_sec.pack(fill='x', pady=(0, 8))

        inc_grid = ttk.Frame(inc_sec)
        inc_grid.pack(fill='x')

        ttk.Label(inc_grid, text="Basic Salary:").grid(row=0, column=0, sticky='w', padx=5, pady=4)
        self.adv_basic_entry = ttk.Entry(inc_grid, width=18)
        self.adv_basic_entry.grid(row=0, column=1, sticky='w', padx=5, pady=4)

        ttk.Label(inc_grid, text="HRA Received:").grid(row=0, column=2, sticky='w', padx=5, pady=4)
        self.adv_hra_recv_entry = ttk.Entry(inc_grid, width=18)
        self.adv_hra_recv_entry.grid(row=0, column=3, sticky='w', padx=5, pady=4)

        ttk.Label(inc_grid, text="Special Allowance:").grid(row=1, column=0, sticky='w', padx=5, pady=4)
        self.adv_special_entry = ttk.Entry(inc_grid, width=18)
        self.adv_special_entry.grid(row=1, column=1, sticky='w', padx=5, pady=4)

        ttk.Label(inc_grid, text="Other Income / Interest:").grid(row=1, column=2, sticky='w', padx=5, pady=4)
        self.adv_other_inc_entry = ttk.Entry(inc_grid, width=18)
        self.adv_other_inc_entry.grid(row=1, column=3, sticky='w', padx=5, pady=4)

        # 2. HRA Exemption Calculator
        hra_sec = ttk.LabelFrame(scrollable_frame, text="2. Interactive HRA Exemption Calculator [Section 10(13A)]", padding=10)
        hra_sec.pack(fill='x', pady=(0, 8))

        hra_grid = ttk.Frame(hra_sec)
        hra_grid.pack(fill='x')

        ttk.Label(hra_grid, text="Annual Rent Paid (₹):").grid(row=0, column=0, sticky='w', padx=5, pady=4)
        self.adv_rent_entry = ttk.Entry(hra_grid, width=18)
        self.adv_rent_entry.grid(row=0, column=1, sticky='w', padx=5, pady=4)

        self.adv_metro_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(hra_grid, text="Metro City (Delhi, Mumbai, Kolkata, Chennai - 50%)", variable=self.adv_metro_var).grid(row=0, column=2, columnspan=2, sticky='w', padx=10, pady=4)

        ttk.Button(hra_grid, text="Compute HRA Exemption", command=self._calculate_hra_click).grid(row=1, column=0, columnspan=2, sticky='w', padx=5, pady=6)
        self.hra_result_lbl = ttk.Label(hra_grid, text="Exempt HRA: ₹0 | Taxable HRA: ₹0", font=("Segoe UI", 9, "bold"), foreground=self.THEMES[self.current_theme_name]["accent"])
        self.hra_result_lbl.grid(row=1, column=2, columnspan=2, sticky='w', padx=10, pady=6)

        # 3. Chapter VI-A Deductions
        ded_sec = ttk.LabelFrame(scrollable_frame, text="3. Chapter VI-A Deductions (Applicable in Old Regime)", padding=10)
        ded_sec.pack(fill='x', pady=(0, 8))

        ded_grid = ttk.Frame(ded_sec)
        ded_grid.pack(fill='x')

        ttk.Label(ded_grid, text="Section 80C (PPF/EPF/ELSS/Tuition) [Max ₹1.5L]:").grid(row=0, column=0, sticky='w', padx=5, pady=4)
        self.adv_80c_entry = ttk.Entry(ded_grid, width=18)
        self.adv_80c_entry.grid(row=0, column=1, sticky='w', padx=5, pady=4)

        ttk.Label(ded_grid, text="Section 80CCD(1B) (NPS Tier-1) [Max ₹50k]:").grid(row=0, column=2, sticky='w', padx=5, pady=4)
        self.adv_80ccd1b_entry = ttk.Entry(ded_grid, width=18)
        self.adv_80ccd1b_entry.grid(row=0, column=3, sticky='w', padx=5, pady=4)

        ttk.Label(ded_grid, text="Section 80CCD(2) (Employer NPS up to 14%) [Both Regimes!]:").grid(row=1, column=0, sticky='w', padx=5, pady=4)
        self.adv_80ccd2_entry = ttk.Entry(ded_grid, width=18)
        self.adv_80ccd2_entry.grid(row=1, column=1, sticky='w', padx=5, pady=4)

        ttk.Label(ded_grid, text="Section 80D (Health Insurance Premium):").grid(row=1, column=2, sticky='w', padx=5, pady=4)
        self.adv_80d_entry = ttk.Entry(ded_grid, width=18)
        self.adv_80d_entry.grid(row=1, column=3, sticky='w', padx=5, pady=4)

        ttk.Label(ded_grid, text="Section 24(b) (Home Loan Interest) [Max ₹2L]:").grid(row=2, column=0, sticky='w', padx=5, pady=4)
        self.adv_24b_entry = ttk.Entry(ded_grid, width=18)
        self.adv_24b_entry.grid(row=2, column=1, sticky='w', padx=5, pady=4)

        ttk.Label(ded_grid, text="Section 80E (Education Loan Interest):").grid(row=2, column=2, sticky='w', padx=5, pady=4)
        self.adv_80e_entry = ttk.Entry(ded_grid, width=18)
        self.adv_80e_entry.grid(row=2, column=3, sticky='w', padx=5, pady=4)

        ttk.Label(ded_grid, text="Professional Tax (₹):").grid(row=3, column=0, sticky='w', padx=5, pady=4)
        self.adv_prof_tax_entry = ttk.Entry(ded_grid, width=18)
        self.adv_prof_tax_entry.grid(row=3, column=1, sticky='w', padx=5, pady=4)

        ttk.Label(ded_grid, text="Section 80G (Charitable Donations):").grid(row=3, column=2, sticky='w', padx=5, pady=4)
        self.adv_80g_entry = ttk.Entry(ded_grid, width=18)
        self.adv_80g_entry.grid(row=3, column=3, sticky='w', padx=5, pady=4)

        ttk.Label(ded_grid, text="Family Pension (₹) [Budget '24: Max ₹25k]:").grid(row=4, column=0, sticky='w', padx=5, pady=4)
        self.adv_family_pension_entry = ttk.Entry(ded_grid, width=18)
        self.adv_family_pension_entry.grid(row=4, column=1, sticky='w', padx=5, pady=4)

        adv_action_frame = ttk.Frame(scrollable_frame)
        adv_action_frame.pack(fill='x', pady=8)

        ttk.Button(adv_action_frame, text="🚀 Compute Detailed Tax & Sync Across App", style="Accent.TButton", command=self.calculate_detailed_tax).pack(side=tk.LEFT, padx=5)
        ttk.Button(adv_action_frame, text="Reset All Entries", command=self._reset_detailed_form).pack(side=tk.LEFT, padx=5)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    # -------------------------------------------------------------
    # TAB 3: CAPITAL GAINS TAX (BUDGET 2024 REFORMS)
    # -------------------------------------------------------------
    def _build_tab_capital_gains(self):
        tab = self.tab_capital_gains
        container = ttk.Frame(tab, padding=16)
        container.pack(fill='both', expand=True)

        ttk.Label(container, text="📈 Capital Gains Tax Calculator (Union Budget 2024 Revised Rates)", style="Title.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(container, text="Finance Act 2024 overhauled capital gains: Equity STCG is now 20%, and Equity LTCG is 12.5% over ₹1.25 Lakh exemption limit.", style="Subtitle.TLabel").pack(anchor="w", pady=(0, 12))

        cg_form = ttk.LabelFrame(container, text="Capital Gains Inputs (₹)", padding=12)
        cg_form.pack(fill='x', pady=(0, 12))

        cg_grid = ttk.Frame(cg_form)
        cg_grid.pack(fill='x')

        ttk.Label(cg_grid, text="Equity STCG u/s 111A (Taxed @ 20%):").grid(row=0, column=0, sticky='w', padx=6, pady=6)
        self.cg_stcg_entry = ttk.Entry(cg_grid, width=20)
        self.cg_stcg_entry.insert(0, "100000")
        self.cg_stcg_entry.grid(row=0, column=1, sticky='w', padx=6, pady=6)

        ttk.Label(cg_grid, text="Equity LTCG u/s 112A (Taxed @ 12.5% over ₹1.25L):").grid(row=1, column=0, sticky='w', padx=6, pady=6)
        self.cg_ltcg_entry = ttk.Entry(cg_grid, width=20)
        self.cg_ltcg_entry.insert(0, "250000")
        self.cg_ltcg_entry.grid(row=1, column=1, sticky='w', padx=6, pady=6)

        ttk.Label(cg_grid, text="Other LTCG u/s 112 (Property/Unlisted @ 12.5%):").grid(row=2, column=0, sticky='w', padx=6, pady=6)
        self.cg_other_ltcg_entry = ttk.Entry(cg_grid, width=20)
        self.cg_other_ltcg_entry.insert(0, "0")
        self.cg_other_ltcg_entry.grid(row=2, column=1, sticky='w', padx=6, pady=6)

        ttk.Button(cg_grid, text="Calculate Capital Gains Tax", style="Accent.TButton", command=self._calculate_cg_click).grid(row=3, column=0, columnspan=2, sticky='w', padx=6, pady=8)

        # 3D Results Box
        colors = self.THEMES[self.current_theme_name]
        self.cg_result_frame = tk.LabelFrame(container, text="Capital Gains Tax Computation",
                                             font=("Segoe UI", 11, "bold"), fg=colors["accent"], bg=colors["card_bg"],
                                             bd=3, relief="groove", padx=12, pady=10)
        self.cg_result_frame.pack(fill='both', expand=True)

        self.cg_result_labels = {}
        for k, label in [
            ('stcg_tax', 'Equity STCG Tax (20%):'),
            ('ltcg_exemption', 'LTCG Exemption Allowed (Budget 2024):'),
            ('taxable_ltcg', 'Taxable Equity LTCG:'),
            ('ltcg_tax', 'Equity LTCG Tax (12.5%):'),
            ('other_ltcg_tax', 'Other LTCG Tax (12.5%):'),
            ('total_cg_tax', 'Total Capital Gains Tax:')
        ]:
            row = tk.Frame(self.cg_result_frame, bg=colors["card_bg"])
            row.pack(fill='x', pady=3)
            tk.Label(row, text=label, font=("Segoe UI", 10), fg=colors["fg"], bg=colors["card_bg"]).pack(side=tk.LEFT)

            val_well = tk.Frame(row, bg=colors["well_bg"], bd=1, relief="sunken", padx=6, pady=2)
            val_well.pack(side=tk.RIGHT)
            lbl = tk.Label(val_well, text="₹0", font=("Segoe UI", 10, "bold"), fg=colors["accent"], bg=colors["well_bg"])
            lbl.pack()
            self.cg_result_labels[k] = lbl

    def _calculate_cg_click(self):
        try:
            stcg = float(self.cg_stcg_entry.get().replace(',', '').strip() or 0)
            ltcg = float(self.cg_ltcg_entry.get().replace(',', '').strip() or 0)
            other_ltcg = float(self.cg_other_ltcg_entry.get().replace(',', '').strip() or 0)

            res = TaxEngine.calculate_capital_gains_tax(stcg, ltcg, 0, other_ltcg)
            self.cg_result_labels['stcg_tax'].config(text=f"₹{res['stcg_equity_tax']:,.2f}")
            self.cg_result_labels['ltcg_exemption'].config(text=f"₹{res['ltcg_exemption']:,.2f}")
            self.cg_result_labels['taxable_ltcg'].config(text=f"₹{res['taxable_ltcg_equity']:,.2f}")
            self.cg_result_labels['ltcg_tax'].config(text=f"₹{res['ltcg_equity_tax']:,.2f}")
            self.cg_result_labels['other_ltcg_tax'].config(text=f"₹{res['other_ltcg_tax']:,.2f}")
            self.cg_result_labels['total_cg_tax'].config(text=f"₹{res['total_cg_special_tax']:,.2f}")
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric figures for capital gains.")

    # -------------------------------------------------------------
    # TAB 4: FREELANCER & PRESUMPTIVE TAX (44ADA / 44AD)
    # -------------------------------------------------------------
    def _build_tab_presumptive(self):
        tab = self.tab_presumptive
        container = ttk.Frame(tab, padding=16)
        container.pack(fill='both', expand=True)

        ttk.Label(container, text="💼 Freelancer & Business Presumptive Taxation (Section 44ADA & 44AD)", style="Title.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(container, text="Designed for software developers, doctors, lawyers, consultants, creators, and small businesses to legally pay tax on deemed profit without book maintenance.", style="Subtitle.TLabel").pack(anchor="w", pady=(0, 12))

        p_form = ttk.LabelFrame(container, text="Presumptive Scheme Inputs", padding=12)
        p_form.pack(fill='x', pady=(0, 12))

        p_grid = ttk.Frame(p_form)
        p_grid.pack(fill='x')

        ttk.Label(p_grid, text="Scheme Type:").grid(row=0, column=0, sticky='w', padx=6, pady=6)
        self.presump_scheme_var = tk.StringVar(value="Section 44ADA (Professionals: 50% Profit)")
        scheme_cb = ttk.Combobox(p_grid, textvariable=self.presump_scheme_var,
                                 values=["Section 44ADA (Professionals: 50% Profit)", "Section 44AD (Businesses: 6% Digital / 8% Cash)"],
                                 state="readonly", width=42)
        scheme_cb.grid(row=0, column=1, sticky='w', padx=6, pady=6)

        ttk.Label(p_grid, text="Annual Gross Receipts / Turnover (₹):").grid(row=1, column=0, sticky='w', padx=6, pady=6)
        self.presump_turnover_entry = ttk.Entry(p_grid, width=22)
        self.presump_turnover_entry.insert(0, "3000000")
        self.presump_turnover_entry.grid(row=1, column=1, sticky='w', padx=6, pady=6)

        ttk.Label(p_grid, text="Digital Receipts / Payments (%):").grid(row=2, column=0, sticky='w', padx=6, pady=6)
        self.presump_digital_entry = ttk.Entry(p_grid, width=22)
        self.presump_digital_entry.insert(0, "100")
        self.presump_digital_entry.grid(row=2, column=1, sticky='w', padx=6, pady=6)

        ttk.Button(p_grid, text="Calculate Presumptive Income", style="Accent.TButton", command=self._calculate_presumptive_click).grid(row=3, column=0, columnspan=2, sticky='w', padx=6, pady=8)

        colors = self.THEMES[self.current_theme_name]
        self.presump_result_frame = tk.LabelFrame(container, text="Presumptive Tax Summary",
                                                  font=("Segoe UI", 11, "bold"), fg=colors["accent"], bg=colors["card_bg"],
                                                  bd=3, relief="groove", padx=12, pady=10)
        self.presump_result_frame.pack(fill='both', expand=True)

        self.presump_result_labels = {}
        for k, label in [
            ('scheme_name', 'Active Scheme:'),
            ('eligibility', 'Scheme Limit & Eligibility:'),
            ('profit_rate', 'Presumptive Profit Margin:'),
            ('deemed_income', 'Deemed Taxable Income:'),
            ('expenses_saved', 'Flat Expenses Allowed Without Audit:'),
            ('est_tax', 'Estimated Tax Under New Regime (FY 2024-25):')
        ]:
            row = tk.Frame(self.presump_result_frame, bg=colors["card_bg"])
            row.pack(fill='x', pady=3)
            tk.Label(row, text=label, font=("Segoe UI", 10), fg=colors["fg"], bg=colors["card_bg"]).pack(side=tk.LEFT)

            val_well = tk.Frame(row, bg=colors["well_bg"], bd=1, relief="sunken", padx=6, pady=2)
            val_well.pack(side=tk.RIGHT)
            lbl = tk.Label(val_well, text="₹0", font=("Segoe UI", 10, "bold"), fg=colors["accent"], bg=colors["well_bg"])
            lbl.pack()
            self.presump_result_labels[k] = lbl

    def _calculate_presumptive_click(self):
        try:
            turnover = float(self.presump_turnover_entry.get().replace(',', '').strip() or 0)
            digital_pct = float(self.presump_digital_entry.get().replace(',', '').strip() or 100.0)
            is_44ada = "44ADA" in self.presump_scheme_var.get()
            scheme = "44ada" if is_44ada else "44ad"

            res = TaxEngine.calculate_presumptive_tax(turnover, scheme, digital_pct)
            deemed = res['deemed_taxable_income']
            tax_res = TaxEngine.calculate_tax(deemed, 'new', 'self_employed', 'general', '2024-25')

            self.presump_result_labels['scheme_name'].config(text=res['scheme'])
            elig_str = f"Eligible (Max: ₹{res['max_limit']/100000:.0f} Lakhs)" if res['is_eligible'] else f"Exceeds Limit of ₹{res['max_limit']/100000:.0f}L"
            self.presump_result_labels['eligibility'].config(text=elig_str)
            self.presump_result_labels['profit_rate'].config(text=res['presumptive_profit_rate'])
            self.presump_result_labels['deemed_income'].config(text=f"₹{deemed:,.2f}")
            self.presump_result_labels['expenses_saved'].config(text=f"₹{res['expenses_allowed_without_audit']:,.2f}")
            self.presump_result_labels['est_tax'].config(text=f"₹{tax_res['total_tax']:,.2f}")
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values for Turnover and Digital percentage.")

    # -------------------------------------------------------------
    # TAB 5: LEGAL TAX SAVER & SMART ADVISOR
    # -------------------------------------------------------------
    def _build_tab_advisor(self):
        tab = self.tab_advisor
        container = ttk.Frame(tab, padding=12)
        container.pack(fill='both', expand=True)

        colors = self.THEMES[self.current_theme_name]

        # Top Header & 3D Savings Metric Plate
        header_f = ttk.Frame(container)
        header_f.pack(fill='x', pady=(0, 6))
        ttk.Label(header_f, text="🛡️ Legal Tax Saving Blueprint & Optimization Studio", style="Title.TLabel").pack(anchor="w")
        ttk.Label(header_f, text="100% legal, court-tested strategies under the Income Tax Act, 1961 & Union Budget 2024 to minimize tax safely.",
                  style="Subtitle.TLabel").pack(anchor="w")

        # 3D Recessed Savings Meter
        self.legal_savings_plate = tk.Frame(container, bg=colors["well_bg"], bd=3, relief="sunken", padx=14, pady=10)
        self.legal_savings_plate.pack(fill='x', pady=(0, 10))

        meter_cols = ttk.Frame(self.legal_savings_plate)
        meter_cols.pack(fill='x')

        self.lbl_legal_savings_total = tk.Label(meter_cols, text="Total Legal Tax Saved: ₹0 / year",
                                                font=("Segoe UI", 14, "bold"), fg=colors["highlight_win"], bg=colors["well_bg"])
        self.lbl_legal_savings_total.pack(side=tk.LEFT)

        self.lbl_legal_savings_mo = tk.Label(meter_cols, text="(₹0 / month)", font=("Segoe UI", 11, "bold"),
                                             fg=colors["accent"], bg=colors["well_bg"])
        self.lbl_legal_savings_mo.pack(side=tk.LEFT, padx=(8, 0))

        btn_f = ttk.Frame(meter_cols)
        btn_f.pack(side=tk.RIGHT)
        ttk.Button(btn_f, text="⚡ Select All", command=self._select_all_legal_strategies).pack(side=tk.LEFT, padx=3)
        ttk.Button(btn_f, text="🔄 Reset", command=self._reset_legal_strategies).pack(side=tk.LEFT, padx=3)
        ttk.Button(btn_f, text="📋 Copy Action Plan", style="Accent.TButton", command=self._copy_legal_plan).pack(side=tk.LEFT, padx=3)

        self.break_even_lbl = tk.Label(self.legal_savings_plate, text="Break-Even Analysis: Compute tax on Dashboard to see your break-even threshold.",
                                       font=("Segoe UI", 9, "italic"), fg=colors["chart_text"], bg=colors["well_bg"])
        self.break_even_lbl.pack(anchor="w", pady=(6, 0))

        # Main Paned / 2-Column Split
        paned = ttk.PanedWindow(container, orient=tk.HORIZONTAL)
        paned.pack(fill='both', expand=True)

        # Left Column: Checkbox list of 10 strategies
        left_f = tk.Frame(paned, bg=colors["card_bg"], bd=2, relief="raised", padx=10, pady=10)
        paned.add(left_f, weight=1)

        ttk.Label(left_f, text="📋 Select Strategies You Can Claim:", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 6))

        strat_canvas = tk.Canvas(left_f, bg=colors["card_bg"], highlightthickness=0)
        strat_scroll = ttk.Scrollbar(left_f, orient="vertical", command=strat_canvas.yview)
        self.strat_scroll_frame = tk.Frame(strat_canvas, bg=colors["card_bg"])

        self.strat_scroll_frame.bind(
            "<Configure>",
            lambda e: strat_canvas.configure(scrollregion=strat_canvas.bbox("all"))
        )
        strat_canvas.create_window((0, 0), window=self.strat_scroll_frame, anchor="nw")
        strat_canvas.configure(yscrollcommand=strat_scroll.set)

        strat_canvas.pack(side="left", fill="both", expand=True)
        strat_scroll.pack(side="right", fill="y")

        # Right Column: Strategy Inspector & Document Checklist
        right_f = tk.Frame(paned, bg=colors["card_bg"], bd=2, relief="raised", padx=12, pady=10)
        paned.add(right_f, weight=1)

        ttk.Label(right_f, text="🔍 Statutory Details & Document Checklist:", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 6))

        self.strat_detail_text = tk.Text(right_f, wrap="word", font=("Segoe UI", 10), height=14,
                                         relief="sunken", bd=2, bg=colors["well_bg"], fg=colors["fg"], padx=12, pady=10)
        self.strat_detail_text.pack(fill='both', expand=True, side='left')
        detail_scroll = ttk.Scrollbar(right_f, command=self.strat_detail_text.yview)
        detail_scroll.pack(side='right', fill='y')
        self.strat_detail_text.configure(yscrollcommand=detail_scroll.set)

        # Initialize strategies
        self.legal_vars = {}
        self.all_legal_strategies = LegalTaxSavingEngine.get_strategies(1500000, True)
        self._populate_legal_strategies_list()

    def _populate_legal_strategies_list(self):
        for w in self.strat_scroll_frame.winfo_children():
            w.destroy()

        colors = self.THEMES[self.current_theme_name]
        default_selected = {'sec_80ccd_2', 'hra_parents', 'tax_free_perks', 'sec_80ccd_1b', 'sec_80d_health', 'ltcg_harvesting'}

        for strat in self.all_legal_strategies:
            sid = strat['id']
            if sid not in self.legal_vars:
                self.legal_vars[sid] = tk.BooleanVar(value=(sid in default_selected))

            card = tk.Frame(self.strat_scroll_frame, bg=colors["well_bg"], bd=1, relief="groove", padx=8, pady=6)
            card.pack(fill='x', expand=True, pady=3, padx=2)

            cb = ttk.Checkbutton(card, text=strat['title'], variable=self.legal_vars[sid],
                                 command=lambda s=sid: self._on_legal_strategy_toggle(s))
            cb.pack(side=tk.LEFT, fill='x', expand=True)

            sav_badge = tk.Label(card, text=f"+₹{strat['potential_savings']:,.0f}", font=("Segoe UI", 9, "bold"),
                                 fg=colors["highlight_win"], bg=colors["well_bg"])
            sav_badge.pack(side=tk.RIGHT, padx=4)

            # Clicking card shows details
            card.bind("<Button-1>", lambda e, s=sid: self._show_strategy_detail(s))
            sav_badge.bind("<Button-1>", lambda e, s=sid: self._show_strategy_detail(s))

        self._on_legal_strategy_toggle('sec_80ccd_2')

    def _on_legal_strategy_toggle(self, clicked_id=None):
        if clicked_id:
            self._show_strategy_detail(clicked_id)

        income = 1500000.0
        if self.last_comparison:
            income = self.last_comparison.get('gross_income', 1500000.0)

        selected_ids = [sid for sid, var in self.legal_vars.items() if var.get()]
        res = LegalTaxSavingEngine.calculate_total_legal_savings(income, selected_ids, True)

        self.lbl_legal_savings_total.config(
            text=f"Total Legal Tax Saved: ₹{res['total_savings']:,.2f} / year"
        )
        self.lbl_legal_savings_mo.config(
            text=f"(₹{res['monthly_savings']:,.2f} / month) from {res['selected_count']} strategies"
        )

    def _show_strategy_detail(self, strat_id):
        strat = next((s for s in self.all_legal_strategies if s['id'] == strat_id), None)
        if not strat:
            return

        self.strat_detail_text.delete("1.0", tk.END)
        self.strat_detail_text.insert(tk.END, f"{strat['title']}\n")
        self.strat_detail_text.insert(tk.END, "="*55 + "\n\n")

        self.strat_detail_text.insert(tk.END, f"📌 Statutory Section: {strat['section']}\n")
        self.strat_detail_text.insert(tk.END, f"🏛️ Regime Applicability: {strat['regime']}\n")
        self.strat_detail_text.insert(tk.END, f"💰 Maximum Cap: {strat['max_limit']}\n")
        self.strat_detail_text.insert(tk.END, f"⚡ Potential Annual Tax Saved: ₹{strat['potential_savings']:,.2f}\n\n")

        self.strat_detail_text.insert(tk.END, "📖 How It Works Legally:\n")
        self.strat_detail_text.insert(tk.END, f"{strat['how_it_works']}\n\n")

        self.strat_detail_text.insert(tk.END, "📑 Mandatory Document Checklist to Claim Safely:\n")
        for idx, doc in enumerate(strat['checklist'], 1):
            self.strat_detail_text.insert(tk.END, f"  {idx}. {doc}\n")
        self.strat_detail_text.insert(tk.END, "\n")

        self.strat_detail_text.insert(tk.END, f"⚖️ Legal Backing: {strat['legal_backing']}\n")

    def _select_all_legal_strategies(self):
        for var in self.legal_vars.values():
            var.set(True)
        self._on_legal_strategy_toggle()

    def _reset_legal_strategies(self):
        default_selected = {'sec_80ccd_2', 'hra_parents', 'tax_free_perks', 'sec_80ccd_1b', 'sec_80d_health', 'ltcg_harvesting'}
        for sid, var in self.legal_vars.items():
            var.set(sid in default_selected)
        self._on_legal_strategy_toggle('sec_80ccd_2')

    def _copy_legal_plan(self):
        income = 1500000.0
        if self.last_comparison:
            income = self.last_comparison.get('gross_income', 1500000.0)

        selected_ids = [sid for sid, var in self.legal_vars.items() if var.get()]
        res = LegalTaxSavingEngine.calculate_total_legal_savings(income, selected_ids, True)

        lines = [
            "============================================================",
            "🛡️ MY LEGAL TAX SAVING BLUEPRINT & ACTION PLAN",
            f"Gross Annual Income: ₹{income:,.2f}",
            f"Total Annual Tax Saved: ₹{res['total_savings']:,.2f} (₹{res['monthly_savings']:,.2f}/month)",
            f"Active Strategies: {res['selected_count']} of {res['total_strategies']}",
            "============================================================\n"
        ]

        for idx, s in enumerate(res['selected_strategies'], 1):
            lines.append(f"{idx}. {s['title']}")
            lines.append(f"   Section: {s['section']} | Saves: ₹{s['potential_savings']:,.2f}")
            lines.append(f"   Cap: {s['max_limit']}")
            lines.append(f"   Action: {s['checklist'][0]}")
            lines.append("")

        lines.append("©️ Made By Namandip Raj | Income Tax Calculator")
        text_plan = "\n".join(lines)

        self.root.clipboard_clear()
        self.root.clipboard_append(text_plan)
        messagebox.showinfo("Copied", f"Legal Tax Saving Action Plan copied to clipboard!\nTotal Tax Saved: ₹{res['total_savings']:,.2f}")

    # -------------------------------------------------------------
    # TAB 6: SALARY BREAKUP & IN-HAND ANALYZER
    # -------------------------------------------------------------
    def _build_tab_salary(self):
        tab = self.tab_salary
        container = ttk.Frame(tab, padding=16)
        container.pack(fill='both', expand=True)

        ttk.Label(container, text="🏢 Corporate CTC to In-Hand Take-Home Analyzer", style="Title.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(container, text="Accurately models corporate CTC components: Basic, HRA, EPF (Employee & Employer), Gratuity, Professional Tax & TDS.", style="Subtitle.TLabel").pack(anchor="w", pady=(0, 10))

        input_frame = ttk.Frame(container)
        input_frame.pack(fill='x', pady=(0, 10))

        ttk.Label(input_frame, text="Enter Annual CTC (₹):", font=("Segoe UI", 11, "bold")).pack(side=tk.LEFT, padx=(0, 8))
        self.ctc_input_entry = ttk.Entry(input_frame, width=20, font=("Segoe UI", 11))
        self.ctc_input_entry.pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(input_frame, text="Analyze CTC Breakup", style="Accent.TButton", command=self._analyze_ctc_click).pack(side=tk.LEFT, padx=4)

        self.salary_table_frame = ttk.LabelFrame(container, text="Salary Breakup & Monthly In-Hand Schedule", padding=12)
        self.salary_table_frame.pack(fill='both', expand=True)

        columns = ("Component", "Annual (₹)", "Monthly (₹)", "% of CTC")
        self.salary_tree = ttk.Treeview(self.salary_table_frame, columns=columns, show="headings", height=12)
        for col in columns:
            self.salary_tree.heading(col, text=col)
            self.salary_tree.column(col, anchor="center" if "%" in col else "w", width=180)

        self.salary_tree.pack(fill='both', expand=True, side='left')
        tree_scroll = ttk.Scrollbar(self.salary_table_frame, command=self.salary_tree.yview)
        tree_scroll.pack(side='right', fill='y')
        self.salary_tree.configure(yscrollcommand=tree_scroll.set)

    # -------------------------------------------------------------
    # TAB 7: WEALTH & INVESTMENT CALCULATORS
    # -------------------------------------------------------------
    def _build_tab_invest(self):
        tab = self.tab_invest
        invest_notebook = ttk.Notebook(tab)
        invest_notebook.pack(fill='both', expand=True, padx=6, pady=6)

        # 1. SIP Sub-Tab
        sip_tab = ttk.Frame(invest_notebook, padding=12)
        invest_notebook.add(sip_tab, text="💰 SIP Wealth Builder")

        sip_form = ttk.Frame(sip_tab)
        sip_form.pack(fill='x', pady=(0, 10))

        ttk.Label(sip_form, text="Monthly Investment (₹):").grid(row=0, column=0, sticky='w', pady=4)
        self.sip_amount_entry = ttk.Entry(sip_form, width=16)
        self.sip_amount_entry.insert(0, "10000")
        self.sip_amount_entry.grid(row=0, column=1, sticky='w', pady=4, padx=5)

        ttk.Label(sip_form, text="Expected Return Rate (% p.a.):").grid(row=0, column=2, sticky='w', pady=4)
        self.sip_rate_entry = ttk.Entry(sip_form, width=16)
        self.sip_rate_entry.insert(0, "12.0")
        self.sip_rate_entry.grid(row=0, column=3, sticky='w', pady=4, padx=5)

        ttk.Label(sip_form, text="Time Horizon (Years):").grid(row=1, column=0, sticky='w', pady=4)
        self.sip_tenure_entry = ttk.Entry(sip_form, width=16)
        self.sip_tenure_entry.insert(0, "10")
        self.sip_tenure_entry.grid(row=1, column=1, sticky='w', pady=4, padx=5)

        ttk.Button(sip_form, text="Calculate SIP", style="Accent.TButton", command=self._calculate_sip_click).grid(row=1, column=2, columnspan=2, sticky='w', pady=4, padx=5)

        self.sip_result_lbl = ttk.Label(sip_tab, text="Invested: ₹12,00,000 | Est. Returns: ₹11,23,391 | Maturity: ₹23,23,391 (Multiplier: 1.94x)", font=("Segoe UI", 11, "bold"), foreground=self.THEMES[self.current_theme_name]["accent"])
        self.sip_result_lbl.pack(anchor="w", pady=8)

        # 2. Lumpsum Sub-Tab
        lump_tab = ttk.Frame(invest_notebook, padding=12)
        invest_notebook.add(lump_tab, text="💵 Lumpsum Growth")

        lump_form = ttk.Frame(lump_tab)
        lump_form.pack(fill='x', pady=(0, 10))

        ttk.Label(lump_form, text="One-Time Investment (₹):").grid(row=0, column=0, sticky='w', pady=4)
        self.lump_principal_entry = ttk.Entry(lump_form, width=16)
        self.lump_principal_entry.insert(0, "500000")
        self.lump_principal_entry.grid(row=0, column=1, sticky='w', pady=4, padx=5)

        ttk.Label(lump_form, text="Expected Return (% p.a.):").grid(row=0, column=2, sticky='w', pady=4)
        self.lump_rate_entry = ttk.Entry(lump_form, width=16)
        self.lump_rate_entry.insert(0, "12.0")
        self.lump_rate_entry.grid(row=0, column=3, sticky='w', pady=4, padx=5)

        ttk.Label(lump_form, text="Time Horizon (Years):").grid(row=1, column=0, sticky='w', pady=4)
        self.lump_tenure_entry = ttk.Entry(lump_form, width=16)
        self.lump_tenure_entry.insert(0, "10")
        self.lump_tenure_entry.grid(row=1, column=1, sticky='w', pady=4, padx=5)

        ttk.Button(lump_form, text="Calculate Lumpsum", style="Accent.TButton", command=self._calculate_lumpsum_click).grid(row=1, column=2, columnspan=2, sticky='w', pady=4, padx=5)
        self.lump_result_lbl = ttk.Label(lump_tab, text="Principal: ₹5,00,000 | Wealth Gained: ₹10,52,924 | Maturity: ₹15,52,924 (3.11x)", font=("Segoe UI", 11, "bold"), foreground=self.THEMES[self.current_theme_name]["accent"])
        self.lump_result_lbl.pack(anchor="w", pady=8)

        # 3. PPF Sub-Tab
        ppf_tab = ttk.Frame(invest_notebook, padding=12)
        invest_notebook.add(ppf_tab, text="🛡️ PPF (Public Provident Fund)")

        ppf_form = ttk.Frame(ppf_tab)
        ppf_form.pack(fill='x', pady=(0, 10))

        ttk.Label(ppf_form, text="Annual Deposit (₹, Max 1.5L):").grid(row=0, column=0, sticky='w', pady=4)
        self.ppf_deposit_entry = ttk.Entry(ppf_form, width=16)
        self.ppf_deposit_entry.insert(0, "150000")
        self.ppf_deposit_entry.grid(row=0, column=1, sticky='w', pady=4, padx=5)

        ttk.Label(ppf_form, text="Interest Rate (% p.a.):").grid(row=0, column=2, sticky='w', pady=4)
        self.ppf_rate_entry = ttk.Entry(ppf_form, width=16)
        self.ppf_rate_entry.insert(0, "7.1")
        self.ppf_rate_entry.grid(row=0, column=3, sticky='w', pady=4, padx=5)

        ttk.Button(ppf_form, text="Calculate PPF", style="Accent.TButton", command=self._calculate_ppf_click).grid(row=1, column=0, columnspan=2, sticky='w', pady=4)
        self.ppf_result_lbl = ttk.Label(ppf_tab, text="Total Invested: ₹22,50,000 | Total Interest: ₹18,18,209 | Maturity Amount: ₹40,68,209 (EEE Tax-Free)", font=("Segoe UI", 11, "bold"), foreground=self.THEMES[self.current_theme_name]["accent"])
        self.ppf_result_lbl.pack(anchor="w", pady=8)

        # 4. NPS Sub-Tab
        nps_tab = ttk.Frame(invest_notebook, padding=12)
        invest_notebook.add(nps_tab, text="🧓 NPS Retirement Corpus")

        nps_form = ttk.Frame(nps_tab)
        nps_form.pack(fill='x', pady=(0, 10))

        ttk.Label(nps_form, text="Monthly Contribution (₹):").grid(row=0, column=0, sticky='w', pady=4)
        self.nps_amt_entry = ttk.Entry(nps_form, width=16)
        self.nps_amt_entry.insert(0, "10000")
        self.nps_amt_entry.grid(row=0, column=1, sticky='w', pady=4, padx=5)

        ttk.Label(nps_form, text="Current Age:").grid(row=0, column=2, sticky='w', pady=4)
        self.nps_age_entry = ttk.Entry(nps_form, width=16)
        self.nps_age_entry.insert(0, "30")
        self.nps_age_entry.grid(row=0, column=3, sticky='w', pady=4, padx=5)

        ttk.Button(nps_form, text="Calculate NPS Corpus", style="Accent.TButton", command=self._calculate_nps_click).grid(row=1, column=0, columnspan=2, sticky='w', pady=4)
        self.nps_result_lbl = ttk.Label(nps_tab, text="Corpus: ₹2.28 Cr | Lump-Sum Tax-Free (60%): ₹1.37 Cr | Monthly Pension: ₹45,600", font=("Segoe UI", 11, "bold"), foreground=self.THEMES[self.current_theme_name]["accent"])
        self.nps_result_lbl.pack(anchor="w", pady=8)

        # 5. Loan EMI Sub-Tab
        emi_tab = ttk.Frame(invest_notebook, padding=12)
        invest_notebook.add(emi_tab, text="🏠 Home & Loan EMI")

        emi_form = ttk.Frame(emi_tab)
        emi_form.pack(fill='x', pady=(0, 10))

        ttk.Label(emi_form, text="Loan Principal (₹):").grid(row=0, column=0, sticky='w', pady=4)
        self.emi_principal_entry = ttk.Entry(emi_form, width=16)
        self.emi_principal_entry.insert(0, "5000000")
        self.emi_principal_entry.grid(row=0, column=1, sticky='w', pady=4, padx=5)

        ttk.Label(emi_form, text="Interest Rate (% p.a.):").grid(row=0, column=2, sticky='w', pady=4)
        self.emi_rate_entry = ttk.Entry(emi_form, width=16)
        self.emi_rate_entry.insert(0, "8.5")
        self.emi_rate_entry.grid(row=0, column=3, sticky='w', pady=4, padx=5)

        ttk.Label(emi_form, text="Loan Tenure (Years):").grid(row=1, column=0, sticky='w', pady=4)
        self.emi_tenure_entry = ttk.Entry(emi_form, width=16)
        self.emi_tenure_entry.insert(0, "20")
        self.emi_tenure_entry.grid(row=1, column=1, sticky='w', pady=4, padx=5)

        ttk.Button(emi_form, text="Calculate EMI", style="Accent.TButton", command=self._calculate_emi_click).grid(row=1, column=2, columnspan=2, sticky='w', pady=4, padx=5)
        self.emi_result_lbl = ttk.Label(emi_tab, text="Monthly EMI: ₹43,391 | Total Payment: ₹1,04,13,878 | Total Interest: ₹54,13,878", font=("Segoe UI", 11, "bold"), foreground=self.THEMES[self.current_theme_name]["accent"])
        self.emi_result_lbl.pack(anchor="w", pady=8)

    # -------------------------------------------------------------
    # TAB 8: 3D VISUAL ANALYTICS & VOLUMETRIC CHARTS
    # -------------------------------------------------------------
    def _build_tab_charts(self):
        tab = self.tab_charts
        top_ctrls = ttk.Frame(tab, padding=8)
        top_ctrls.pack(fill='x')

        ttk.Label(top_ctrls, text="Select 3D Analytics Chart:").pack(side=tk.LEFT, padx=5)
        self.chart_type_var = tk.StringVar(value="3D Volumetric Regime Comparison")
        chart_cb = ttk.Combobox(top_ctrls, textvariable=self.chart_type_var,
                                values=[
                                    "3D Volumetric Regime Comparison",
                                    "3D Income vs Tax Volumetric Blocks",
                                    "3D Deductions Utilization Pillars",
                                    "Income Allocation (Take-Home vs Tax)",
                                    "Tax Slabs Progression"
                                ],
                                state="readonly", width=34)
        chart_cb.pack(side=tk.LEFT, padx=5)
        chart_cb.bind("<<ComboboxSelected>>", lambda e: self._render_current_chart())

        ttk.Button(top_ctrls, text="🔄 Refresh 3D Chart", command=self._render_current_chart).pack(side=tk.LEFT, padx=5)

        self.chart_frame = ttk.Frame(tab)
        self.chart_frame.pack(fill='both', expand=True, padx=8, pady=8)

    # -------------------------------------------------------------
    # TAB 9: TAX SLABS & CHEAT SHEET
    # -------------------------------------------------------------
    def _build_tab_guide(self):
        tab = self.tab_guide
        guide_box = tk.Text(tab, wrap="word", font=("Consolas", 10), padx=12, pady=12, relief="sunken", bd=2)
        guide_box.pack(fill='both', expand=True, side='left')
        guide_scroll = ttk.Scrollbar(tab, command=guide_box.yview)
        guide_scroll.pack(side='right', fill='y')
        guide_box.configure(yscrollcommand=guide_scroll.set)

        guide_content = """
========================================================================================
 🇮🇳 INDIAN INCOME TAX SYSTEM GUIDE (FY 2024-25 & FY 2025-26 / AY 2025-26)
========================================================================================

1. KEY BUDGET 2024 (FINANCE ACT 2024) REFORMS:
   * Standard Deduction for Salaried employees in NEW REGIME increased from ₹50,000 to ₹75,000!
   * New Tax Regime Slabs revised for more savings:
       - Up to ₹3,00,000        : NIL (0%)
       - ₹3,00,001 - ₹7,00,000  : 5%
       - ₹7,00,001 - ₹10,00,000 : 10%
       - ₹10,00,001 - ₹12,00,000: 15%
       - ₹12,00,001 - ₹15,00,000: 20%
       - Above ₹15,00,000       : 30%
   * Section 87A Rebate:
       - Taxable income up to ₹7,00,000 gets 100% tax rebate (Tax = ₹0).
       - Combined with ₹75,000 Standard Deduction, gross salary up to ₹7,75,000 pays ZERO TAX!
   * Section 87A Marginal Relief:
       - If taxable income slightly exceeds ₹7,00,000, tax cannot exceed income over ₹7,00,000!
   * Capital Gains Tax Overhaul (Budget 2024):
       - Short Term Capital Gains on Equity (Section 111A): 20% (increased from 15%)
       - Long Term Capital Gains on Equity (Section 112A): 12.5% over ₹1.25 Lakh exemption!
   * Section 80CCD(2) Employer NPS Contribution:
       - Limit increased to 14% of Basic salary for Private sector employees too (allowed in BOTH regimes)!
   * Family Pension Standard Deduction:
       - Increased from ₹15,00,0 to ₹25,000 in Budget 2024.
   * Surcharge in New Regime capped at 25% (down from 37% in Old Regime).

----------------------------------------------------------------------------------------
2. OLD TAX REGIME SLABS (Still available if you opt for it):
   * Basic Exemption:
       - General Citizens (< 60 yrs)       : Up to ₹2,50,000 (0%)
       - Senior Citizens (60 - 80 yrs)     : Up to ₹3,00,000 (0%)
       - Super Senior Citizens (80+ yrs)   : Up to ₹5,00,000 (0%)
   * Next ₹2,50,001 to ₹5,00,000          : 5%
   * ₹5,00,001 to ₹10,00,000               : 20%
   * Above ₹10,00,000                      : 30%
   * Section 87A Rebate: Available if taxable income <= ₹5,00,000 (Max ₹12,500 rebate).

----------------------------------------------------------------------------------------
3. TOP TAX DEDUCTIONS UNDER OLD REGIME:
   * Section 80C      : Up to ₹1,50,000 (EPF, PPF, ELSS Mutual Funds, Life Insurance, Tuition)
   * Section 80CCD(1B): Up to ₹50,000 additional exclusive deduction for NPS Tier 1.
   * Section 80CCD(2) : Employer NPS contribution (Up to 14% of Basic) - ALLOWED IN BOTH REGIMES!
   * Section 80D      : Health insurance (₹25k self/family + ₹25k parents; ₹50k for senior parents).
   * Section 24(b)    : Up to ₹2,00,000 interest deduction on Home Loan for self-occupied house.
   * Section 10(13A)  : HRA Exemption for rent paid.
   * Section 80E      : Education loan interest (100% deduction, no upper limit for 8 years).
   * Section 80TTA/TTB: Savings interest deduction (₹10,000 general / ₹50,000 senior).

----------------------------------------------------------------------------------------
©️ Made By Namandip Raj | Comprehensive 3D & 4K Tax Suite
"""
        guide_box.insert(tk.END, guide_content)
        guide_box.configure(state='disabled')

    # -------------------------------------------------------------
    # TAB 10: USER PROFILE & MULTI-FORMAT EXPORT
    # -------------------------------------------------------------
    def _build_tab_profile(self):
        tab = self.tab_profile
        container = ttk.Frame(tab, padding=16)
        container.pack(fill='both', expand=True)

        ttk.Label(container, text="👤 Taxpayer Profile & Multi-Format Reports Export", style="Title.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(container, text="Save personal details, generate branded PDF summaries, export to Excel spreadsheets, or sync JSON profiles.", style="Subtitle.TLabel").pack(anchor="w", pady=(0, 10))

        prof_form = ttk.LabelFrame(container, text="Personal Details", padding=12)
        prof_form.pack(fill='x', pady=(0, 10))

        ttk.Label(prof_form, text="Full Name:").grid(row=0, column=0, sticky='w', pady=4)
        self.prof_name_entry = ttk.Entry(prof_form, width=28)
        self.prof_name_entry.insert(0, self.user_data['name'])
        self.prof_name_entry.grid(row=0, column=1, sticky='w', pady=4, padx=5)

        ttk.Label(prof_form, text="Contact No:").grid(row=0, column=2, sticky='w', pady=4)
        self.prof_contact_entry = ttk.Entry(prof_form, width=28)
        self.prof_contact_entry.insert(0, self.user_data['contact'])
        self.prof_contact_entry.grid(row=0, column=3, sticky='w', pady=4, padx=5)

        ttk.Label(prof_form, text="Email Address:").grid(row=1, column=0, sticky='w', pady=4)
        self.prof_email_entry = ttk.Entry(prof_form, width=28)
        self.prof_email_entry.insert(0, self.user_data['email'])
        self.prof_email_entry.grid(row=1, column=1, sticky='w', pady=4, padx=5)

        ttk.Label(prof_form, text="PAN Number (Optional):").grid(row=1, column=2, sticky='w', pady=4)
        self.prof_pan_entry = ttk.Entry(prof_form, width=28)
        self.prof_pan_entry.insert(0, self.user_data.get('pan', ''))
        self.prof_pan_entry.grid(row=1, column=3, sticky='w', pady=4, padx=5)

        export_card = ttk.LabelFrame(container, text="Export Options", padding=12)
        export_card.pack(fill='x', pady=8)

        btn_row = ttk.Frame(export_card)
        btn_row.pack(fill='x', pady=6)

        ttk.Button(btn_row, text="📄 Export PDF Report", style="Accent.TButton", command=self.export_pdf).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_row, text="📊 Export Excel Sheet (.xlsx)", command=self.export_excel).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_row, text="💾 Export Profile JSON", command=self.export_json).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_row, text="📂 Load Profile JSON", command=self.load_json).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_row, text="📋 Copy Summary to Clipboard", command=self._copy_summary_to_clipboard).pack(side=tk.LEFT, padx=6)

    # -------------------------------------------------------------
    # CONTROLLER LOGIC
    # -------------------------------------------------------------
    def _load_preset(self, preset_name: str):
        self._sync_user_details()
        if "Fresher" in preset_name:
            income, ded = 600_000, 50_000
        elif "Mid-Tech" in preset_name:
            income, ded = 1_500_000, 225_000
        elif "Senior Lead" in preset_name:
            income, ded = 3_000_000, 350_000
        elif "Executive" in preset_name:
            income, ded = 7_500_000, 450_000
        elif "Consultant" in preset_name:
            income, ded = 1_200_000, 150_000
        else:
            income, ded = 1_200_000, 150_000

        self._set_income_val(income)
        self.quick_ded_entry.delete(0, tk.END)
        self.quick_ded_entry.insert(0, str(ded))

        # Fill detailed tab too
        self.adv_basic_entry.delete(0, tk.END)
        self.adv_basic_entry.insert(0, str(int(income * 0.40)))
        self.adv_hra_recv_entry.delete(0, tk.END)
        self.adv_hra_recv_entry.insert(0, str(int(income * 0.20)))
        self.adv_special_entry.delete(0, tk.END)
        self.adv_special_entry.insert(0, str(int(income * 0.40)))
        self.adv_rent_entry.delete(0, tk.END)
        self.adv_rent_entry.insert(0, str(int(income * 0.20)))

        self.adv_80c_entry.delete(0, tk.END)
        self.adv_80c_entry.insert(0, str(min(ded, 150_000)))
        self.adv_80ccd1b_entry.delete(0, tk.END)
        self.adv_80ccd1b_entry.insert(0, str(max(0, min(ded - 150_000, 50_000))))
        self.adv_80d_entry.delete(0, tk.END)
        self.adv_80d_entry.insert(0, "25000")

        self.ctc_input_entry.delete(0, tk.END)
        self.ctc_input_entry.insert(0, str(income))

        self.calculate_quick_tax()
        self._analyze_ctc_click()

    def calculate_quick_tax(self):
        try:
            inc_val = float(self.quick_income_entry.get().replace(',', '').strip() or 0)
            ded_val = float(self.quick_ded_entry.get().replace(',', '').strip() or 0)

            if inc_val < 0 or ded_val < 0:
                return

            taxpayer_str = self.taxpayer_var.get()
            taxpayer_type = 'salaried'
            age_category = 'general'
            if 'Senior (60-80)' in taxpayer_str:
                age_category = 'senior'
            elif 'Super Senior' in taxpayer_str:
                age_category = 'super_senior'
            elif 'Self-Employed' in taxpayer_str:
                taxpayer_type = 'self_employed'

            comp = TaxEngine.compare_regimes(
                gross_income=inc_val,
                taxpayer_type=taxpayer_type,
                age_category=age_category,
                financial_year=self.fy_var.get(),
                deductions={'sec_80c': ded_val}
            )
            self.last_comparison = comp
            self._update_comparison_ui(comp)
            self._render_current_chart()
            self.status_var.set(f"Calculation complete | Recommended: {comp['recommended_regime']} | ©️ Made By Namandip Raj")

        except ValueError:
            pass

    def calculate_detailed_tax(self):
        try:
            basic = float(self.adv_basic_entry.get().replace(',', '').strip() or 0)
            hra_recv = float(self.adv_hra_recv_entry.get().replace(',', '').strip() or 0)
            special = float(self.adv_special_entry.get().replace(',', '').strip() or 0)
            other_inc = float(self.adv_other_inc_entry.get().replace(',', '').strip() or 0)

            gross_income = basic + hra_recv + special + other_inc
            if gross_income <= 0:
                messagebox.showerror("Error", "Total Gross Income must be greater than 0.")
                return

            # HRA Exemption
            rent_paid = float(self.adv_rent_entry.get().replace(',', '').strip() or 0)
            is_metro = self.adv_metro_var.get()
            hra_calc = TaxEngine.calculate_hra_exemption(basic, 0, hra_recv, rent_paid, is_metro)
            exempt_hra = hra_calc['exempt_hra']

            # Chapter VI-A
            sec_80c = float(self.adv_80c_entry.get().replace(',', '').strip() or 0)
            sec_80ccd_1b = float(self.adv_80ccd1b_entry.get().replace(',', '').strip() or 0)
            sec_80ccd_2 = float(self.adv_80ccd2_entry.get().replace(',', '').strip() or 0)
            sec_80d = float(self.adv_80d_entry.get().replace(',', '').strip() or 0)
            sec_24b = float(self.adv_24b_entry.get().replace(',', '').strip() or 0)
            sec_80e = float(self.adv_80e_entry.get().replace(',', '').strip() or 0)
            prof_tax = float(self.adv_prof_tax_entry.get().replace(',', '').strip() or 0)
            sec_80g = float(self.adv_80g_entry.get().replace(',', '').strip() or 0)
            family_pension = float(self.adv_family_pension_entry.get().replace(',', '').strip() or 0)

            deductions_dict = {
                'sec_80c': sec_80c,
                'sec_80ccd_1b': sec_80ccd_1b,
                'sec_80ccd_2': sec_80ccd_2,
                'sec_80d': sec_80d,
                'sec_24b': sec_24b,
                'sec_80e': sec_80e,
                'prof_tax': prof_tax,
                'sec_80g': sec_80g,
                'family_pension': family_pension,
                'other_exemptions': exempt_hra
            }

            comp = TaxEngine.compare_regimes(
                gross_income=gross_income,
                taxpayer_type='salaried',
                age_category='general',
                financial_year=self.fy_var.get(),
                deductions=deductions_dict
            )
            self.last_comparison = comp

            self._set_income_val(gross_income)
            total_ded_sum = sum(deductions_dict.values())
            self.quick_ded_entry.delete(0, tk.END)
            self.quick_ded_entry.insert(0, str(int(total_ded_sum)))

            self._update_comparison_ui(comp)
            self._render_current_chart()
            self.notebook.select(self.tab_compare)
            messagebox.showinfo("Success", f"Detailed computation finished!\n{comp['winner_text']}")

        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numeric figures.")

    def _calculate_hra_click(self):
        try:
            basic = float(self.adv_basic_entry.get().replace(',', '').strip() or 0)
            hra_recv = float(self.adv_hra_recv_entry.get().replace(',', '').strip() or 0)
            rent_paid = float(self.adv_rent_entry.get().replace(',', '').strip() or 0)
            is_metro = self.adv_metro_var.get()

            res = TaxEngine.calculate_hra_exemption(basic, 0, hra_recv, rent_paid, is_metro)
            self.hra_result_lbl.config(text=f"Exempt HRA: ₹{res['exempt_hra']:,.2f} | Taxable HRA: ₹{res['taxable_hra']:,.2f}")
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for Basic, HRA received, and Rent paid.")

    def _update_comparison_ui(self, comp: Dict[str, Any]):
        old_res = comp['old_regime']
        new_res = comp['new_regime']

        winner_text = comp['winner_text']
        self.winner_banner.config(text=f"⭐ {winner_text.upper()}")

        # Old Regime box
        self.old_labels['gross'].config(text=f"₹{old_res['gross_income']:,.2f}")
        self.old_labels['std_ded'].config(text=f"₹{old_res['standard_deduction']:,.2f}")
        self.old_labels['other_ded'].config(text=f"₹{old_res['total_deductions'] - old_res['standard_deduction']:,.2f}")
        self.old_labels['taxable'].config(text=f"₹{old_res['net_taxable_income']:,.2f}")
        self.old_labels['slab_tax'].config(text=f"₹{old_res['slab_tax_before_rebate']:,.2f}")
        self.old_labels['rebate'].config(text=f"- ₹{old_res['rebate_87a']:,.2f}")
        self.old_labels['surcharge_cess'].config(text=f"₹{old_res['surcharge'] + old_res['cess']:,.2f}")
        self.old_labels['total_tax'].config(text=f"₹{old_res['total_tax']:,.2f}")
        self.old_labels['tax_rate'].config(text=f"{old_res['effective_tax_rate']}%")
        self.old_labels['in_hand'].config(text=f"₹{old_res['monthly_take_home']:,.2f}")

        # New Regime box
        self.new_labels['gross'].config(text=f"₹{new_res['gross_income']:,.2f}")
        self.new_labels['std_ded'].config(text=f"₹{new_res['standard_deduction']:,.2f}")
        self.new_labels['other_ded'].config(text=f"₹{new_res['total_deductions'] - new_res['standard_deduction']:,.2f}")
        self.new_labels['taxable'].config(text=f"₹{new_res['net_taxable_income']:,.2f}")
        self.new_labels['slab_tax'].config(text=f"₹{new_res['slab_tax_before_rebate']:,.2f}")
        self.new_labels['rebate'].config(text=f"- ₹{new_res['rebate_87a']:,.2f}")
        self.new_labels['marginal'].config(text=f"- ₹{new_res['marginal_relief_87a']:,.2f}")
        self.new_labels['surcharge_cess'].config(text=f"₹{new_res['surcharge'] + new_res['cess']:,.2f}")
        self.new_labels['total_tax'].config(text=f"₹{new_res['total_tax']:,.2f}")
        self.new_labels['tax_rate'].config(text=f"{new_res['effective_tax_rate']}%")
        self.new_labels['in_hand'].config(text=f"₹{new_res['monthly_take_home']:,.2f}")

        # Advisor Tab
        break_even = comp.get('break_even_deductions', 0)
        self.break_even_lbl.config(
            text=f"Break-Even Deductions: ₹{break_even:,.2f} | Current Deductions: ₹{comp['old_regime']['total_deductions']:,.2f}\n"
                 f"If your eligible deductions exceed ₹{break_even:,.2f}, the Old Regime becomes more profitable!"
        )
        self.all_legal_strategies = LegalTaxSavingEngine.get_strategies(comp.get('gross_income', 1500000.0), True)
        self._populate_legal_strategies_list()

    def _analyze_ctc_click(self):
        try:
            ctc_val = float(self.ctc_input_entry.get().replace(',', '').strip() or 0)
            if ctc_val <= 0:
                return

            res = FinancialCalculators.analyze_ctc(ctc_val)
            self.last_salary_analysis = res

            for item in self.salary_tree.get_children():
                self.salary_tree.delete(item)

            items = [
                ("Basic Salary", res['basic_salary'], res['basic_salary']/12, (res['basic_salary']/ctc_val)*100),
                ("HRA (House Rent Allowance)", res['hra'], res['hra']/12, (res['hra']/ctc_val)*100),
                ("Special Allowance", res['special_allowance'], res['special_allowance']/12, (res['special_allowance']/ctc_val)*100),
                ("Gross Salary (Total)", res['gross_salary'], res['gross_salary']/12, (res['gross_salary']/ctc_val)*100),
                ("Employee EPF (12%)", res['pf_employee'], res['pf_employee']/12, (res['pf_employee']/ctc_val)*100),
                ("Employer EPF (12%)", res['pf_employer'], res['pf_employer']/12, (res['pf_employer']/ctc_val)*100),
                ("Gratuity Provision", res['gratuity'], res['gratuity']/12, (res['gratuity']/ctc_val)*100),
                ("Professional Tax", res['professional_tax'], res['professional_tax']/12, (res['professional_tax']/ctc_val)*100),
                ("Pre-Tax In-Hand Take-Home", res['take_home_pre_tax_annual'], res['take_home_pre_tax_monthly'], (res['take_home_pre_tax_annual']/ctc_val)*100)
            ]

            for name, ann, mth, pct in items:
                self.salary_tree.insert("", "end", values=(name, f"₹{ann:,.2f}", f"₹{mth:,.2f}", f"{pct:.1f}%"))

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid CTC amount.")

    def _calculate_sip_click(self):
        try:
            amt = float(self.sip_amount_entry.get())
            rate = float(self.sip_rate_entry.get())
            tenure = int(self.sip_tenure_entry.get())
            res = FinancialCalculators.calculate_sip(amt, rate, tenure)
            self.sip_result_lbl.config(
                text=f"Invested: ₹{res['total_invested']:,.2f} | Est. Returns: ₹{res['wealth_gained']:,.2f} | Maturity: ₹{res['future_value']:,.2f} ({res['wealth_multiplier']}x)"
            )
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values for SIP.")

    def _calculate_lumpsum_click(self):
        try:
            p = float(self.lump_principal_entry.get())
            r = float(self.lump_rate_entry.get())
            t = int(self.lump_tenure_entry.get())
            res = FinancialCalculators.calculate_lumpsum(p, r, t)
            self.lump_result_lbl.config(
                text=f"Principal: ₹{res['principal']:,.2f} | Wealth Gained: ₹{res['wealth_gained']:,.2f} | Maturity: ₹{res['future_value']:,.2f} ({res['multiplier']}x)"
            )
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values for Lumpsum.")

    def _calculate_ppf_click(self):
        try:
            dep = float(self.ppf_deposit_entry.get())
            rate = float(self.ppf_rate_entry.get())
            res = FinancialCalculators.calculate_ppf(dep, rate, 15)
            self.ppf_result_lbl.config(
                text=f"Invested: ₹{res['total_invested']:,.2f} | Total Interest: ₹{res['total_interest']:,.2f} | Maturity Amount: ₹{res['maturity_amount']:,.2f} (EEE Tax-Free)"
            )
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values for PPF.")

    def _calculate_nps_click(self):
        try:
            amt = float(self.nps_amt_entry.get())
            age = int(self.nps_age_entry.get())
            res = FinancialCalculators.calculate_nps(amt, age)
            self.nps_result_lbl.config(
                text=f"Corpus: ₹{res['total_corpus']/10000000:.2f} Cr | Lump-Sum Tax-Free (60%): ₹{res['lump_sum_tax_free']/10000000:.2f} Cr | Monthly Pension: ₹{res['estimated_monthly_pension']:,.0f}"
            )
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values for NPS.")

    def _calculate_emi_click(self):
        try:
            p = float(self.emi_principal_entry.get())
            r = float(self.emi_rate_entry.get())
            t = int(self.emi_tenure_entry.get())
            res = FinancialCalculators.calculate_loan_emi(p, r, t)
            self.emi_result_lbl.config(
                text=f"Monthly EMI: ₹{res['monthly_emi']:,.2f} | Total Payment: ₹{res['total_payment']:,.2f} | Total Interest: ₹{res['total_interest']:,.2f} ({res['interest_percentage']}%)"
            )
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values for Loan EMI.")

    def _reset_detailed_form(self):
        for entry in [
            self.adv_basic_entry, self.adv_hra_recv_entry, self.adv_special_entry, self.adv_other_inc_entry,
            self.adv_rent_entry, self.adv_80c_entry, self.adv_80ccd1b_entry, self.adv_80ccd2_entry,
            self.adv_80d_entry, self.adv_24b_entry, self.adv_80e_entry, self.adv_prof_tax_entry,
            self.adv_80g_entry, self.adv_family_pension_entry
        ]:
            entry.delete(0, tk.END)
        self.hra_result_lbl.config(text="Exempt HRA: ₹0 | Taxable HRA: ₹0")

    # -------------------------------------------------------------
    # 3D VISUAL ANALYTICS (MATPLOTLIB 3D PROJECTIONS)
    # -------------------------------------------------------------
    def _render_current_chart(self):
        if not hasattr(self, 'chart_frame') or not self.chart_frame.winfo_exists():
            return

        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        colors = self.THEMES[self.current_theme_name]
        chart_type = self.chart_type_var.get()
        plt.close('all')

        if "3D" in chart_type:
            # Create genuine 3D figure
            fig = plt.figure(figsize=(9.2, 5.2), dpi=120)
            fig.patch.set_facecolor(colors["chart_bg"])
            ax = fig.add_subplot(111, projection='3d')
            ax.set_facecolor(colors["chart_bg"])

            # 3D axis plane styling
            ax.xaxis.set_pane_color((0.1, 0.15, 0.25, 0.4))
            ax.yaxis.set_pane_color((0.1, 0.15, 0.25, 0.3))
            ax.zaxis.set_pane_color((0.1, 0.15, 0.25, 0.2))
            ax.tick_params(colors=colors["chart_text"], labelsize=8)

            if chart_type == "3D Volumetric Regime Comparison":
                if self.last_comparison:
                    old_tax = self.last_comparison['old_regime']['total_tax']
                    new_tax = self.last_comparison['new_regime']['total_tax']
                else:
                    old_tax, new_tax = 145000, 110000

                # 3D Extruded Blocks
                xpos = [0.8, 2.4]
                ypos = [0.8, 0.8]
                zpos = [0, 0]
                dx = [0.8, 0.8]
                dy = [0.6, 0.6]
                dz = [old_tax, new_tax]

                bar_c = ['#f43f5e', '#10b981'] if old_tax > new_tax else ['#10b981', '#f43f5e']
                ax.bar3d(xpos, ypos, zpos, dx, dy, dz, color=bar_c, alpha=0.9, shade=True, edgecolor=colors["card_border"])

                ax.set_xticks([1.2, 2.8])
                ax.set_xticklabels(['Old Regime', 'New Regime'], color=colors["chart_text"], fontweight='bold', fontsize=9)
                ax.set_yticks([])
                ax.set_zlabel("Tax Liability (₹)", color=colors["chart_text"], fontsize=9, labelpad=8)
                ax.set_title("3D Volumetric Tax Comparison: Old vs New Regime", color=colors["chart_text"], fontsize=12, fontweight='bold', pad=14)
                ax.view_init(elev=22, azim=-45)

            elif chart_type == "3D Income vs Tax Volumetric Blocks":
                if self.last_comparison:
                    gross = self.last_comparison['gross_income']
                    old_t = self.last_comparison['old_regime']['total_tax']
                    new_t = self.last_comparison['new_regime']['total_tax']
                    old_inhand = max(0, gross - old_t)
                    new_inhand = max(0, gross - new_t)
                else:
                    gross, old_t, new_t = 1500000, 145000, 110000
                    old_inhand, new_inhand = 1355000, 1390000

                # 3D Blocks for Gross, In-Hand, Tax
                categories = ['Gross Income', 'Old In-Hand', 'New In-Hand', 'Old Tax', 'New Tax']
                values = [gross, old_inhand, new_inhand, old_t, new_t]
                palette = [colors["accent"], '#3b82f6', '#10b981', '#f43f5e', '#f59e0b']

                xpos = [i * 1.5 for i in range(len(values))]
                ypos = [0] * len(values)
                zpos = [0] * len(values)
                dx = [0.9] * len(values)
                dy = [0.6] * len(values)
                dz = values

                ax.bar3d(xpos, ypos, zpos, dx, dy, dz, color=palette, alpha=0.88, shade=True, edgecolor=colors["card_border"])
                ax.set_xticks([x + 0.45 for x in xpos])
                ax.set_xticklabels(['Gross', 'Old Hand', 'New Hand', 'Old Tax', 'New Tax'], color=colors["chart_text"], fontsize=8, rotation=15)
                ax.set_yticks([])
                ax.set_zlabel("Amount (₹)", color=colors["chart_text"], fontsize=9)
                ax.set_title("3D Financial Structure & Take-Home Allocation", color=colors["chart_text"], fontsize=12, fontweight='bold', pad=14)
                ax.view_init(elev=20, azim=-55)

            elif chart_type == "3D Deductions Utilization Pillars":
                sections = ['80C', '80CCD(1B)', '80D', 'Sec 24b']
                caps = [150000, 50000, 75000, 200000]
                if self.last_comparison and 'deduction_breakdown' in self.last_comparison['old_regime']:
                    db = self.last_comparison['old_regime']['deduction_breakdown']
                    claimed = [db.get('sec_80c', 0), db.get('sec_80ccd_1b', 0), db.get('sec_80d', 0), db.get('sec_24b', 0)]
                else:
                    claimed = [150000, 50000, 25000, 0]

                for idx in range(len(sections)):
                    # Cap pillar (translucent background)
                    ax.bar3d(idx*2, 1.2, 0, 0.7, 0.5, caps[idx], color=colors["stat_bg"], alpha=0.4, shade=True)
                    # Claimed pillar (vibrant foreground)
                    ax.bar3d(idx*2, 0.4, 0, 0.7, 0.5, claimed[idx], color=colors["accent"], alpha=0.9, shade=True, edgecolor=colors["card_border"])

                ax.set_xticks([i*2 + 0.35 for i in range(len(sections))])
                ax.set_xticklabels(sections, color=colors["chart_text"], fontweight='bold', fontsize=8)
                ax.set_yticks([0.65, 1.45])
                ax.set_yticklabels(['Claimed', 'Limit'], color=colors["chart_text"], fontsize=8)
                ax.set_zlabel("Amount (₹)", color=colors["chart_text"], fontsize=9)
                ax.set_title("3D Deduction Pillars: Claimed vs Statutory Caps", color=colors["chart_text"], fontsize=12, fontweight='bold', pad=14)
                ax.view_init(elev=24, azim=-50)

        else:
            # 2D High-DPI Crisp Charts
            fig, ax = plt.subplots(figsize=(9.2, 5.2), dpi=120)
            fig.patch.set_facecolor(colors["chart_bg"])
            ax.set_facecolor(colors["chart_bg"])
            ax.tick_params(colors=colors["chart_text"], labelsize=9)
            for spine in ax.spines.values():
                spine.set_color(colors["card_border"])

            if chart_type == "Income Allocation (Take-Home vs Tax)":
                if self.last_comparison:
                    gross = self.last_comparison['gross_income']
                    tax = self.last_comparison['new_regime']['total_tax']
                    in_hand = max(0, gross - tax)
                else:
                    gross, tax, in_hand = 1500000, 140000, 1360000

                labels = ['Net Take-Home Pay', 'Income Tax Payable']
                sizes = [in_hand, tax]
                pie_colors = [colors["accent"], '#f43f5e']

                wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140,
                                                  colors=pie_colors, textprops={'color': colors["chart_text"], 'fontsize': 10},
                                                  wedgeprops={'edgecolor': colors["chart_bg"], 'linewidth': 3, 'width': 0.6})
                for at in autotexts:
                    at.set_color('#ffffff')
                    at.set_fontweight('bold')
                ax.set_title("Income Allocation: Net In-Hand vs Tax", color=colors["chart_text"], fontsize=12, fontweight='bold', pad=12)

            elif chart_type == "Tax Slabs Progression":
                incomes = [300000, 700000, 1000000, 1200000, 1500000, 2000000, 2500000]
                old_taxes = [TaxEngine.calculate_tax(i, 'old', deductions={'sec_80c': 150000})['total_tax'] for i in incomes]
                new_taxes = [TaxEngine.calculate_tax(i, 'new')['total_tax'] for i in incomes]

                ax.plot([i/100000 for i in incomes], [t/1000 for t in old_taxes], marker='o', linewidth=3, label='Old Regime (with 1.5L 80C)', color='#f59e0b')
                ax.plot([i/100000 for i in incomes], [t/1000 for t in new_taxes], marker='s', linewidth=3, label='New Regime (Budget 2024)', color=colors["accent"])

                ax.set_xlabel("Annual Income (₹ in Lakhs)", color=colors["chart_text"], fontsize=10)
                ax.set_ylabel("Tax Payable (₹ in Thousands)", color=colors["chart_text"], fontsize=10)
                ax.set_title("Tax Curve Progression: Old vs New Regime", color=colors["chart_text"], fontsize=12, fontweight='bold', pad=12)
                legend = ax.legend(facecolor=colors["chart_bg"], edgecolor=colors["card_border"])
                for text in legend.get_texts():
                    text.set_color(colors["chart_text"])
                ax.grid(True, linestyle='--', alpha=0.3, color=colors["card_border"])

        fig.tight_layout()
        canvas_widget = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas_widget.draw()
        canvas_widget.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    # -------------------------------------------------------------
    # EXPORT HANDLERS
    # -------------------------------------------------------------
    def _sync_user_details(self):
        if hasattr(self, 'prof_name_entry'):
            self.user_data['name'] = self.prof_name_entry.get().strip() or self.user_data['name']
            self.user_data['contact'] = self.prof_contact_entry.get().strip() or self.user_data['contact']
            self.user_data['email'] = self.prof_email_entry.get().strip() or self.user_data['email']
            self.user_data['pan'] = self.prof_pan_entry.get().strip() or self.user_data.get('pan', '')

    def export_pdf(self):
        if not self.last_comparison:
            messagebox.showwarning("Warning", "Please compute tax before exporting report.")
            return

        self._sync_user_details()
        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            initialfile=f"Tax_Report_{self.user_data['name'].replace(' ', '_')}.pdf"
        )
        if file_path:
            try:
                ReportGenerator.generate_pdf(file_path, self.user_data, self.last_comparison, self.last_salary_analysis)
                messagebox.showinfo("Success", f"Professional Tax Report exported successfully to:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Export Error", f"Failed to generate PDF: {str(e)}")

    def export_excel(self):
        if not self.last_comparison:
            messagebox.showwarning("Warning", "Please compute tax before exporting.")
            return

        self._sync_user_details()
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx")],
            initialfile=f"Tax_Computation_{self.user_data['name'].replace(' ', '_')}.xlsx"
        )
        if file_path:
            try:
                ReportGenerator.generate_excel(file_path, self.user_data, self.last_comparison, self.last_salary_analysis)
                messagebox.showinfo("Success", f"Excel report generated successfully at:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Export Error", f"Failed to generate Excel file: {str(e)}")

    def export_json(self):
        if not self.last_comparison:
            messagebox.showwarning("Warning", "Please compute tax before exporting JSON.")
            return

        self._sync_user_details()
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")],
            initialfile="Tax_Profile.json"
        )
        if file_path:
            try:
                ReportGenerator.generate_json(file_path, self.user_data, self.last_comparison, self.last_salary_analysis)
                messagebox.showinfo("Success", "Tax scenario JSON profile saved successfully!")
            except Exception as e:
                messagebox.showerror("Export Error", f"Failed to save JSON: {str(e)}")

    def load_json(self):
        file_path = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
        if file_path:
            try:
                import json
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                u = data.get('user_data', {})
                if u:
                    self.user_data.update(u)
                    self.prof_name_entry.delete(0, tk.END)
                    self.prof_name_entry.insert(0, self.user_data.get('name', ''))
                    self.prof_contact_entry.delete(0, tk.END)
                    self.prof_contact_entry.insert(0, self.user_data.get('contact', ''))
                    self.prof_email_entry.delete(0, tk.END)
                    self.prof_email_entry.insert(0, self.user_data.get('email', ''))

                comp = data.get('comparison')
                if comp:
                    self.last_comparison = comp
                    self._set_income_val(comp.get('gross_income', 0))
                    self._update_comparison_ui(comp)
                    self._render_current_chart()

                messagebox.showinfo("Success", "Profile JSON loaded and applied successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load JSON profile: {str(e)}")

    def _copy_summary_to_clipboard(self):
        if not self.last_comparison:
            messagebox.showinfo("Info", "Please compute tax first.")
            return

        self._sync_user_details()
        summary = ReportGenerator.generate_clipboard_summary(self.user_data, self.last_comparison)
        self.root.clipboard_clear()
        self.root.clipboard_append(summary)
        messagebox.showinfo("Copied", "Tax calculation summary copied to clipboard! You can paste it into WhatsApp, Slack, or Email.")

    def open_web_studio(self):
        """Opens the ultra-modern 4K 3D Glassmorphic Web Studio in the default browser."""
        web_index = os.path.abspath(os.path.join(os.path.dirname(__file__), 'web_studio', 'index.html'))
        if os.path.exists(web_index):
            webbrowser.open(f"file:///{web_index.replace(os.sep, '/')}")
            self.status_var.set("🌐 Opened 4K 3D Web Studio in your browser!")
        else:
            messagebox.showerror("Error", f"web_studio/index.html not found at {web_index}")



def main():
    root = tk.Tk()
    app = IncomeTaxCalculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
