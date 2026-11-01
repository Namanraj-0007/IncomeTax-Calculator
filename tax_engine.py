"""
Tax Engine: Comprehensive Indian Income Tax Calculation & Financial Planning Library
Fully updated for Union Budget 2024 (Finance Act 2024) for FY 2024-25 & FY 2025-26.
Covers:
- Standard Deduction (₹75,000 New Regime / ₹50,000 Old Regime)
- Revised New Regime Slabs & Section 87A Rebate up to ₹7,00,000 (Tax = 0)
- Section 87A Marginal Relief formula
- Capital Gains Tax (Budget 2024: Equity STCG @ 20%, Equity LTCG @ 12.5% over ₹1.25L exemption)
- Presumptive Taxation (Section 44ADA for Professionals @ 50% & Section 44AD for Businesses @ 6%/8%)
- Family Pension Deduction (Budget 2024: increased to ₹25,000)
- Section 80CCD(2) Employer NPS increased to 14% for all employers in both regimes
- Complete Chapter VI-A deductions & HRA Exemption (Section 10(13A))
- Wealth Calculators: SIP, Lumpsum, PPF, NPS, Loan EMI, CTC Breakup

©️ Made By Namandip Raj
"""

import math
from typing import Dict, Any, List, Tuple


class TaxEngine:
    """Core Indian Income Tax computation engine supporting both Old and New Tax Regimes."""

    # Standard Deductions
    STD_DEDUCTION_OLD = 50_000
    STD_DEDUCTION_NEW_SALARIED = 75_000  # Revised in Budget 2024 (was 50,000 in FY 2023-24)
    STD_DEDUCTION_NEW_FY23 = 50_000

    @staticmethod
    def calculate_hra_exemption(basic_salary: float, da: float, hra_received: float,
                                rent_paid: float, is_metro: bool = True) -> Dict[str, float]:
        """
        Calculates House Rent Allowance (HRA) exemption under Section 10(13A).
        Exemption is minimum of:
        1. Actual HRA received
        2. 50% (Metro) or 40% (Non-Metro) of (Basic + DA)
        3. Rent paid in excess of 10% of (Basic + DA)
        """
        salary_for_hra = max(0.0, basic_salary + da)
        metro_percent = 0.50 if is_metro else 0.40

        rule1_actual = max(0.0, hra_received)
        rule2_percent = salary_for_hra * metro_percent
        rule3_rent_excess = max(0.0, rent_paid - (0.10 * salary_for_hra))

        exempt_amount = min(rule1_actual, rule2_percent, rule3_rent_excess)
        taxable_hra = max(0.0, rule1_actual - exempt_amount)

        return {
            'exempt_hra': round(exempt_amount, 2),
            'taxable_hra': round(taxable_hra, 2),
            'rule_actual': round(rule1_actual, 2),
            'rule_salary_percent': round(rule2_percent, 2),
            'rule_rent_excess': round(rule3_rent_excess, 2)
        }

    @staticmethod
    def calculate_capital_gains_tax(
        equity_stcg_111a: float = 0.0,
        equity_ltcg_112a: float = 0.0,
        other_stcg: float = 0.0,
        other_ltcg: float = 0.0
    ) -> Dict[str, Any]:
        """
        Calculates capital gains tax under Union Budget 2024 revisions:
        - Equity STCG (u/s 111A): 20% (increased from 15% in Budget 2024)
        - Equity LTCG (u/s 112A): 12.5% on gains exceeding ₹1,25,000 exemption (raised from ₹1 Lakh)
        - Other LTCG (u/s 112): 12.5%
        - Other STCG: added to normal income and taxed at slab rates
        """
        # Section 111A
        stcg_equity_tax = max(0.0, equity_stcg_111a) * 0.20

        # Section 112A (exemption threshold: ₹1,25,000)
        exemption_limit = 125_000.0
        taxable_ltcg_equity = max(0.0, equity_ltcg_112a - exemption_limit)
        ltcg_equity_tax = taxable_ltcg_equity * 0.125

        # Other LTCG
        other_ltcg_tax = max(0.0, other_ltcg) * 0.125

        total_cg_special_tax = stcg_equity_tax + ltcg_equity_tax + other_ltcg_tax

        return {
            'equity_stcg_111a': equity_stcg_111a,
            'stcg_equity_tax': round(stcg_equity_tax, 2),
            'equity_ltcg_112a': equity_ltcg_112a,
            'ltcg_exemption': min(equity_ltcg_112a, exemption_limit),
            'taxable_ltcg_equity': round(taxable_ltcg_equity, 2),
            'ltcg_equity_tax': round(ltcg_equity_tax, 2),
            'other_ltcg': other_ltcg,
            'other_ltcg_tax': round(other_ltcg_tax, 2),
            'other_stcg_slab': other_stcg,
            'total_cg_special_tax': round(total_cg_special_tax, 2)
        }

    @staticmethod
    def calculate_presumptive_tax(
        gross_receipts: float,
        scheme: str = '44ada',  # '44ada' for professionals, '44ad' for business
        digital_turnover_pct: float = 100.0
    ) -> Dict[str, Any]:
        """
        Calculates presumptive taxation under Section 44ADA & 44AD.
        - Section 44ADA: For specified professionals (software, doctors, lawyers, designers, etc.)
          Limit: Up to ₹75 Lakhs (if digital >= 95%, else ₹50L). Presumptive profit: 50%.
        - Section 44AD: For small businesses. Limit: Up to ₹3 Crores (if digital >= 95%, else ₹2 Cr).
          Presumptive profit: 6% on digital turnover, 8% on non-digital turnover.
        """
        scheme = scheme.lower()
        if scheme == '44ada':
            max_limit = 75_00_000 if digital_turnover_pct >= 95.0 else 50_00_000
            eligible = gross_receipts <= max_limit
            presumptive_income = gross_receipts * 0.50
            return {
                'scheme': 'Section 44ADA (Professionals)',
                'gross_receipts': gross_receipts,
                'max_limit': max_limit,
                'is_eligible': eligible,
                'presumptive_profit_rate': '50%',
                'deemed_taxable_income': round(presumptive_income, 2),
                'expenses_allowed_without_audit': round(gross_receipts * 0.50, 2)
            }
        else:
            max_limit = 3_00_00_000 if digital_turnover_pct >= 95.0 else 2_00_00_000
            eligible = gross_receipts <= max_limit
            digital_amt = gross_receipts * (digital_turnover_pct / 100.0)
            cash_amt = gross_receipts - digital_amt
            presumptive_income = (digital_amt * 0.06) + (cash_amt * 0.08)
            effective_rate = (presumptive_income / gross_receipts * 100) if gross_receipts > 0 else 6.0
            return {
                'scheme': 'Section 44AD (Businesses)',
                'gross_receipts': gross_receipts,
                'max_limit': max_limit,
                'is_eligible': eligible,
                'presumptive_profit_rate': f"{effective_rate:.1f}%",
                'deemed_taxable_income': round(presumptive_income, 2),
                'expenses_allowed_without_audit': round(gross_receipts - presumptive_income, 2)
            }

    @classmethod
    def calculate_tax(
        cls,
        gross_income: float,
        regime: str = 'new',
        taxpayer_type: str = 'salaried',  # 'salaried', 'self_employed', 'senior', 'super_senior'
        age_category: str = 'general',    # 'general' (<60), 'senior' (60-80), 'super_senior' (80+)
        financial_year: str = '2024-25',  # '2024-25' or '2023-24'
        deductions: Dict[str, float] = None,
        capital_gains: Dict[str, float] = None
    ) -> Dict[str, Any]:
        """
        Comprehensive calculation for Income Tax with all statutory slabs, rebates,
        marginal relief, surcharge, and health & education cess.
        """
        regime = regime.lower()
        deductions = deductions or {}
        capital_gains = capital_gains or {}

        # 1. Standard Deduction
        std_deduction = 0.0
        if taxpayer_type == 'salaried':
            if regime == 'new':
                std_deduction = cls.STD_DEDUCTION_NEW_SALARIED if financial_year in ['2024-25', '2025-26'] else cls.STD_DEDUCTION_NEW_FY23
            else:
                std_deduction = cls.STD_DEDUCTION_OLD

        # Family Pension Deduction (Budget 2024: up to ₹25,000)
        family_pension = float(deductions.get('family_pension', 0))
        family_pension_ded = min(family_pension / 3.0, 25_000.0) if family_pension > 0 else 0.0

        # 2. Allowable Deductions according to regime
        total_deductions_claimed = 0.0
        deduction_breakdown = {}

        if regime == 'old':
            # Section 80C (Max 1,50,000)
            sec_80c = min(float(deductions.get('sec_80c', 0)), 150_000)
            # Section 80CCD(1B) (Additional NPS up to 50,000)
            sec_80ccd_1b = min(float(deductions.get('sec_80ccd_1b', 0)), 50_000)
            # Section 80CCD(2) (Employer NPS contribution: up to 14% of Basic + DA in Budget 2024)
            sec_80ccd_2 = float(deductions.get('sec_80ccd_2', 0))
            # Section 80D (Health Insurance: self/family up to 25k/50k, parents up to 25k/50k)
            sec_80d = float(deductions.get('sec_80d', 0))
            # Section 80E (Education loan interest - no upper limit)
            sec_80e = float(deductions.get('sec_80e', 0))
            # Section 80G (Donations)
            sec_80g = float(deductions.get('sec_80g', 0))
            # Section 80TTA / 80TTB (Savings interest up to 10k or 50k for seniors)
            sec_80tta_ttb = float(deductions.get('sec_80tta_ttb', 0))
            max_tta = 50_000 if age_category in ['senior', 'super_senior'] else 10_000
            sec_80tta_ttb = min(sec_80tta_ttb, max_tta)
            # Section 24(b) (Home loan interest for self-occupied up to 2,00,000)
            sec_24b = min(float(deductions.get('sec_24b', 0)), 200_000)
            # Professional Tax
            prof_tax = float(deductions.get('prof_tax', 0))
            # Other allowable exemptions (HRA, LTA, etc.)
            other_exemptions = float(deductions.get('other_exemptions', 0))

            deduction_breakdown = {
                'standard_deduction': std_deduction,
                'family_pension_ded': family_pension_ded,
                'sec_80c': sec_80c,
                'sec_80ccd_1b': sec_80ccd_1b,
                'sec_80ccd_2': sec_80ccd_2,
                'sec_80d': sec_80d,
                'sec_80e': sec_80e,
                'sec_80g': sec_80g,
                'sec_80tta_ttb': sec_80tta_ttb,
                'sec_24b': sec_24b,
                'prof_tax': prof_tax,
                'other_exemptions': other_exemptions,
            }
            total_deductions_claimed = sum(deduction_breakdown.values())
        else:
            # Under New Regime:
            # Only Standard Deduction, Section 80CCD(2) (Employer NPS up to 14%), and Family Pension are allowed!
            sec_80ccd_2 = float(deductions.get('sec_80ccd_2', 0))
            deduction_breakdown = {
                'standard_deduction': std_deduction,
                'family_pension_ded': family_pension_ded,
                'sec_80ccd_2': sec_80ccd_2
            }
            total_deductions_claimed = sum(deduction_breakdown.values())

        # Other STCG is added to normal slab taxable income
        other_stcg = float(capital_gains.get('other_stcg', 0))
        effective_gross = gross_income + other_stcg

        # Net Taxable Normal Income
        net_taxable_income = max(0.0, effective_gross - total_deductions_claimed)

        # 3. Slab Tax Calculation
        if regime == 'old':
            slab_tax, slab_breakdown = cls._calculate_old_regime_slab_tax(net_taxable_income, age_category)
        else:
            slab_tax, slab_breakdown = cls._calculate_new_regime_slab_tax(net_taxable_income, financial_year)

        # 4. Rebate under Section 87A & Marginal Relief
        rebate_87a = 0.0
        marginal_relief_87a = 0.0

        if regime == 'old':
            # Old regime: Rebate up to 12,500 if taxable income <= 5,00,000
            if net_taxable_income <= 500_000:
                rebate_87a = min(slab_tax, 12_500)
                slab_tax = max(0.0, slab_tax - rebate_87a)
        else:
            # New regime:
            # 1. Full rebate if taxable income <= 7,00,000 (tax becomes 0)
            if net_taxable_income <= 700_000:
                rebate_87a = slab_tax
                slab_tax = 0.0
            else:
                # 2. Marginal Relief under Section 87A:
                # When taxable income is slightly above 7,00,000,
                # the tax payable cannot exceed (Taxable Income - 7,00,000).
                excess_income = net_taxable_income - 700_000
                if slab_tax > excess_income:
                    marginal_relief_87a = slab_tax - excess_income
                    slab_tax = excess_income

        # 5. Capital Gains Special Rate Tax
        cg_details = cls.calculate_capital_gains_tax(
            equity_stcg_111a=float(capital_gains.get('equity_stcg_111a', 0)),
            equity_ltcg_112a=float(capital_gains.get('equity_ltcg_112a', 0)),
            other_stcg=other_stcg,
            other_ltcg=float(capital_gains.get('other_ltcg', 0))
        )
        special_rate_tax = cg_details['total_cg_special_tax']
        combined_tax_before_surcharge = slab_tax + special_rate_tax

        # 6. Surcharge Calculation & Surcharge Marginal Relief
        total_income_for_surcharge = net_taxable_income + float(capital_gains.get('equity_stcg_111a', 0)) + float(capital_gains.get('equity_ltcg_112a', 0)) + float(capital_gains.get('other_ltcg', 0))
        surcharge, surcharge_rate = cls._calculate_surcharge(combined_tax_before_surcharge, total_income_for_surcharge, regime)

        # 7. Health & Education Cess (4%)
        cess = round((combined_tax_before_surcharge + surcharge) * 0.04, 2)

        # Total Tax Liability
        total_tax = round(combined_tax_before_surcharge + surcharge + cess, 2)
        effective_tax_rate = round((total_tax / gross_income * 100) if gross_income > 0 else 0.0, 2)
        monthly_take_home = round((gross_income - total_tax) / 12, 2) if gross_income > 0 else 0.0

        return {
            'regime': regime,
            'financial_year': financial_year,
            'gross_income': round(gross_income, 2),
            'standard_deduction': round(std_deduction, 2),
            'total_deductions': round(total_deductions_claimed, 2),
            'deduction_breakdown': deduction_breakdown,
            'net_taxable_income': round(net_taxable_income, 2),
            'slab_tax_before_rebate': round(slab_tax + rebate_87a + marginal_relief_87a, 2),
            'rebate_87a': round(rebate_87a, 2),
            'marginal_relief_87a': round(marginal_relief_87a, 2),
            'slab_tax': round(slab_tax, 2),
            'slab_breakdown': slab_breakdown,
            'capital_gains_tax': round(special_rate_tax, 2),
            'capital_gains_breakdown': cg_details,
            'surcharge': round(surcharge, 2),
            'surcharge_rate': surcharge_rate,
            'cess': round(cess, 2),
            'total_tax': total_tax,
            'effective_tax_rate': effective_tax_rate,
            'annual_in_hand': round(gross_income - total_tax, 2),
            'monthly_take_home': monthly_take_home
        }

    @classmethod
    def _calculate_old_regime_slab_tax(cls, taxable_income: float, age_category: str) -> Tuple[float, List[Dict[str, Any]]]:
        """Old regime slab calculations depending on taxpayer age category."""
        breakdown = []
        tax = 0.0

        if age_category == 'super_senior':  # 80+ years
            basic_exemption = 500_000
            exemption_label = "Up to ₹5,00,000 (Super Senior Citizen)"
        elif age_category == 'senior':       # 60-80 years
            basic_exemption = 300_000
            exemption_label = "Up to ₹3,00,000 (Senior Citizen)"
        else:                               # General (<60 years)
            basic_exemption = 250_000
            exemption_label = "Up to ₹2,50,000 (General)"

        # Slab 1: Exemption
        slab1_taxable = min(taxable_income, basic_exemption)
        breakdown.append({'slab': exemption_label, 'rate': '0%', 'taxable': slab1_taxable, 'tax': 0.0})

        # Slab 2: Next tier up to 5,00,000 @ 5%
        if taxable_income > basic_exemption and basic_exemption < 500_000:
            slab2_taxable = min(taxable_income, 500_000) - basic_exemption
            slab2_tax = slab2_taxable * 0.05
            tax += slab2_tax
            breakdown.append({'slab': f"₹{basic_exemption:,.0f} to ₹5,00,000", 'rate': '5%', 'taxable': slab2_taxable, 'tax': round(slab2_tax, 2)})

        # Slab 3: ₹5,00,001 to ₹10,00,000 @ 20%
        if taxable_income > 500_000:
            slab3_taxable = min(taxable_income, 1_000_000) - 500_000
            slab3_tax = slab3_taxable * 0.20
            tax += slab3_tax
            breakdown.append({'slab': "₹5,00,001 to ₹10,00,000", 'rate': '20%', 'taxable': slab3_taxable, 'tax': round(slab3_tax, 2)})

        # Slab 4: Above ₹10,00,000 @ 30%
        if taxable_income > 1_000_000:
            slab4_taxable = taxable_income - 1_000_000
            slab4_tax = slab4_taxable * 0.30
            tax += slab4_tax
            breakdown.append({'slab': "Above ₹10,00,000", 'rate': '30%', 'taxable': slab4_taxable, 'tax': round(slab4_tax, 2)})

        return round(tax, 2), breakdown

    @classmethod
    def _calculate_new_regime_slab_tax(cls, taxable_income: float, financial_year: str) -> Tuple[float, List[Dict[str, Any]]]:
        """
        New regime slab calculations.
        Budget 2024 (FY 2024-25 / FY 2025-26):
        - Up to ₹3,00,000: Nil
        - ₹3,00,001 to ₹7,00,000: 5%
        - ₹7,00,001 to ₹10,00,000: 10%
        - ₹10,00,001 to ₹12,00,000: 15%
        - ₹12,00,001 to ₹15,00,000: 20%
        - Above ₹15,00,000: 30%
        """
        breakdown = []
        tax = 0.0

        if financial_year in ['2024-25', '2025-26']:
            slabs = [
                ("Up to ₹3,00,000", 0, 300_000, 0.00),
                ("₹3,00,001 to ₹7,00,000", 300_000, 700_000, 0.05),
                ("₹7,00,001 to ₹10,00,000", 700_000, 1_000_000, 0.10),
                ("₹10,00,001 to ₹12,00,000", 1_000_000, 1_200_000, 0.15),
                ("₹12,00,001 to ₹15,00,000", 1_200_000, 1_500_000, 0.20),
                ("Above ₹15,00,000", 1_500_000, float('inf'), 0.30)
            ]
        else:
            # FY 2023-24
            slabs = [
                ("Up to ₹3,00,000", 0, 300_000, 0.00),
                ("₹3,00,001 to ₹6,00,000", 300_000, 600_000, 0.05),
                ("₹6,00,001 to ₹9,00,000", 600_000, 900_000, 0.10),
                ("₹9,00,001 to ₹12,00,000", 900_000, 1_200_000, 0.15),
                ("₹12,00,001 to ₹15,00,000", 1_200_000, 1_500_000, 0.20),
                ("Above ₹15,00,000", 1_500_000, float('inf'), 0.30)
            ]

        for label, lower, upper, rate in slabs:
            if taxable_income > lower:
                taxable_in_slab = min(taxable_income, upper) - lower
                slab_tax = taxable_in_slab * rate
                tax += slab_tax
                breakdown.append({
                    'slab': label,
                    'rate': f"{int(rate * 100)}%",
                    'taxable': taxable_in_slab,
                    'tax': round(slab_tax, 2)
                })
            else:
                breakdown.append({
                    'slab': label,
                    'rate': f"{int(rate * 100)}%",
                    'taxable': 0.0,
                    'tax': 0.0
                })

        return round(tax, 2), breakdown

    @classmethod
    def _calculate_surcharge(cls, slab_tax: float, taxable_income: float, regime: str) -> Tuple[float, str]:
        """Calculates statutory surcharge based on net taxable income."""
        surcharge = 0.0
        rate_str = "0%"

        if taxable_income > 50_000_000:  # > 5 Crore
            # In New Regime, surcharge is capped at 25% (Budget 2023 onwards)
            if regime == 'new':
                surcharge = slab_tax * 0.25
                rate_str = "25%"
            else:
                surcharge = slab_tax * 0.37
                rate_str = "37%"
        elif taxable_income > 20_000_000:  # 2 Crore to 5 Crore
            surcharge = slab_tax * 0.25
            rate_str = "25%"
        elif taxable_income > 10_000_000:  # 1 Crore to 2 Crore
            surcharge = slab_tax * 0.15
            rate_str = "15%"
        elif taxable_income > 5_000_000:   # 50 Lakh to 1 Crore
            surcharge = slab_tax * 0.10
            rate_str = "10%"

        return round(surcharge, 2), rate_str

    @classmethod
    def compare_regimes(
        cls,
        gross_income: float,
        taxpayer_type: str = 'salaried',
        age_category: str = 'general',
        financial_year: str = '2024-25',
        deductions: Dict[str, float] = None,
        capital_gains: Dict[str, float] = None
    ) -> Dict[str, Any]:
        """
        Runs complete computation for both Old and New regimes, compares results,
        calculates break-even deduction required, and provides actionable advice.
        """
        old_res = cls.calculate_tax(
            gross_income=gross_income,
            regime='old',
            taxpayer_type=taxpayer_type,
            age_category=age_category,
            financial_year=financial_year,
            deductions=deductions,
            capital_gains=capital_gains
        )

        new_res = cls.calculate_tax(
            gross_income=gross_income,
            regime='new',
            taxpayer_type=taxpayer_type,
            age_category=age_category,
            financial_year=financial_year,
            deductions=deductions,
            capital_gains=capital_gains
        )

        old_tax = old_res['total_tax']
        new_tax = new_res['total_tax']
        difference = abs(old_tax - new_tax)

        if new_tax < old_tax:
            recommended = 'New Tax Regime'
            winner_text = f"New Regime saves you ₹{difference:,.2f}"
            savings = difference
        elif old_tax < new_tax:
            recommended = 'Old Tax Regime'
            winner_text = f"Old Regime saves you ₹{difference:,.2f}"
            savings = difference
        else:
            recommended = 'Both are Equal'
            winner_text = "Both regimes yield equal tax"
            savings = 0.0

        # Calculate Break-Even Deductions
        break_even_deductions = cls._find_break_even_deduction(
            gross_income=gross_income,
            target_tax=new_tax,
            taxpayer_type=taxpayer_type,
            age_category=age_category,
            financial_year=financial_year
        )

        # Smart Optimization Tips
        advice_list = cls._generate_tax_advice(
            gross_income=gross_income,
            old_res=old_res,
            new_res=new_res,
            deductions=deductions or {},
            break_even_deductions=break_even_deductions
        )

        return {
            'gross_income': gross_income,
            'old_regime': old_res,
            'new_regime': new_res,
            'recommended_regime': recommended,
            'winner_text': winner_text,
            'tax_savings': round(savings, 2),
            'break_even_deductions': round(break_even_deductions, 2),
            'advice': advice_list
        }

    @classmethod
    def _find_break_even_deduction(
        cls,
        gross_income: float,
        target_tax: float,
        taxpayer_type: str,
        age_category: str,
        financial_year: str
    ) -> float:
        """Binary search to find exact total deductions required under Old Regime to match New Regime tax."""
        if gross_income <= 775_000 and target_tax == 0.0:
            return max(0.0, gross_income - 500_000)

        low = 0.0
        high = gross_income
        best_ded = gross_income

        for _ in range(30):
            mid = (low + high) / 2
            test_res = cls.calculate_tax(
                gross_income=gross_income,
                regime='old',
                taxpayer_type=taxpayer_type,
                age_category=age_category,
                financial_year=financial_year,
                deductions={'sec_80c': mid}
            )
            if test_res['total_tax'] <= target_tax:
                best_ded = mid
                high = mid
            else:
                low = mid

        return round(best_ded, 2)

    @classmethod
    def _generate_tax_advice(
        cls,
        gross_income: float,
        old_res: Dict[str, Any],
        new_res: Dict[str, Any],
        deductions: Dict[str, float],
        break_even_deductions: float
    ) -> List[str]:
        """Generates smart, actionable tax saving recommendations."""
        advice = []
        old_tax = old_res['total_tax']
        new_tax = new_res['total_tax']

        if new_tax < old_tax:
            diff = old_tax - new_tax
            current_claimed = old_res['total_deductions']
            needed_more = max(0.0, break_even_deductions - current_claimed)
            advice.append(f"💡 The **New Tax Regime** is currently more beneficial for you, saving **₹{diff:,.2f}** in tax!")
            if needed_more > 0:
                advice.append(f"🎯 To make Old Regime better than New Regime, you need to claim at least **₹{needed_more:,.2f}** more in deductions (total ₹{break_even_deductions:,.2f}).")
            else:
                advice.append("🎯 Even with full deductions, New Regime remains more attractive due to wider slabs and lower rates.")
        elif old_tax < new_tax:
            diff = new_tax - old_tax
            advice.append(f"🏆 The **Old Tax Regime** is your winning choice! You are saving **₹{diff:,.2f}** thanks to your deductions.")
        else:
            advice.append("⚖️ Both tax regimes produce an identical tax bill. You may choose either regime.")

        # Section 80C check
        claimed_80c = deductions.get('sec_80c', 0)
        if claimed_80c < 150_000:
            headroom = 150_000 - claimed_80c
            advice.append(f"📈 **Section 80C Headroom**: You can invest **₹{headroom:,.2f}** more in ELSS/PPF/EPF to maximize your 80C deduction.")

        # Section 80CCD(1B) NPS check
        claimed_nps = deductions.get('sec_80ccd_1b', 0)
        if claimed_nps < 50_000:
            headroom_nps = 50_000 - claimed_nps
            advice.append(f"🛡️ **NPS Tier 1 [80CCD(1B)]**: Invest up to **₹{headroom_nps:,.2f}** in NPS for exclusive tax deduction beyond 80C.")

        # Section 80CCD(2) Employer NPS
        advice.append("🏢 **Employer NPS [80CCD(2)]**: Up to **14% of Basic salary** contributed by your employer (Govt or Private) is tax-exempt in **BOTH** regimes!")

        # Health Insurance check
        claimed_80d = deductions.get('sec_80d', 0)
        if claimed_80d == 0:
            advice.append("🏥 **Section 80D Health Insurance**: Consider health insurance policies for yourself and parents (deductions up to ₹25k - ₹1 Lakh).")

        return advice


class FinancialCalculators:
    """Suite of exciting wealth and investment planning calculators."""

    @staticmethod
    def calculate_sip(monthly_investment: float, expected_annual_rate: float, tenure_years: int) -> Dict[str, Any]:
        """
        Systematic Investment Plan (SIP) Calculator.
        Formula: M = P * ((1 + i)^n - 1) / i * (1 + i)
        """
        monthly_rate = (expected_annual_rate / 100) / 12
        total_months = tenure_years * 12
        total_invested = monthly_investment * total_months

        if monthly_rate > 0:
            future_value = monthly_investment * (((1 + monthly_rate) ** total_months - 1) / monthly_rate) * (1 + monthly_rate)
        else:
            future_value = total_invested

        wealth_gained = future_value - total_invested

        # Yearly growth schedule
        schedule = []
        for year in range(1, tenure_years + 1):
            n = year * 12
            inv = monthly_investment * n
            val = monthly_investment * (((1 + monthly_rate) ** n - 1) / monthly_rate) * (1 + monthly_rate) if monthly_rate > 0 else inv
            schedule.append({
                'year': year,
                'invested': round(inv, 2),
                'future_value': round(val, 2),
                'wealth_gained': round(val - inv, 2)
            })

        return {
            'monthly_investment': monthly_investment,
            'expected_annual_rate': expected_annual_rate,
            'tenure_years': tenure_years,
            'total_invested': round(total_invested, 2),
            'wealth_gained': round(wealth_gained, 2),
            'future_value': round(future_value, 2),
            'wealth_multiplier': round(future_value / total_invested, 2) if total_invested > 0 else 1.0,
            'schedule': schedule
        }

    @staticmethod
    def calculate_lumpsum(principal: float, expected_annual_rate: float, tenure_years: int) -> Dict[str, Any]:
        """Lump-sum Mutual Fund / Investment growth calculator."""
        rate = expected_annual_rate / 100.0
        future_value = principal * ((1 + rate) ** tenure_years)
        wealth_gained = future_value - principal
        return {
            'principal': principal,
            'expected_annual_rate': expected_annual_rate,
            'tenure_years': tenure_years,
            'wealth_gained': round(wealth_gained, 2),
            'future_value': round(future_value, 2),
            'multiplier': round(future_value / principal, 2) if principal > 0 else 1.0
        }

    @staticmethod
    def calculate_ppf(annual_deposit: float, interest_rate: float = 7.1, tenure_years: int = 15) -> Dict[str, Any]:
        """
        Public Provident Fund (PPF) statutory calculator.
        Compounded annually. Tax status: Exempt-Exempt-Exempt (EEE).
        """
        annual_deposit = min(annual_deposit, 150_000)
        balance = 0.0
        total_invested = 0.0
        schedule = []

        for yr in range(1, tenure_years + 1):
            total_invested += annual_deposit
            interest = (balance + annual_deposit) * (interest_rate / 100)
            balance = balance + annual_deposit + interest
            schedule.append({
                'year': yr,
                'deposit': annual_deposit,
                'interest': round(interest, 2),
                'closing_balance': round(balance, 2)
            })

        return {
            'annual_deposit': annual_deposit,
            'interest_rate': interest_rate,
            'tenure_years': tenure_years,
            'total_invested': round(total_invested, 2),
            'total_interest': round(balance - total_invested, 2),
            'maturity_amount': round(balance, 2),
            'schedule': schedule
        }

    @staticmethod
    def calculate_nps(monthly_contribution: float, current_age: int, retirement_age: int = 60,
                      expected_return: float = 10.0, annuity_percent: float = 40.0,
                      annuity_return_rate: float = 6.0) -> Dict[str, Any]:
        """
        National Pension System (NPS) Retirement Corpus & Pension Calculator.
        At retirement: minimum 40% must be used to purchase an annuity, 60% can be withdrawn tax-free.
        """
        years_to_grow = max(1, retirement_age - current_age)
        months = years_to_grow * 12
        monthly_rate = (expected_return / 100) / 12

        total_invested = monthly_contribution * months
        if monthly_rate > 0:
            total_corpus = monthly_contribution * (((1 + monthly_rate) ** months - 1) / monthly_rate) * (1 + monthly_rate)
        else:
            total_corpus = total_invested

        annuity_ratio = min(max(annuity_percent, 40.0), 100.0) / 100.0
        annuity_corpus = total_corpus * annuity_ratio
        lump_sum_corpus = total_corpus * (1 - annuity_ratio)

        # Monthly pension from annuity
        monthly_pension = (annuity_corpus * (annuity_return_rate / 100)) / 12

        return {
            'current_age': current_age,
            'retirement_age': retirement_age,
            'investment_years': years_to_grow,
            'monthly_contribution': monthly_contribution,
            'total_invested': round(total_invested, 2),
            'total_corpus': round(total_corpus, 2),
            'lump_sum_tax_free': round(lump_sum_corpus, 2),
            'annuity_corpus': round(annuity_corpus, 2),
            'estimated_monthly_pension': round(monthly_pension, 2)
        }

    @staticmethod
    def calculate_loan_emi(principal: float, annual_interest_rate: float, tenure_years: int) -> Dict[str, Any]:
        """
        Equated Monthly Installment (EMI) loan calculator.
        Formula: E = P * r * (1+r)^n / ((1+r)^n - 1)
        """
        monthly_rate = (annual_interest_rate / 100) / 12
        n = tenure_years * 12

        if monthly_rate > 0:
            emi = principal * monthly_rate * ((1 + monthly_rate) ** n) / (((1 + monthly_rate) ** n) - 1)
        else:
            emi = principal / n if n > 0 else 0.0

        total_payment = emi * n
        total_interest = total_payment - principal

        return {
            'principal': principal,
            'annual_interest_rate': annual_interest_rate,
            'tenure_years': tenure_years,
            'monthly_emi': round(emi, 2),
            'total_payment': round(total_payment, 2),
            'total_interest': round(total_interest, 2),
            'interest_percentage': round((total_interest / total_payment * 100) if total_payment > 0 else 0, 1)
        }

    @staticmethod
    def analyze_ctc(ctc_annual: float) -> Dict[str, Any]:
        """
        Standard Indian Corporate CTC to In-Hand Take-Home Salary breakdown.
        - Basic: 40% of CTC
        - HRA: 50% of Basic (20% of CTC)
        - Employer PF: 12% of Basic
        - Employee PF: 12% of Basic
        - Gratuity: 4.81% of Basic (approx 15/26 of monthly basic per year)
        - Professional Tax: ₹2,400 per year (₹200/month)
        - Special Allowance: Remainder of CTC
        """
        basic = round(ctc_annual * 0.40, 2)
        hra = round(basic * 0.50, 2)
        pf_employee = round(basic * 0.12, 2)
        pf_employer = round(basic * 0.12, 2)
        gratuity = round(basic * (15 / 26) / 12 * 12, 2)
        prof_tax = 2400.0

        special_allowance = max(0.0, ctc_annual - (basic + hra + pf_employer + gratuity))
        gross_salary = basic + hra + special_allowance
        take_home_pre_tax = gross_salary - pf_employee - prof_tax

        return {
            'ctc_annual': ctc_annual,
            'basic_salary': basic,
            'hra': hra,
            'special_allowance': round(special_allowance, 2),
            'gross_salary': round(gross_salary, 2),
            'pf_employee': pf_employee,
            'pf_employer': pf_employer,
            'gratuity': gratuity,
            'professional_tax': prof_tax,
            'take_home_pre_tax_annual': round(take_home_pre_tax, 2),
            'take_home_pre_tax_monthly': round(take_home_pre_tax / 12, 2)
        }


class LegalTaxSavingEngine:
    """
    Expert engine for 100% legal tax planning, exemptions, and deductions
    under the Income Tax Act, 1961 & Union Budget 2024 (Finance Act 2024).
    """

    @classmethod
    def get_marginal_tax_rate(cls, gross_income: float) -> float:
        """Determines approximate marginal tax rate (+ 4% cess) for estimating tax savings."""
        if gross_income > 1_500_000:
            return 0.312  # 30% + 4% cess
        elif gross_income > 1_200_000:
            return 0.208  # 20% + 4% cess
        elif gross_income > 1_000_000:
            return 0.156  # 15% + 4% cess
        elif gross_income > 700_000:
            return 0.104  # 10% + 4% cess
        elif gross_income > 300_000:
            return 0.052  # 5% + 4% cess
        return 0.0

    @classmethod
    def get_strategies(cls, gross_income: float = 1_500_000.0, is_salaried: bool = True) -> List[Dict[str, Any]]:
        """Returns 10 comprehensive, mathematically grounded legal tax saving strategies."""
        rate = cls.get_marginal_tax_rate(gross_income)
        if rate == 0.0:
            rate = 0.208  # Default baseline for planning

        basic_est = gross_income * 0.40 if is_salaried else 0.0

        # 1. Section 80CCD(2) Corporate NPS (14% of Basic)
        nps_corp_contrib = round(basic_est * 0.14, 2) if is_salaried else 0.0
        nps_corp_savings = round(nps_corp_contrib * rate, 2) if nps_corp_contrib > 0 else round(84_000 * rate, 2)

        # 2. Rent to Parents (Section 10(13A))
        rent_amount = 300_000.0 if is_salaried else 240_000.0
        hra_parent_savings = round(rent_amount * rate, 2)

        # 3. Tax-Free Salary Reimbursements (Rule 3)
        perk_amount = 62_400.0 if is_salaried else 0.0
        perk_savings = round(perk_amount * rate, 2) if perk_amount > 0 else round(50_000 * rate, 2)

        # 4. Section 80CCD(1B) Dedicated Self NPS (Tier 1)
        nps_self_savings = round(50_000.0 * rate, 2)

        # 5. Section 80D Health Insurance (Self + Senior Parents)
        health_savings = round(75_000.0 * rate, 2)

        # 6. Joint Home Loan with Spouse (Section 24b)
        joint_home_savings = round(200_000.0 * rate, 2)

        # 7. Annual Equity LTCG Harvesting (Section 112A)
        ltcg_harvest_savings = round(125_000.0 * 0.125 * 1.04, 2)  # ₹16,250

        # 8. Tax-Loss Harvesting Before March 31
        tax_loss_savings = round(50_000.0 * 0.20 * 1.04, 2)  # ₹10,400

        # 9. Hindu Undivided Family (HUF) Entity
        huf_savings = round(250_000.0 * 0.208, 2)  # ₹52,000

        # 10. Section 44ADA Presumptive Tax for Consultants
        sec_44ada_savings = round(gross_income * 0.50 * rate, 2) if not is_salaried else round(600_000.0 * 0.50 * rate, 2)

        return [
            {
                'id': 'sec_80ccd_2',
                'title': '🏢 Section 80CCD(2) Employer NPS Restructuring (14% of Basic)',
                'section': 'Section 80CCD(2) of Income Tax Act, 1961',
                'regime': 'BOTH New & Old Regimes (Finance Act 2024)',
                'max_limit': f"14% of Basic Salary (approx ₹{nps_corp_contrib:,.0f} for your salary)",
                'potential_savings': nps_corp_savings,
                'how_it_works': 'Ask your employer to restructure up to 14% of your Basic salary directly into your Tier-1 NPS. Under Budget 2024, this is 100% tax-free in both New & Old Regimes and deducted pre-tax!',
                'checklist': [
                    'Contact HR / Payroll to enroll into Corporate NPS model',
                    'Open or link your active NPS PRAN (Permanent Retirement Account Number)',
                    'Ensure total employer contribution does not exceed 14% of (Basic + DA)'
                ],
                'legal_backing': 'Income Tax Act Sec 80CCD(2) amended by Finance Act 2024.'
            },
            {
                'id': 'hra_parents',
                'title': '🏠 Legal HRA Rent Payment to Parents (Section 10(13A))',
                'section': 'Section 10(13A) & Rule 2A',
                'regime': 'Old Tax Regime',
                'max_limit': 'Actual Rent Paid minus 10% of Basic salary',
                'potential_savings': hra_parent_savings,
                'how_it_works': 'If residing in property owned by your parents, pay them rent via monthly bank transfers and claim legitimate HRA exemption. Parents claim 30% statutory repair deduction (Sec 24a) and benefit from senior citizen lower slabs.',
                'checklist': [
                    'Parents must be legal title owners of the property (not co-owned by you)',
                    'Execute a registered or notarized Rental Agreement with parents',
                    'Transfer rent via Bank Transfer / UPI every month (maintain bank trail)',
                    'Obtain monthly rent receipts with parent\'s PAN if annual rent > ₹1,00,000',
                    'Parents must declare rental income in their respective ITR'
                ],
                'legal_backing': 'Upheld by ITAT rulings (Bajrang Prasad Ramdharani vs ACIT, Meena Vaswani vs ITO).'
            },
            {
                'id': 'tax_free_perks',
                'title': '💳 Tax-Free Salary Reimbursements & Food Vouchers (Rule 3)',
                'section': 'Section 10(14) & Rule 3 of IT Rules',
                'regime': 'Old Tax Regime & Non-perquisite Allowances in New',
                'max_limit': 'Up to ₹60,000 – ₹80,000 per year',
                'potential_savings': perk_savings,
                'how_it_works': 'Convert taxable special allowance into non-taxable allowances: Meal Vouchers (₹50/meal * 2 * 220 days = ₹22,000 - ₹26,400), Official Broadband/Mobile (₹18,000 - ₹30,000), and Professional Books/Subscriptions (₹12,000).',
                'checklist': [
                    'Opt into your employer’s Flexi-Benefit Basket (FBB) structure',
                    'Submit actual postpaid broadband and mobile phone bills',
                    'Submit invoices for technical books & professional development subscriptions'
                ],
                'legal_backing': 'Rule 3(7)(iii) for meal vouchers; Rule 3(7)(ix) for official telecommunication expenses.'
            },
            {
                'id': 'sec_80ccd_1b',
                'title': '🛡️ Section 80CCD(1B) Dedicated Self NPS (Tier 1)',
                'section': 'Section 80CCD(1B)',
                'regime': 'Old Tax Regime',
                'max_limit': '₹50,000 per financial year',
                'potential_savings': nps_self_savings,
                'how_it_works': 'Invest ₹50,000 directly into NPS Tier 1. This deduction is strictly over and above the Section 80C ₹1.5 Lakh limit, instantly slashing up to ₹15,600 in tax for 30% slab earners.',
                'checklist': [
                    'Deposit ₹50,000 into NPS Tier-1 before March 31',
                    'Download NPS Statement of Transaction (SOT) from CRA (Protean / KFintech)',
                    'Claim under Section 80CCD(1B) during ITR filing'
                ],
                'legal_backing': 'Section 80CCD(1B) introduced via Finance Act 2015.'
            },
            {
                'id': 'sec_80d_health',
                'title': '🏥 Section 80D Health Insurance for Family & Senior Parents',
                'section': 'Section 80D of Income Tax Act',
                'regime': 'Old Tax Regime',
                'max_limit': 'Up to ₹75,000 (₹25k self + ₹50k senior parents) + ₹5k health checkup',
                'potential_savings': health_savings,
                'how_it_works': 'Claim up to ₹25,000 health insurance premium for yourself/family, plus an extra ₹50,000 if paying for senior citizen parents (age 60+). Also includes ₹5,000 for preventive health checkups.',
                'checklist': [
                    'Pay medical insurance premiums via digital / banking modes (cash is not deductible)',
                    'Obtain Section 80D tax certificate from the health insurance company',
                    'Claim ₹5,000 preventive health checkup bills (can be paid in cash)'
                ],
                'legal_backing': 'Section 80D of Income Tax Act, 1961.'
            },
            {
                'id': 'joint_home_loan',
                'title': '🏡 Joint Home Loan Doubling Strategy (Section 24(b) & 80C)',
                'section': 'Section 24(b) & Section 80C',
                'regime': 'Old Tax Regime',
                'max_limit': 'Double deduction: ₹4,00,000 interest + ₹3,00,000 principal',
                'potential_savings': joint_home_savings,
                'how_it_works': 'Purchase a residential property jointly with your working spouse. If both are co-borrowers and co-owners servicing the EMI, BOTH can independently claim up to ₹2,00,000 interest under Section 24(b) (total ₹4 Lakhs!) and ₹1.5 Lakhs each in principal under 80C (total ₹3 Lakhs!).',
                'checklist': [
                    'Both partners must be co-owners in property registration deed',
                    'Both partners must be co-applicants in the bank home loan agreement',
                    'Repay EMIs from a joint bank account or proportionally from respective individual accounts'
                ],
                'legal_backing': 'Section 24(b) & Section 26 (Property owned by co-owners).'
            },
            {
                'id': 'ltcg_harvesting',
                'title': '📈 Annual Equity LTCG Tax-Free Harvesting (Section 112A)',
                'section': 'Section 112A (Budget 2024 Revision)',
                'regime': 'Capital Gains (Both Regimes)',
                'max_limit': '₹1,25,000 exemption every financial year',
                'potential_savings': ltcg_harvest_savings,
                'how_it_works': 'Under Budget 2024, LTCG on listed equities/mutual funds up to ₹1,25,000 per financial year is 100% tax-free. Sell gains-bearing shares/mutual funds before March 31 to realize up to ₹1.25L profit with zero tax, and immediately repurchase the next day to reset your cost basis higher!',
                'checklist': [
                    'Review portfolio long-term holdings (>1 yr for equities)',
                    'Realize capital gains up to ₹1,25,000 before March 31',
                    'Re-invest proceeds to reset purchase acquisition price higher for future years'
                ],
                'legal_backing': 'Section 112A exemption raised to ₹1.25 Lakhs by Finance Act 2024.'
            },
            {
                'id': 'tax_loss_harvesting',
                'title': '📉 Tax-Loss Harvesting Before March 31 (Section 70 & 71)',
                'section': 'Section 70 & 71 (Set-off & Carry Forward of Losses)',
                'regime': 'Capital Gains (Both Regimes)',
                'max_limit': '100% of realized capital gains',
                'potential_savings': tax_loss_savings,
                'how_it_works': 'Sell underperforming or loss-making stocks/mutual funds before March 31 to book capital losses. Short-term capital losses can offset BOTH short-term and long-term capital gains, wiping out your tax liability legally. Unadjusted losses can be carried forward for 8 consecutive financial years!',
                'checklist': [
                    'Identify loss-making stocks / mutual funds in demat account',
                    'Execute sell orders before March 31 to book losses',
                    'File ITR before July 31 due date to enable 8-year loss carry-forward'
                ],
                'legal_backing': 'Sections 70, 71, and 74 of Income Tax Act, 1961.'
            },
            {
                'id': 'huf_entity',
                'title': '👑 Creation of Hindu Undivided Family (HUF) Entity',
                'section': 'Section 2(31) - Person includes HUF',
                'regime': 'Both Regimes (Separate Entity)',
                'max_limit': 'Separate Basic Exemption (₹2.5L / ₹3L) + ₹1.5L 80C',
                'potential_savings': huf_savings,
                'how_it_works': 'Any married Hindu, Jain, Sikh, or Buddhist individual can form an HUF. An HUF gets its own separate PAN card and is assessed as a distinct taxpayer. You can divert ancestral assets, gifts from relatives, and investment portfolios to the HUF to avail an entire second set of tax slabs and exemptions!',
                'checklist': [
                    'Draft and execute an HUF Deed on stamp paper with family members (coparceners)',
                    'Apply for a separate HUF PAN Card with NSDL / UTIITSL',
                    'Open an HUF bank account and deposit initial family corpus',
                    'File independent ITR for the HUF annually'
                ],
                'legal_backing': 'Recognized under Section 2(31)(ii) of Income Tax Act, 1961.'
            },
            {
                'id': 'sec_44ada',
                'title': '💻 Section 44ADA Presumptive Tax for Consultants & Freelancers',
                'section': 'Section 44ADA of Income Tax Act',
                'regime': 'Both Regimes (Freelancers/Professionals)',
                'max_limit': 'Gross Receipts up to ₹75 Lakhs (with <=5% cash)',
                'potential_savings': sec_44ada_savings,
                'how_it_works': 'If you work as an independent software engineer, designer, doctor, architect, or consultant, declare only 50% of your gross receipts as taxable income under Section 44ADA. The remaining 50% is legally deemed business expense with ZERO requirement to maintain accounting registers or get an audit!',
                'checklist': [
                    'Ensure professional field is covered under Sec 44AA(1) (Engineering, IT, Medicine, Law, etc.)',
                    'Ensure cash receipts do not exceed 5% of total gross receipts',
                    'File ITR-4 (Sugam) declaring 50% or higher deemed profit'
                ],
                'legal_backing': 'Section 44ADA enacted via Finance Act 2016, limit enhanced to ₹75L by Finance Act 2023.'
            }
        ]

    @classmethod
    def calculate_total_legal_savings(cls, gross_income: float, selected_ids: List[str], is_salaried: bool = True) -> Dict[str, Any]:
        """Calculates total potential tax saved from a list of selected legal strategies."""
        all_strategies = cls.get_strategies(gross_income, is_salaried)
        selected_strategies = [s for s in all_strategies if s['id'] in selected_ids]
        total_savings = sum(s['potential_savings'] for s in selected_strategies)

        return {
            'gross_income': gross_income,
            'selected_count': len(selected_strategies),
            'total_strategies': len(all_strategies),
            'total_savings': round(total_savings, 2),
            'monthly_savings': round(total_savings / 12, 2),
            'selected_strategies': selected_strategies
        }

