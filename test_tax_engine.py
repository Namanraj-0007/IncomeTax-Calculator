import unittest
from tax_engine import TaxEngine, FinancialCalculators, LegalTaxSavingEngine


class TestTaxEngine(unittest.TestCase):

    def test_new_regime_rebate_7_lakh(self):
        """Under FY 2024-25 New Regime, non-salaried income of 7 Lakh has 0 tax due to 87A rebate."""
        res = TaxEngine.calculate_tax(
            gross_income=700_000,
            regime='new',
            taxpayer_type='self_employed',
            financial_year='2024-25'
        )
        self.assertEqual(res['total_tax'], 0.0)
        self.assertEqual(res['net_taxable_income'], 700_000)

    def test_new_regime_salaried_7_75_lakh(self):
        """Salaried individual with 7.75 Lakh gross has 75k std deduction => 7L taxable => 0 tax."""
        res = TaxEngine.calculate_tax(
            gross_income=775_000,
            regime='new',
            taxpayer_type='salaried',
            financial_year='2024-25'
        )
        self.assertEqual(res['standard_deduction'], 75_000)
        self.assertEqual(res['net_taxable_income'], 700_000)
        self.assertEqual(res['total_tax'], 0.0)

    def test_new_regime_marginal_relief_87a(self):
        """Marginal relief under 87A caps tax at excess income over 7L."""
        res = TaxEngine.calculate_tax(
            gross_income=705_000,
            regime='new',
            taxpayer_type='self_employed',
            financial_year='2024-25'
        )
        self.assertEqual(res['net_taxable_income'], 705_000)
        self.assertEqual(res['slab_tax'], 5_000.0)
        self.assertEqual(res['cess'], 200.0)
        self.assertEqual(res['total_tax'], 5_200.0)

    def test_old_regime_rebate_5_lakh(self):
        """Under Old Regime, taxable income <= 5L has 0 tax due to 87A rebate."""
        res = TaxEngine.calculate_tax(
            gross_income=500_000,
            regime='old',
            taxpayer_type='self_employed',
            age_category='general'
        )
        self.assertEqual(res['total_tax'], 0.0)

    def test_budget_2024_capital_gains(self):
        """Budget 2024: Equity STCG is 20%, Equity LTCG is 12.5% over 1.25L exemption."""
        cg = TaxEngine.calculate_capital_gains_tax(
            equity_stcg_111a=100_000,   # 20% = 20,000
            equity_ltcg_112a=225_000    # 225,000 - 125,000 = 100,000 * 12.5% = 12,500
        )
        self.assertEqual(cg['stcg_equity_tax'], 20_000.0)
        self.assertEqual(cg['taxable_ltcg_equity'], 100_000.0)
        self.assertEqual(cg['ltcg_equity_tax'], 12_500.0)
        self.assertEqual(cg['total_cg_special_tax'], 32_500.0)

    def test_presumptive_taxation_44ada_and_44ad(self):
        """Presumptive taxation: 44ADA for professionals is 50%; 44AD for business is 6% digital."""
        prof = TaxEngine.calculate_presumptive_tax(3_000_000, scheme='44ada')
        self.assertEqual(prof['deemed_taxable_income'], 1_500_000)
        self.assertTrue(prof['is_eligible'])

        biz = TaxEngine.calculate_presumptive_tax(5_000_000, scheme='44ad', digital_turnover_pct=100.0)
        self.assertEqual(biz['deemed_taxable_income'], 300_000)
        self.assertTrue(biz['is_eligible'])

    def test_hra_exemption(self):
        """Test HRA exemption 3 rules."""
        hra = TaxEngine.calculate_hra_exemption(
            basic_salary=600_000,
            da=0,
            hra_received=240_000,
            rent_paid=240_000,
            is_metro=True
        )
        self.assertEqual(hra['exempt_hra'], 180_000.0)
        self.assertEqual(hra['taxable_hra'], 60_000.0)

    def test_compare_regimes(self):
        """Compare regimes returns valid comparison, winner, and advice."""
        comp = TaxEngine.compare_regimes(
            gross_income=1_500_000,
            taxpayer_type='salaried',
            financial_year='2024-25',
            deductions={'sec_80c': 150_000, 'sec_80d': 25_000}
        )
        self.assertIn('recommended_regime', comp)
        self.assertIn('tax_savings', comp)
        self.assertIn('advice', comp)
        self.assertGreater(len(comp['advice']), 0)

    def test_legal_tax_saving_strategies(self):
        """LegalTaxSavingEngine returns 10 strategies with realistic potential savings."""
        strategies = LegalTaxSavingEngine.get_strategies(1_500_000, is_salaried=True)
        self.assertEqual(len(strategies), 10)
        strat_ids = [s['id'] for s in strategies]
        self.assertIn('sec_80ccd_2', strat_ids)
        self.assertIn('hra_parents', strat_ids)
        self.assertIn('ltcg_harvesting', strat_ids)
        self.assertIn('huf_entity', strat_ids)

        # Check total calculation
        calc = LegalTaxSavingEngine.calculate_total_legal_savings(1_500_000, ['sec_80ccd_2', 'hra_parents'])
        self.assertEqual(calc['selected_count'], 2)
        self.assertGreater(calc['total_savings'], 0.0)


if __name__ == '__main__':
    unittest.main()
