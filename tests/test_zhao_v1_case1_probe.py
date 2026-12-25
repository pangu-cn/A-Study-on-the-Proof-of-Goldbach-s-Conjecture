"""Regression checks for the finite Case 1 arithmetic of Zhao v1."""

import unittest
from decimal import Decimal
from fractions import Fraction

from experiments.zhao_v1_case1_probe import (
    DELTA_RATIONAL,
    CUTOFF_RATIONAL,
    corrected_c1,
    h,
    printed_c1,
    values,
)


class ZhaoV1Case1ProbeTests(unittest.TestCase):
    def test_h_at_the_switching_point(self):
        data = values()
        self.assertEqual(DELTA_RATIONAL, Fraction(291, 1000))
        self.assertEqual(CUTOFF_RATIONAL, Fraction(77, 25))
        self.assertGreater(data["h_star"], Decimal(1))
        self.assertGreater(data["h_star"], Decimal("0.951"))
        self.assertGreater(data["h_star_minus_0951"], Decimal("0.061"))

    def test_h_greater_than_one_interval(self):
        data = values()
        self.assertLess(h(Decimal("0.044")), Decimal(1))
        self.assertGreater(h(Decimal("0.046")), Decimal(1))
        self.assertLess(h(Decimal("0.049")), Decimal(1))
        self.assertLess(data["root_h1_lower"], data["root_h1_upper"])
        self.assertLess(
            abs(h(data["root_h1_lower"]) - Decimal(1)), Decimal("1e-60")
        )
        self.assertLess(
            abs(h(data["root_h1_upper"]) - Decimal(1)), Decimal("1e-60")
        )

    def test_h_target_roots_are_ordered(self):
        data = values()
        self.assertTrue(
            data["root_h0998_small"]
            < data["root_h0998_middle"]
            < data["root_h0998_upper"]
        )
        for key in (
            "root_h0998_small",
            "root_h0998_middle",
            "root_h0998_upper",
        ):
            self.assertLess(
                abs(h(data[key]) - Decimal("0.998")),
                Decimal("1e-60"),
            )

    def test_c1_printed_formula_does_not_give_the_saving(self):
        data = values()
        self.assertEqual(data["c1_printed_at_0993"], Decimal("0.951"))
        self.assertEqual(data["c1_corrected_at_0993"], Decimal("0.007"))
        self.assertEqual(
            corrected_c1(Decimal("0.993")),
            Decimal(1) - max(Decimal("0.993"), Decimal("0.951")),
        )
        self.assertEqual(printed_c1(Decimal("0.993")), Decimal("0.951"))

    def test_literal_case1_c0_threshold_for_2eps(self):
        data = values()
        self.assertTrue(
            Decimal("0.0488198") < data["root_h0998_upper"]
            < Decimal("0.0488199")
        )
        self.assertLess(data["root_h1_upper"], data["root_h0998_upper"])
        self.assertLess(
            abs(h(data["root_h0998_upper"]) - Decimal("0.998")),
            Decimal("1e-60"),
        )

    def test_line336_patch_restores_the_0951_bound(self):
        data = values()
        self.assertLess(data["h_patch_star_eps01"], Decimal("0.951"))
        self.assertLess(data["h_patch_star_eps0"], Decimal("0.951"))
        self.assertLess(data["h_patch_both_star_eps01"], Decimal("0.951"))
        self.assertLess(
            data["h_patch_star_eps01"], data["h_star"]
        )
        self.assertTrue(
            Decimal("0.0002925") < data["threshold_patch"]
            < Decimal("0.0002926")
        )


if __name__ == "__main__":
    unittest.main()
