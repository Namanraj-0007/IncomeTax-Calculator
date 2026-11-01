"""
Report Generator: PDF, Excel, JSON, and Clipboard export utilities
for Indian Income Tax Calculator.

©️ Made By Namandip Raj
"""

import os
import json
import datetime
from typing import Dict, Any
from fpdf import FPDF
import pandas as pd


class TaxReportPDF(FPDF):
    """Clean, modern PDF report for Tax calculation results."""

    def __init__(self, user_name="Taxpayer"):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.user_name = user_name
        self.set_auto_page_break(auto=True, margin=15)

    def header(self):
        # Header banner
        self.set_fill_color(30, 41, 59)  # Deep slate
        self.rect(0, 0, 210, 24, 'F')
        self.set_text_color(255, 255, 255)
        self.set_font("Helvetica", "B", 14)
        self.set_xy(10, 6)
        self.cell(0, 7, "INCOME TAX ADVISORY & COMPUTATION REPORT", ln=True, align="L")
        self.set_font("Helvetica", "", 9)
        self.set_xy(10, 14)
        self.cell(0, 5, "FY 2024-25 (AY 2025-26) | Indian Income Tax Planning Suite", ln=True, align="L")
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(140, 140, 140)
        self.cell(0, 10, f"Page {self.page_no()} | Generated on {datetime.date.today().strftime('%d-%b-%Y')} | (c) Made By Namandip Raj", align="C")


class ReportGenerator:
    """Handles report generation across PDF, Excel, JSON, and Clipboard text."""

    @staticmethod
    def generate_pdf(file_path: str, user_data: Dict[str, str], comparison_data: Dict[str, Any], salary_data: Dict[str, Any] = None):
        """Generates a professional multi-section tax report PDF."""
        name = user_data.get('name', 'Valued Taxpayer')
        email = user_data.get('email', 'N/A')
        contact = user_data.get('contact', 'N/A')

        pdf = TaxReportPDF(user_name=name)
        pdf.add_page()

        # Taxpayer Details Card
        pdf.set_fill_color(245, 247, 250)
        pdf.set_draw_color(220, 225, 230)
        pdf.rect(10, 30, 190, 24, 'DF')

        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(30, 41, 59)
        pdf.set_xy(14, 33)
        pdf.cell(40, 5, f"Taxpayer Name: {name}")
        pdf.set_xy(110, 33)
        pdf.cell(40, 5, f"Contact No: {contact}")
        pdf.set_xy(14, 41)
        pdf.cell(40, 5, f"Email: {email}")
        pdf.set_xy(110, 41)
        pdf.cell(40, 5, f"Financial Year: {comparison_data.get('new_regime', {}).get('financial_year', '2024-25')}")

        # Summary Winner Badge
        winner = comparison_data.get('recommended_regime', 'New Tax Regime')
        savings = comparison_data.get('tax_savings', 0.0)

        pdf.set_xy(10, 60)
        pdf.set_fill_color(236, 253, 245)  # Light mint
        pdf.set_draw_color(16, 185, 129)   # Emerald border
        pdf.rect(10, 58, 190, 16, 'DF')

        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(6, 95, 70)
        pdf.set_xy(14, 63)
        pdf.cell(0, 6, f"RECOMMENDATION: {winner.upper()} (SAVINGS: Rs. {savings:,.2f})", ln=True)

        # Comparison Table
        pdf.ln(8)
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(30, 41, 59)
        pdf.cell(0, 7, "Regime Comparison Breakdown", ln=True)

        old_res = comparison_data.get('old_regime', {})
        new_res = comparison_data.get('new_regime', {})

        # Table Header
        pdf.set_fill_color(226, 232, 240)
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_text_color(30, 41, 59)
        col_w = [70, 60, 60]

        pdf.cell(col_w[0], 7, "Parameter", 1, 0, "L", fill=True)
        pdf.cell(col_w[1], 7, "Old Regime (Rs.)", 1, 0, "R", fill=True)
        pdf.cell(col_w[2], 7, "New Regime (Rs.)", 1, 1, "R", fill=True)

        # Table Rows
        rows = [
            ("Gross Total Income", old_res.get('gross_income', 0), new_res.get('gross_income', 0)),
            ("Standard Deduction", old_res.get('standard_deduction', 0), new_res.get('standard_deduction', 0)),
            ("Chapter VI-A / Other Deductions", old_res.get('total_deductions', 0) - old_res.get('standard_deduction', 0), new_res.get('total_deductions', 0) - new_res.get('standard_deduction', 0)),
            ("Total Deductions Claimed", old_res.get('total_deductions', 0), new_res.get('total_deductions', 0)),
            ("Net Taxable Income", old_res.get('net_taxable_income', 0), new_res.get('net_taxable_income', 0)),
            ("Income Tax at Slab Rates", old_res.get('slab_tax_before_rebate', 0), new_res.get('slab_tax_before_rebate', 0)),
            ("Section 87A Tax Rebate", -old_res.get('rebate_87a', 0), -new_res.get('rebate_87a', 0)),
            ("Marginal Relief (Sec 87A)", 0.0, -new_res.get('marginal_relief_87a', 0)),
            ("Surcharge", old_res.get('surcharge', 0), new_res.get('surcharge', 0)),
            ("Health & Education Cess (4%)", old_res.get('cess', 0), new_res.get('cess', 0)),
            ("Total Tax Payable", old_res.get('total_tax', 0), new_res.get('total_tax', 0)),
            ("Effective Tax Rate", f"{old_res.get('effective_tax_rate', 0)}%", f"{new_res.get('effective_tax_rate', 0)}%"),
            ("Net Annual Take-Home", old_res.get('annual_in_hand', 0), new_res.get('annual_in_hand', 0)),
            ("Estimated Monthly Take-Home", old_res.get('monthly_take_home', 0), new_res.get('monthly_take_home', 0))
        ]

        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(50, 50, 50)
        fill = False

        for label, v_old, v_new in rows:
            pdf.set_fill_color(248, 250, 252) if fill else pdf.set_fill_color(255, 255, 255)
            pdf.set_font("Helvetica", "B" if "Total Tax" in label or "Take-Home" in label else "", 9)

            pdf.cell(col_w[0], 6.5, f"  {label}", 1, 0, "L", fill=True)

            val_old_str = f"{v_old:,.2f}" if isinstance(v_old, (int, float)) else str(v_old)
            val_new_str = f"{v_new:,.2f}" if isinstance(v_new, (int, float)) else str(v_new)

            pdf.cell(col_w[1], 6.5, f"{val_old_str}  ", 1, 0, "R", fill=True)
            pdf.cell(col_w[2], 6.5, f"{val_new_str}  ", 1, 1, "R", fill=True)
            fill = not fill

        # Tax Saving Advisory & Insights
        pdf.ln(5)
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(30, 41, 59)
        pdf.set_x(10)
        pdf.cell(190, 7, "Personalized Tax Saving Insights & Recommendations", ln=True)

        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(51, 65, 85)

        for tip in comparison_data.get('advice', []):
            clean_tip = tip.replace('**', '').replace('💡', '-').replace('🎯', '-').replace('🏆', '-').replace('📈', '-').replace('🛡️', '-').replace('🏢', '-').replace('🏥', '-').replace('⚖️', '-')
            clean_tip = clean_tip.replace('₹', 'Rs. ')
            pdf.set_x(10)
            pdf.multi_cell(190, 5.5, f"  * {clean_tip}")

        # Legal Tax Saving Blueprint Summary
        try:
            from tax_engine import LegalTaxSavingEngine
            gross = comparison_data.get('gross_income', 1500000.0)
            legal_plan = LegalTaxSavingEngine.calculate_total_legal_savings(gross, ['sec_80ccd_2', 'hra_parents', 'tax_free_perks', 'sec_80ccd_1b', 'sec_80d_health', 'ltcg_harvesting'])
            pdf.ln(2)
            pdf.set_font("Helvetica", "B", 10)
            pdf.set_text_color(5, 150, 105)
            pdf.set_x(10)
            pdf.cell(190, 6, f"Legal Tax Saving Blueprint: Up to Rs. {legal_plan['total_savings']:,.2f}/year legally saved!", ln=True)
            pdf.set_font("Helvetica", "", 8.5)
            pdf.set_text_color(71, 85, 105)
            for s in legal_plan['selected_strategies'][:4]:
                pdf.set_x(10)
                clean_s = s['title'].replace('🏢 ', '').replace('🏠 ', '').replace('💳 ', '').replace('🛡️ ', '').replace('🏥 ', '').replace('📈 ', '')
                pdf.multi_cell(190, 5, f"  [+] {clean_s} ({s['section']}): Saves ~Rs. {s['potential_savings']:,.0f}")
        except Exception:
            pass

        # Salary Structure if available
        if salary_data:
            pdf.ln(4)
            pdf.set_font("Helvetica", "B", 11)
            pdf.set_text_color(30, 41, 59)
            pdf.set_x(10)
            pdf.cell(190, 7, "Salary Structure & Monthly In-Hand Pay", ln=True)

            sal_rows = [
                ("Annual CTC", f"Rs. {salary_data.get('ctc_annual', 0):,.2f}"),
                ("Basic Salary", f"Rs. {salary_data.get('basic_salary', 0):,.2f}"),
                ("HRA (House Rent Allowance)", f"Rs. {salary_data.get('hra', 0):,.2f}"),
                ("Special Allowance", f"Rs. {salary_data.get('special_allowance', 0):,.2f}"),
                ("Gross Salary (Annual)", f"Rs. {salary_data.get('gross_salary', 0):,.2f}"),
                ("Employee EPF Contribution (12%)", f"Rs. {salary_data.get('pf_employee', 0):,.2f}"),
                ("Employer EPF Contribution (12%)", f"Rs. {salary_data.get('pf_employer', 0):,.2f}"),
                ("Professional Tax", f"Rs. {salary_data.get('professional_tax', 0):,.2f}"),
                ("Net In-Hand Salary (Annual Pre-Tax)", f"Rs. {salary_data.get('take_home_pre_tax_annual', 0):,.2f}"),
                ("Estimated Monthly In-Hand (Pre-Tax)", f"Rs. {salary_data.get('take_home_pre_tax_monthly', 0):,.2f}")
            ]

            pdf.set_font("Helvetica", "", 9)
            for s_label, s_val in sal_rows:
                pdf.set_x(10)
                pdf.cell(95, 6, f"  {s_label}", 1, 0, "L")
                pdf.cell(95, 6, f"{s_val}  ", 1, 1, "R")

        pdf.output(file_path)

    @staticmethod
    def generate_excel(file_path: str, user_data: Dict[str, str], comparison_data: Dict[str, Any], salary_data: Dict[str, Any] = None):
        """Generates comprehensive multi-sheet Excel workbook."""
        old_res = comparison_data.get('old_regime', {})
        new_res = comparison_data.get('new_regime', {})

        # Sheet 1: Comparison
        comp_df = pd.DataFrame({
            'Tax Parameter': [
                'Gross Annual Income',
                'Standard Deduction',
                'Other Deductions & Exemptions',
                'Total Deductions',
                'Net Taxable Income',
                'Slab Tax (Before Rebate)',
                'Rebate Section 87A',
                'Marginal Relief u/s 87A',
                'Slab Tax After Rebate',
                'Surcharge',
                'Health & Education Cess (4%)',
                'Total Tax Payable',
                'Effective Tax Rate (%)',
                'Annual In-Hand Income',
                'Monthly Take-Home Pay'
            ],
            'Old Regime (INR)': [
                old_res.get('gross_income', 0),
                old_res.get('standard_deduction', 0),
                old_res.get('total_deductions', 0) - old_res.get('standard_deduction', 0),
                old_res.get('total_deductions', 0),
                old_res.get('net_taxable_income', 0),
                old_res.get('slab_tax_before_rebate', 0),
                -old_res.get('rebate_87a', 0),
                0.0,
                old_res.get('slab_tax', 0),
                old_res.get('surcharge', 0),
                old_res.get('cess', 0),
                old_res.get('total_tax', 0),
                old_res.get('effective_tax_rate', 0),
                old_res.get('annual_in_hand', 0),
                old_res.get('monthly_take_home', 0)
            ],
            'New Regime (INR)': [
                new_res.get('gross_income', 0),
                new_res.get('standard_deduction', 0),
                new_res.get('total_deductions', 0) - new_res.get('standard_deduction', 0),
                new_res.get('total_deductions', 0),
                new_res.get('net_taxable_income', 0),
                new_res.get('slab_tax_before_rebate', 0),
                -new_res.get('rebate_87a', 0),
                -new_res.get('marginal_relief_87a', 0),
                new_res.get('slab_tax', 0),
                new_res.get('surcharge', 0),
                new_res.get('cess', 0),
                new_res.get('total_tax', 0),
                new_res.get('effective_tax_rate', 0),
                new_res.get('annual_in_hand', 0),
                new_res.get('monthly_take_home', 0)
            ]
        })

        # Sheet 2: Deductions Breakdown
        old_ded = old_res.get('deduction_breakdown', {})
        ded_df = pd.DataFrame([
            {'Section / Item': k.upper().replace('_', ' '), 'Amount Claimed (INR)': v}
            for k, v in old_ded.items()
        ])

        with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
            comp_df.to_excel(writer, sheet_name='Tax Comparison', index=False)
            if not ded_df.empty:
                ded_df.to_excel(writer, sheet_name='Deductions Claimed', index=False)

            if salary_data:
                sal_df = pd.DataFrame([
                    {'Component': k.upper().replace('_', ' '), 'Amount (INR)': v}
                    for k, v in salary_data.items()
                ])
                sal_df.to_excel(writer, sheet_name='Salary Breakup', index=False)

    @staticmethod
    def generate_json(file_path: str, user_data: Dict[str, str], comparison_data: Dict[str, Any], salary_data: Dict[str, Any] = None):
        """Exports calculation state to JSON."""
        payload = {
            'metadata': {
                'generated_at': datetime.datetime.now().isoformat(),
                'version': '2.0.0',
                'watermark': 'Made By Namandip Raj'
            },
            'user_data': user_data,
            'comparison': comparison_data,
            'salary_breakup': salary_data
        }
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(payload, f, indent=4)

    @staticmethod
    def generate_clipboard_summary(user_data: Dict[str, str], comparison_data: Dict[str, Any]) -> str:
        """Creates a formatted text summary ideal for clipboard, email, or chat."""
        name = user_data.get('name', 'Taxpayer')
        winner = comparison_data.get('recommended_regime', 'New Tax Regime')
        savings = comparison_data.get('tax_savings', 0.0)
        old_t = comparison_data.get('old_regime', {}).get('total_tax', 0.0)
        new_t = comparison_data.get('new_regime', {}).get('total_tax', 0.0)
        gross = comparison_data.get('gross_income', 0.0)

        lines = [
            f"=== 🇮🇳 INCOME TAX COMPUTATION SUMMARY ===",
            f"Taxpayer: {name}",
            f"Gross Total Income: ₹{gross:,.2f}",
            f"----------------------------------------",
            f"Old Regime Tax:  ₹{old_t:,.2f}",
            f"New Regime Tax:  ₹{new_t:,.2f}",
            f"----------------------------------------",
            f"⭐ Recommendation: {winner.upper()}",
            f"💰 Tax Savings:    ₹{savings:,.2f}",
            f"----------------------------------------",
            f"Generated via Income Tax Calculator ©️ Made By Namandip Raj"
        ]
        return "\n".join(lines)
