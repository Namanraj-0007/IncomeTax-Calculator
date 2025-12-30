# ©️Made By Namandip Raj
# ©️Made By Namandip Raj
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import json
import pandas as pd
from fpdf import FPDF
import re

# ©️Made By Namandip Raj
class IncomeTaxCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Income Tax Calculator - FY 2024-25 ©️Made By Namandip Raj")
        self.root.geometry("1200x700")

        # Apply modern theme
        self.style = ttk.Style()

        # Apply default light theme
        self.apply_light_theme()

        # User data
        self.user_data = {
            'name': '',
            'contact': '',
            'email': ''
        }

        # Tax calculation data
        self.calculation_data = {
            'income': 0,
            'hra': 0,
            'lta': 0,
            'section_80c': 0,
            'section_80d': 0,
            'section_80g': 0,
            'professional_tax': 0,
            'other_deductions': 0
        }

        self.setup_ui()

    def apply_light_theme(self):
        """Apply the light theme"""
        self.style.configure("TFrame", background="#ffffff", relief="raised", borderwidth=1)
        self.style.configure("TLabel", background="#ffffff", foreground="#000000", font=("Segoe UI", 10, "bold"))
        self.style.configure("TButton", background="#f0f0f0", foreground="#000000", font=("Segoe UI", 10, "bold"), relief="raised", borderwidth=2)
        self.style.map("TButton",
                        background=[("active", "#e0e0e0"), ("pressed", "#c0c0c0"), ("hover", "#d0d0d0")],
                        foreground=[("active", "#000000"), ("pressed", "#000000"), ("hover", "#000000")],
                        relief=[("pressed", "sunken")])
        self.style.configure("TEntry", fieldbackground="#ffffff", foreground="#000000", insertcolor="#000000", relief="sunken", borderwidth=2)
        self.style.configure("TCombobox", fieldbackground="#ffffff", foreground="#000000", relief="sunken", borderwidth=2)
        self.style.configure("TRadiobutton", background="#ffffff", foreground="#000000", font=("Segoe UI", 9))
        self.style.configure("TCheckbutton", background="#ffffff", foreground="#000000", font=("Segoe UI", 9))
        self.style.configure("TNotebook", background="#ffffff", tabmargins=[2, 5, 2, 0], relief="raised", borderwidth=1)
        self.style.configure("TNotebook.Tab", background="#f0f0f0", foreground="#000000", padding=[12, 4], font=("Segoe UI", 9, "bold"), relief="raised", borderwidth=1)
        self.style.map("TNotebook.Tab",
                        background=[("selected", "#ffffff"), ("active", "#e0e0e0"), ("hover", "#d0d0d0")],
                        foreground=[("selected", "#000000")],
                        relief=[("selected", "sunken")])
        self.style.configure("TLabelframe", background="#ffffff", foreground="#000000", borderwidth=2, relief="groove")
        self.style.configure("TLabelframe.Label", background="#ffffff", foreground="#000000", font=("Segoe UI", 11, "bold"))
        self.current_theme = "light"

    def apply_dark_theme(self):
        """Apply the dark theme"""
        self.style.configure("TFrame", background="#000000", relief="raised", borderwidth=1)
        self.style.configure("TLabel", background="#000000", foreground="white", font=("Segoe UI", 10, "bold"))
        self.style.configure("TButton", background="#333333", foreground="white", font=("Segoe UI", 10, "bold"), relief="raised", borderwidth=2)
        self.style.map("TButton",
                       background=[("active", "#555555"), ("pressed", "#222222"), ("hover", "#444444")],
                       foreground=[("active", "white"), ("pressed", "white"), ("hover", "white")],
                       relief=[("pressed", "sunken")])
        self.style.configure("TEntry", fieldbackground="#1a1a1a", foreground="white", insertcolor="white", relief="sunken", borderwidth=2)
        self.style.configure("TCombobox", fieldbackground="#1a1a1a", foreground="white", relief="sunken", borderwidth=2)
        self.style.configure("TRadiobutton", background="#000000", foreground="white", font=("Segoe UI", 9))
        self.style.configure("TCheckbutton", background="#000000", foreground="white", font=("Segoe UI", 9))
        self.style.configure("TNotebook", background="#000000", tabmargins=[2, 5, 2, 0], relief="raised", borderwidth=1)
        self.style.configure("TNotebook.Tab", background="#1a1a1a", foreground="white", padding=[12, 4], font=("Segoe UI", 9, "bold"), relief="raised", borderwidth=1)
        self.style.map("TNotebook.Tab",
                       background=[("selected", "#333333"), ("active", "#555555"), ("hover", "#444444")],
                       foreground=[("selected", "white")],
                       relief=[("selected", "sunken")])
        self.style.configure("TLabelframe", background="#000000", foreground="white", borderwidth=2, relief="groove")
        self.style.configure("TLabelframe.Label", background="#000000", foreground="white", font=("Segoe UI", 11, "bold"))
        self.current_theme = "dark"

    def setup_ui(self):
        # Create notebook (tabbed interface)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Create tabs
        self.create_user_details_tab()
        self.create_basic_calculator_tab()
        self.create_advanced_calculator_tab()
        self.create_investment_calculator_tab()
        self.create_salary_breakup_tab()
        self.create_charts_tab()

        # Theme toggle
        self.current_theme = "arc"  # Default theme
        self.theme_var = tk.StringVar(value="Light")
        theme_frame = ttk.Frame(self.root)
        theme_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=5)
        ttk.Label(theme_frame, text="Theme:").pack(side=tk.LEFT)
        ttk.Radiobutton(theme_frame, text="Light", variable=self.theme_var, value="Light", command=self.toggle_theme).pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(theme_frame, text="Dark", variable=self.theme_var, value="Dark", command=self.toggle_theme).pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(theme_frame, text="Red", variable=self.theme_var, value="Red", command=self.toggle_theme).pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(theme_frame, text="Blue", variable=self.theme_var, value="Blue", command=self.toggle_theme).pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(theme_frame, text="Green", variable=self.theme_var, value="Green", command=self.toggle_theme).pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(theme_frame, text="Purple", variable=self.theme_var, value="Purple", command=self.toggle_theme).pack(side=tk.LEFT, padx=5)

        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready ©️Made By Namandip Raj")
        self.status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def create_user_details_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="User Details")

        # User details form
        ttk.Label(tab, text="Personal Information", font=("Arial", 16, "bold")).pack(pady=20)

        form_frame = ttk.Frame(tab)
        form_frame.pack(pady=20)

        # Name
        ttk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.name_entry = ttk.Entry(form_frame, width=40)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        # Contact
        ttk.Label(form_frame, text="Contact:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.contact_entry = ttk.Entry(form_frame, width=40)
        self.contact_entry.grid(row=1, column=1, padx=5, pady=5)

        # Email
        ttk.Label(form_frame, text="Email:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.email_entry = ttk.Entry(form_frame, width=40)
        self.email_entry.grid(row=2, column=1, padx=5, pady=5)

        # Save button
        ttk.Button(form_frame, text="Save Details", command=self.save_user_details).grid(row=3, column=0, columnspan=2, pady=20)

    def create_basic_calculator_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Basic Calculator")

        # Basic calculator form
        ttk.Label(tab, text="Basic Tax Calculator", font=("Arial", 16, "bold")).pack(pady=20)

        form_frame = ttk.Frame(tab)
        form_frame.pack(pady=20)

        # Annual Income
        ttk.Label(form_frame, text="Annual Income (₹):").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.basic_income_entry = ttk.Entry(form_frame, width=30)
        self.basic_income_entry.grid(row=0, column=1, padx=5, pady=5)

        # Total Deductions
        ttk.Label(form_frame, text="Total Deductions (₹):").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.basic_deductions_entry = ttk.Entry(form_frame, width=30)
        self.basic_deductions_entry.grid(row=1, column=1, padx=5, pady=5)

        # Calculate button
        ttk.Button(form_frame, text="Calculate Tax", command=self.calculate_basic_tax).grid(row=2, column=0, columnspan=2, pady=20)

        # Results frame
        self.basic_results_frame = ttk.LabelFrame(tab, text="Tax Calculation Results")
        self.basic_results_frame.pack(pady=20, padx=20, fill="x")

        # Results labels
        self.basic_old_tax_label = ttk.Label(self.basic_results_frame, text="Old Regime Tax: ₹0")
        self.basic_old_tax_label.pack(anchor="w", padx=10, pady=2)

        self.basic_new_tax_label = ttk.Label(self.basic_results_frame, text="New Regime Tax: ₹0")
        self.basic_new_tax_label.pack(anchor="w", padx=10, pady=2)

        self.basic_savings_label = ttk.Label(self.basic_results_frame, text="Tax Savings: ₹0")
        self.basic_savings_label.pack(anchor="w", padx=10, pady=2)

        self.basic_better_option_label = ttk.Label(self.basic_results_frame, text="Better Option: ")
        self.basic_better_option_label.pack(anchor="w", padx=10, pady=2)

    def create_advanced_calculator_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Advanced Calculator")

        # Advanced calculator with detailed deductions
        ttk.Label(tab, text="Advanced Tax Calculator", font=("Arial", 16, "bold")).pack(pady=20)

        # Scrollable frame for inputs
        canvas = tk.Canvas(tab)
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Income section
        income_frame = ttk.LabelFrame(scrollable_frame, text="Income Details")
        income_frame.pack(pady=10, padx=10, fill="x")

        ttk.Label(income_frame, text="Annual Income (₹):").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.adv_income_entry = ttk.Entry(income_frame, width=30)
        self.adv_income_entry.grid(row=0, column=1, padx=5, pady=5)

        # Deductions section
        deductions_frame = ttk.LabelFrame(scrollable_frame, text="Deductions & Exemptions")
        deductions_frame.pack(pady=10, padx=10, fill="x")

        # HRA
        ttk.Label(deductions_frame, text="HRA Exemption (₹):").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.hra_entry = ttk.Entry(deductions_frame, width=30)
        self.hra_entry.grid(row=0, column=1, padx=5, pady=5)

        # LTA
        ttk.Label(deductions_frame, text="LTA Exemption (₹):").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.lta_entry = ttk.Entry(deductions_frame, width=30)
        self.lta_entry.grid(row=1, column=1, padx=5, pady=5)

        # Section 80C
        ttk.Label(deductions_frame, text="Section 80C (₹):").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.sec80c_entry = ttk.Entry(deductions_frame, width=30)
        self.sec80c_entry.grid(row=2, column=1, padx=5, pady=5)

        # Section 80D
        ttk.Label(deductions_frame, text="Section 80D (₹):").grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.sec80d_entry = ttk.Entry(deductions_frame, width=30)
        self.sec80d_entry.grid(row=3, column=1, padx=5, pady=5)

        # Section 80G
        ttk.Label(deductions_frame, text="Section 80G (₹):").grid(row=4, column=0, sticky="w", padx=5, pady=5)
        self.sec80g_entry = ttk.Entry(deductions_frame, width=30)
        self.sec80g_entry.grid(row=4, column=1, padx=5, pady=5)

        # Professional Tax
        ttk.Label(deductions_frame, text="Professional Tax (₹):").grid(row=5, column=0, sticky="w", padx=5, pady=5)
        self.prof_tax_entry = ttk.Entry(deductions_frame, width=30)
        self.prof_tax_entry.grid(row=5, column=1, padx=5, pady=5)

        # Other Deductions
        ttk.Label(deductions_frame, text="Other Deductions (₹):").grid(row=6, column=0, sticky="w", padx=5, pady=5)
        self.other_deductions_entry = ttk.Entry(deductions_frame, width=30)
        self.other_deductions_entry.grid(row=6, column=1, padx=5, pady=5)

        # Calculate button
        ttk.Button(scrollable_frame, text="Calculate Advanced Tax", command=self.calculate_advanced_tax).pack(pady=20)

        # Results frame
        self.adv_results_frame = ttk.LabelFrame(scrollable_frame, text="Detailed Tax Calculation Results")
        self.adv_results_frame.pack(pady=20, padx=10, fill="x")

        # Results labels
        self.adv_old_tax_label = ttk.Label(self.adv_results_frame, text="Old Regime Tax: ₹0")
        self.adv_old_tax_label.pack(anchor="w", padx=10, pady=2)

        self.adv_new_tax_label = ttk.Label(self.adv_results_frame, text="New Regime Tax: ₹0")
        self.adv_new_tax_label.pack(anchor="w", padx=10, pady=2)

        self.adv_savings_label = ttk.Label(self.adv_results_frame, text="Tax Savings: ₹0")
        self.adv_savings_label.pack(anchor="w", padx=10, pady=2)

        self.adv_better_option_label = ttk.Label(self.adv_results_frame, text="Better Option: ")
        self.adv_better_option_label.pack(anchor="w", padx=10, pady=2)

        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_investment_calculator_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Investment Calculator")

        ttk.Label(tab, text="Investment Calculator", font=("Arial", 16, "bold")).pack(pady=20)

        # Investment calculator form
        form_frame = ttk.Frame(tab)
        form_frame.pack(pady=20)

        # Principal Amount
        ttk.Label(form_frame, text="Principal Amount (₹):").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.principal_entry = ttk.Entry(form_frame, width=30)
        self.principal_entry.grid(row=0, column=1, padx=5, pady=5)

        # Annual Interest Rate
        ttk.Label(form_frame, text="Annual Interest Rate (%):").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.rate_entry = ttk.Entry(form_frame, width=30)
        self.rate_entry.grid(row=1, column=1, padx=5, pady=5)

        # Time Period
        ttk.Label(form_frame, text="Time Period (Years):").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.time_entry = ttk.Entry(form_frame, width=30)
        self.time_entry.grid(row=2, column=1, padx=5, pady=5)

        # Compound Frequency
        ttk.Label(form_frame, text="Compound Frequency:").grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.freq_var = tk.StringVar(value="Annually")
        freq_combo = ttk.Combobox(form_frame, textvariable=self.freq_var, values=["Annually", "Semi-Annually", "Quarterly", "Monthly"], state="readonly", width=27)
        freq_combo.grid(row=3, column=1, padx=5, pady=5)

        # Calculate button
        ttk.Button(form_frame, text="Calculate Investment", command=self.calculate_investment).grid(row=4, column=0, columnspan=2, pady=20)

        # Results frame
        self.investment_results_frame = ttk.LabelFrame(tab, text="Investment Calculation Results")
        self.investment_results_frame.pack(pady=20, padx=20, fill="x")

        # Results labels
        self.final_amount_label = ttk.Label(self.investment_results_frame, text="Final Amount: ₹0")
        self.final_amount_label.pack(anchor="w", padx=10, pady=2)

        self.total_interest_label = ttk.Label(self.investment_results_frame, text="Total Interest: ₹0")
        self.total_interest_label.pack(anchor="w", padx=10, pady=2)

        self.monthly_investment_label = ttk.Label(self.investment_results_frame, text="Monthly Investment Needed: ₹0")
        self.monthly_investment_label.pack(anchor="w", padx=10, pady=2)

    def create_salary_breakup_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Salary Breakup")

        ttk.Label(tab, text="Salary Breakup Analyzer", font=("Arial", 16, "bold")).pack(pady=20)

        # Salary breakup form
        form_frame = ttk.Frame(tab)
        form_frame.pack(pady=20)

        # Basic Salary
        ttk.Label(form_frame, text="Basic Salary (₹):").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.basic_salary_entry = ttk.Entry(form_frame, width=30)
        self.basic_salary_entry.grid(row=0, column=1, padx=5, pady=5)

        # HRA
        ttk.Label(form_frame, text="HRA (₹):").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.hra_salary_entry = ttk.Entry(form_frame, width=30)
        self.hra_salary_entry.grid(row=1, column=1, padx=5, pady=5)

        # Conveyance Allowance
        ttk.Label(form_frame, text="Conveyance Allowance (₹):").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.conveyance_entry = ttk.Entry(form_frame, width=30)
        self.conveyance_entry.grid(row=2, column=1, padx=5, pady=5)

        # LTA
        ttk.Label(form_frame, text="LTA (₹):").grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.lta_salary_entry = ttk.Entry(form_frame, width=30)
        self.lta_salary_entry.grid(row=3, column=1, padx=5, pady=5)

        # Other Allowances
        ttk.Label(form_frame, text="Other Allowances (₹):").grid(row=4, column=0, sticky="w", padx=5, pady=5)
        self.other_allowances_entry = ttk.Entry(form_frame, width=30)
        self.other_allowances_entry.grid(row=4, column=1, padx=5, pady=5)

        # Analyze button
        ttk.Button(form_frame, text="Analyze Salary Breakup", command=self.analyze_salary_breakup).grid(row=5, column=0, columnspan=2, pady=20)

        # Results frame
        self.salary_results_frame = ttk.LabelFrame(tab, text="Salary Breakup Analysis")
        self.salary_results_frame.pack(pady=20, padx=20, fill="x")

        # Results labels
        self.gross_salary_label = ttk.Label(self.salary_results_frame, text="Gross Salary: ₹0")
        self.gross_salary_label.pack(anchor="w", padx=10, pady=2)

        self.total_deductions_label = ttk.Label(self.salary_results_frame, text="Total Deductions: ₹0")
        self.total_deductions_label.pack(anchor="w", padx=10, pady=2)

        self.net_salary_label = ttk.Label(self.salary_results_frame, text="Net Salary: ₹0")
        self.net_salary_label.pack(anchor="w", padx=10, pady=2)

    def create_charts_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Charts & Reports")

        ttk.Label(tab, text="Tax Analysis Charts", font=("Arial", 16, "bold")).pack(pady=20)

        # Chart controls
        controls_frame = ttk.Frame(tab)
        controls_frame.pack(pady=10)

        ttk.Button(controls_frame, text="Generate Tax Comparison Chart", command=self.generate_tax_chart).pack(side=tk.LEFT, padx=5)
        ttk.Button(controls_frame, text="Export to PDF", command=self.export_pdf).pack(side=tk.LEFT, padx=5)
        ttk.Button(controls_frame, text="Export to Excel", command=self.export_excel).pack(side=tk.LEFT, padx=5)
        ttk.Button(controls_frame, text="Export to JSON", command=self.export_json).pack(side=tk.LEFT, padx=5)

        # Chart display area
        self.chart_frame = ttk.Frame(tab)
        self.chart_frame.pack(fill=tk.BOTH, expand=True, pady=10)

    def save_user_details(self):
        name = self.name_entry.get().strip()
        contact = self.contact_entry.get().strip()
        email = self.email_entry.get().strip()

        if not name or not contact or not email:
            messagebox.showerror("Error", "Please fill all fields")
            return

        if not self.validate_email(email):
            messagebox.showerror("Error", "Invalid email format")
            return

        if not self.validate_contact(contact):
            messagebox.showerror("Error", "Invalid contact number")
            return

        self.user_data = {
            'name': name,
            'contact': contact,
            'email': email
        }

        messagebox.showinfo("Success", "User details saved successfully!")
        self.status_var.set("User details saved")

    def validate_email(self, email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def validate_contact(self, contact):
        return contact.isdigit() and len(contact) == 10

    def calculate_basic_tax(self):
        try:
            income = float(self.basic_income_entry.get())
            deductions = float(self.basic_deductions_entry.get())

            if deductions > income:
                messagebox.showerror("Error", "Deductions cannot exceed income")
                return

            old_tax = self.calculate_tax_comprehensive(income, deductions, 'old')
            new_tax = self.calculate_tax_comprehensive(income, deductions, 'new')
            savings = abs(old_tax - new_tax)

            if new_tax < old_tax:
                better = "New Tax Regime"
            else:
                better = "Old Tax Regime"

            # Update labels
            self.basic_old_tax_label.config(text=f"Old Regime Tax: ₹{old_tax:,.2f}")
            self.basic_new_tax_label.config(text=f"New Regime Tax: ₹{new_tax:,.2f}")
            self.basic_savings_label.config(text=f"Tax Savings: ₹{savings:,.2f}")
            self.basic_better_option_label.config(text=f"Better Option: {better}")

            self.status_var.set("Basic tax calculation completed")

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values")

    def calculate_advanced_tax(self):
        try:
            income = float(self.adv_income_entry.get())
            hra = float(self.hra_entry.get() or 0)
            lta = float(self.lta_entry.get() or 0)
            sec80c = float(self.sec80c_entry.get() or 0)
            sec80d = float(self.sec80d_entry.get() or 0)
            sec80g = float(self.sec80g_entry.get() or 0)
            prof_tax = float(self.prof_tax_entry.get() or 0)
            other_deductions = float(self.other_deductions_entry.get() or 0)

            # Calculate total deductions (with limits)
            total_deductions = min(hra + lta, income * 0.5)  # HRA + LTA limited to 50% of basic
            total_deductions += min(sec80c, 150000)  # 80C limit
            total_deductions += min(sec80d, 50000)   # 80D limit
            total_deductions += sec80g  # 80G no limit specified
            total_deductions += prof_tax
            total_deductions += other_deductions

            if total_deductions > income:
                messagebox.showerror("Error", "Total deductions cannot exceed income")
                return

            old_tax = self.calculate_tax_comprehensive(income, total_deductions, 'old')
            new_tax = self.calculate_tax_comprehensive(income, total_deductions, 'new')
            savings = abs(old_tax - new_tax)

            if new_tax < old_tax:
                better = "New Tax Regime"
            else:
                better = "Old Tax Regime"

            # Update labels
            self.adv_old_tax_label.config(text=f"Old Regime Tax: ₹{old_tax:,.2f}")
            self.adv_new_tax_label.config(text=f"New Regime Tax: ₹{new_tax:,.2f}")
            self.adv_savings_label.config(text=f"Tax Savings: ₹{savings:,.2f}")
            self.adv_better_option_label.config(text=f"Better Option: {better}")

            self.status_var.set("Advanced tax calculation completed")

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values")

    def calculate_tax_comprehensive(self, income, deductions, regime='old'):
        """
        Comprehensive tax calculation with all deductions and latest FY 2024-25 slabs
        """
        # Standard Deduction
        std_deduction = 50000 if regime == 'new' else 50000

        # Calculate taxable income after deductions
        taxable_income = max(0, income - deductions - std_deduction)

        # Calculate tax based on regime
        if regime == 'old':
            tax = self.calculate_old_regime_tax(taxable_income)
        else:
            tax = self.calculate_new_regime_tax(taxable_income)

        # Add surcharge if applicable
        surcharge = self.calculate_surcharge(tax, taxable_income)

        # Add cess (4%)
        cess = (tax + surcharge) * 0.04

        total_tax = tax + surcharge + cess

        # Rebate under 87A for income <= 5L
        if taxable_income <= 500000 and total_tax <= 12500:
            total_tax = 0

        return round(total_tax, 2)

    def calculate_old_regime_tax(self, taxable_income):
        """Old regime tax calculation with FY 2024-25 slabs"""
        tax = 0
        if taxable_income <= 250000:
            tax = 0
        elif taxable_income <= 500000:
            tax = (taxable_income - 250000) * 0.05
        elif taxable_income <= 1000000:
            tax = (250000 * 0.05) + (taxable_income - 500000) * 0.20
        else:
            tax = (250000 * 0.05) + (500000 * 0.20) + (taxable_income - 1000000) * 0.30
        return tax

    def calculate_new_regime_tax(self, taxable_income):
        """New regime tax calculation with FY 2024-25 slabs"""
        tax = 0
        if taxable_income <= 300000:
            tax = 0
        elif taxable_income <= 700000:
            tax = (taxable_income - 300000) * 0.05
        elif taxable_income <= 1000000:
            tax = (400000 * 0.05) + (taxable_income - 700000) * 0.10
        elif taxable_income <= 1200000:
            tax = (400000 * 0.05) + (300000 * 0.10) + (taxable_income - 1000000) * 0.15
        elif taxable_income <= 1500000:
            tax = (400000 * 0.05) + (300000 * 0.10) + (200000 * 0.15) + (taxable_income - 1200000) * 0.20
        else:
            tax = (400000 * 0.05) + (300000 * 0.10) + (200000 * 0.15) + (300000 * 0.20) + (taxable_income - 1500000) * 0.30
        return tax

    def calculate_surcharge(self, tax, taxable_income):
        """Calculate surcharge based on income slabs"""
        surcharge = 0
        if taxable_income > 50000000:  # Above 5 Cr
            surcharge = tax * 0.37
        elif taxable_income > 20000000:  # 2-5 Cr
            surcharge = tax * 0.25
        elif taxable_income > 10000000:  # 1-2 Cr
            surcharge = tax * 0.22
        elif taxable_income > 1500000:  # 15-100 L
            surcharge = tax * 0.10
        return surcharge

    def generate_tax_chart(self):
        # Clear previous chart
        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        # Sample data for demonstration
        incomes = [300000, 500000, 800000, 1200000, 1500000, 2000000]
        old_taxes = [self.calculate_tax_comprehensive(inc, 50000, 'old') for inc in incomes]
        new_taxes = [self.calculate_tax_comprehensive(inc, 50000, 'new') for inc in incomes]

        fig, ax = plt.subplots(figsize=(8, 6))
        ax.plot(incomes, old_taxes, label='Old Regime', marker='o', linewidth=2)
        ax.plot(incomes, new_taxes, label='New Regime', marker='s', linewidth=2)
        ax.set_xlabel('Annual Income (₹)')
        ax.set_ylabel('Tax Amount (₹)')
        ax.set_title('Tax Comparison: Old vs New Regime')
        ax.legend()
        ax.grid(True, alpha=0.3)

        # Format x-axis labels
        ax.set_xticklabels([f'{x:,.0f}' for x in ax.get_xticks()])

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def export_pdf(self):
        # PDF export functionality
        messagebox.showinfo("Export", "PDF export functionality coming soon!")

    def export_excel(self):
        # Excel export functionality
        messagebox.showinfo("Export", "Excel export functionality coming soon!")

    def analyze_salary_breakup(self):
        try:
            basic = float(self.basic_salary_entry.get() or 0)
            hra = float(self.hra_salary_entry.get() or 0)
            conveyance = float(self.conveyance_entry.get() or 0)
            lta = float(self.lta_salary_entry.get() or 0)
            other = float(self.other_allowances_entry.get() or 0)

            # Calculate gross salary
            gross_salary = basic + hra + conveyance + lta + other

            # Standard deductions (assume 50,000 standard deduction + professional tax)
            total_deductions = 50000 + 2400  # Professional tax approx

            # Calculate tax (assume old regime for simplicity)
            tax = self.calculate_tax_comprehensive(gross_salary, total_deductions, 'old')

            # Net salary after tax
            net_salary = gross_salary - tax

            # Update labels
            self.gross_salary_label.config(text=f"Gross Salary: ₹{gross_salary:,.2f}")
            self.total_deductions_label.config(text=f"Total Deductions: ₹{total_deductions:,.2f}")
            self.net_salary_label.config(text=f"Net Salary: ₹{net_salary:,.2f}")

            self.status_var.set("Salary breakup analysis completed")

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values")

    def export_pdf(self):
        # PDF export functionality
        try:
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)

            # Title
            pdf.cell(200, 10, txt="Income Tax Calculation Report", ln=True, align='C')

            # User details
            pdf.cell(200, 10, txt=f"Name: {self.user_data['name']}", ln=True)
            pdf.cell(200, 10, txt=f"Email: {self.user_data['email']}", ln=True)

            # Tax details
            pdf.cell(200, 10, txt=f"Annual Income: ₹{self.calculation_data['income']:,.2f}", ln=True)
            pdf.cell(200, 10, txt=f"Total Deductions: ₹{sum(self.calculation_data.values()):,.2f}", ln=True)

            # Save PDF
            file_path = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
            )

            if file_path:
                pdf.output(file_path)
                messagebox.showinfo("Success", "Report exported to PDF successfully!")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to export PDF: {str(e)}")

    def export_excel(self):
        # Excel export functionality
        try:
            data = {
                'Category': ['Annual Income', 'HRA', 'LTA', 'Section 80C', 'Section 80D', 'Section 80G', 'Professional Tax', 'Other Deductions'],
                'Amount': [
                    self.calculation_data['income'],
                    self.calculation_data['hra'],
                    self.calculation_data['lta'],
                    self.calculation_data['section_80c'],
                    self.calculation_data['section_80d'],
                    self.calculation_data['section_80g'],
                    self.calculation_data['professional_tax'],
                    self.calculation_data['other_deductions']
                ]
            }

            df = pd.DataFrame(data)

            file_path = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")]
            )

            if file_path:
                df.to_excel(file_path, index=False)
                messagebox.showinfo("Success", "Data exported to Excel successfully!")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to export Excel: {str(e)}")

    def calculate_investment(self):
        try:
            principal = float(self.principal_entry.get())
            rate = float(self.rate_entry.get()) / 100  # Convert percentage to decimal
            time = float(self.time_entry.get())
            freq = self.freq_var.get()

            # Determine compounding frequency
            if freq == "Annually":
                n = 1
            elif freq == "Semi-Annually":
                n = 2
            elif freq == "Quarterly":
                n = 4
            else:  # Monthly
                n = 12

            # Calculate compound interest
            final_amount = principal * (1 + rate/n) ** (n * time)
            total_interest = final_amount - principal

            # Calculate monthly investment needed for target amount (assuming current final_amount as target)
            # This is a simple calculation - monthly investment needed to reach final_amount
            monthly_rate = rate / 12
            if monthly_rate > 0:
                monthly_investment = principal * (monthly_rate * (1 + monthly_rate)**(time*12)) / ((1 + monthly_rate)**(time*12) - 1)
            else:
                monthly_investment = principal / (time * 12)

            # Update labels
            self.final_amount_label.config(text=f"Final Amount: ₹{final_amount:,.2f}")
            self.total_interest_label.config(text=f"Total Interest: ₹{total_interest:,.2f}")
            self.monthly_investment_label.config(text=f"Monthly Investment Needed: ₹{monthly_investment:,.2f}")

            self.status_var.set("Investment calculation completed")

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values")

    def toggle_theme(self):
        selected_theme = self.theme_var.get()
        if selected_theme == "Light":
            self.apply_light_theme()
        elif selected_theme == "Dark":
            self.apply_dark_theme()
        elif selected_theme == "Red":
            # Apply the custom red theme
            self.style.configure("TFrame", background="#000000", relief="raised", borderwidth=1)
            self.style.configure("TLabel", background="#000000", foreground="white", font=("Segoe UI", 10, "bold"))
            self.style.configure("TButton", background="#e74c3c", foreground="white", font=("Segoe UI", 10, "bold"), relief="raised", borderwidth=2)
            self.style.map("TButton",
                           background=[("active", "#c0392b"), ("pressed", "#a93226"), ("hover", "#ec7063")],
                           foreground=[("active", "white"), ("pressed", "white"), ("hover", "white")],
                           relief=[("pressed", "sunken")])
            self.style.configure("TEntry", fieldbackground="#1a1a1a", foreground="white", insertcolor="white", relief="sunken", borderwidth=2)
            self.style.configure("TCombobox", fieldbackground="#1a1a1a", foreground="white", relief="sunken", borderwidth=2)
            self.style.configure("TRadiobutton", background="#000000", foreground="white", font=("Segoe UI", 9))
            self.style.configure("TCheckbutton", background="#000000", foreground="white", font=("Segoe UI", 9))
            self.style.configure("TNotebook", background="#000000", tabmargins=[2, 5, 2, 0], relief="raised", borderwidth=1)
            self.style.configure("TNotebook.Tab", background="#1a1a1a", foreground="white", padding=[12, 4], font=("Segoe UI", 9, "bold"), relief="raised", borderwidth=1)
            self.style.map("TNotebook.Tab",
                           background=[("selected", "#e74c3c"), ("active", "#c0392b"), ("hover", "#ec7063")],
                           foreground=[("selected", "white")],
                           relief=[("selected", "sunken")])
            self.style.configure("TLabelframe", background="#000000", foreground="white", borderwidth=2, relief="groove")
            self.style.configure("TLabelframe.Label", background="#000000", foreground="white", font=("Segoe UI", 11, "bold"))
            self.current_theme = "red"
        elif selected_theme == "Blue":
            # Apply the custom blue theme
            self.style.configure("TFrame", background="#000000", relief="raised", borderwidth=1)
            self.style.configure("TLabel", background="#000000", foreground="white", font=("Segoe UI", 10, "bold"))
            self.style.configure("TButton", background="#3498db", foreground="white", font=("Segoe UI", 10, "bold"), relief="raised", borderwidth=2)
            self.style.map("TButton",
                           background=[("active", "#2980b9"), ("pressed", "#21618c"), ("hover", "#5dade2")],
                           foreground=[("active", "white"), ("pressed", "white"), ("hover", "white")],
                           relief=[("pressed", "sunken")])
            self.style.configure("TEntry", fieldbackground="#1a1a1a", foreground="white", insertcolor="white", relief="sunken", borderwidth=2)
            self.style.configure("TCombobox", fieldbackground="#1a1a1a", foreground="white", relief="sunken", borderwidth=2)
            self.style.configure("TRadiobutton", background="#000000", foreground="white", font=("Segoe UI", 9))
            self.style.configure("TCheckbutton", background="#000000", foreground="white", font=("Segoe UI", 9))
            self.style.configure("TNotebook", background="#000000", tabmargins=[2, 5, 2, 0], relief="raised", borderwidth=1)
            self.style.configure("TNotebook.Tab", background="#1a1a1a", foreground="white", padding=[12, 4], font=("Segoe UI", 9, "bold"), relief="raised", borderwidth=1)
            self.style.map("TNotebook.Tab",
                           background=[("selected", "#3498db"), ("active", "#2980b9"), ("hover", "#5dade2")],
                           foreground=[("selected", "white")],
                           relief=[("selected", "sunken")])
            self.style.configure("TLabelframe", background="#000000", foreground="white", borderwidth=2, relief="groove")
            self.style.configure("TLabelframe.Label", background="#000000", foreground="white", font=("Segoe UI", 11, "bold"))
            self.current_theme = "blue"
        elif selected_theme == "Green":
            # Apply the custom green theme
            self.style.configure("TFrame", background="#000000", relief="raised", borderwidth=1)
            self.style.configure("TLabel", background="#000000", foreground="white", font=("Segoe UI", 10, "bold"))
            self.style.configure("TButton", background="#27ae60", foreground="white", font=("Segoe UI", 10, "bold"), relief="raised", borderwidth=2)
            self.style.map("TButton",
                           background=[("active", "#229954"), ("pressed", "#1e8449"), ("hover", "#58d68d")],
                           foreground=[("active", "white"), ("pressed", "white"), ("hover", "white")],
                           relief=[("pressed", "sunken")])
            self.style.configure("TEntry", fieldbackground="#1a1a1a", foreground="white", insertcolor="white", relief="sunken", borderwidth=2)
            self.style.configure("TCombobox", fieldbackground="#1a1a1a", foreground="white", relief="sunken", borderwidth=2)
            self.style.configure("TRadiobutton", background="#000000", foreground="white", font=("Segoe UI", 9))
            self.style.configure("TCheckbutton", background="#000000", foreground="white", font=("Segoe UI", 9))
            self.style.configure("TNotebook", background="#000000", tabmargins=[2, 5, 2, 0], relief="raised", borderwidth=1)
            self.style.configure("TNotebook.Tab", background="#1a1a1a", foreground="white", padding=[12, 4], font=("Segoe UI", 9, "bold"), relief="raised", borderwidth=1)
            self.style.map("TNotebook.Tab",
                           background=[("selected", "#27ae60"), ("active", "#229954"), ("hover", "#58d68d")],
                           foreground=[("selected", "white")],
                           relief=[("selected", "sunken")])
            self.style.configure("TLabelframe", background="#000000", foreground="white", borderwidth=2, relief="groove")
            self.style.configure("TLabelframe.Label", background="#000000", foreground="white", font=("Segoe UI", 11, "bold"))
            self.current_theme = "green"
        elif selected_theme == "Purple":
            # Apply the custom purple theme
            self.style.configure("TFrame", background="#000000", relief="raised", borderwidth=1)
            self.style.configure("TLabel", background="#000000", foreground="white", font=("Segoe UI", 10, "bold"))
            self.style.configure("TButton", background="#8e44ad", foreground="white", font=("Segoe UI", 10, "bold"), relief="raised", borderwidth=2)
            self.style.map("TButton",
                           background=[("active", "#7d3c98"), ("pressed", "#6c3483"), ("hover", "#bb8fce")],
                           foreground=[("active", "white"), ("pressed", "white"), ("hover", "white")],
                           relief=[("pressed", "sunken")])
            self.style.configure("TEntry", fieldbackground="#1a1a1a", foreground="white", insertcolor="white", relief="sunken", borderwidth=2)
            self.style.configure("TCombobox", fieldbackground="#1a1a1a", foreground="white", relief="sunken", borderwidth=2)
            self.style.configure("TRadiobutton", background="#000000", foreground="white", font=("Segoe UI", 9))
            self.style.configure("TCheckbutton", background="#000000", foreground="white", font=("Segoe UI", 9))
            self.style.configure("TNotebook", background="#000000", tabmargins=[2, 5, 2, 0], relief="raised", borderwidth=1)
            self.style.configure("TNotebook.Tab", background="#1a1a1a", foreground="white", padding=[12, 4], font=("Segoe UI", 9, "bold"), relief="raised", borderwidth=1)
            self.style.map("TNotebook.Tab",
                           background=[("selected", "#8e44ad"), ("active", "#7d3c98"), ("hover", "#bb8fce")],
                           foreground=[("selected", "white")],
                           relief=[("selected", "sunken")])
            self.style.configure("TLabelframe", background="#000000", foreground="white", borderwidth=2, relief="groove")
            self.style.configure("TLabelframe.Label", background="#000000", foreground="white", font=("Segoe UI", 11, "bold"))
            self.current_theme = "purple"
        self.status_var.set(f"Theme changed to {selected_theme}")

    def export_json(self):
        # JSON export functionality
        data = {
            'user_data': self.user_data,
            'calculation_data': self.calculation_data,
            'timestamp': pd.Timestamp.now().isoformat()
        }

        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )

        if file_path:
            with open(file_path, 'w') as f:
                json.dump(data, f, indent=4)
            messagebox.showinfo("Success", "Data exported to JSON successfully!")

def main():
    root = tk.Tk()
    app = IncomeTaxCalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
