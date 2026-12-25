"""Finite arithmetic regression checks for the Case 7 budget probe.

The probe treats printed constants as exact decimals.  These tests therefore
certify only Decimal arithmetic and the stated implications, not the printed
constants, the zero-density inputs, Case 7, or Goldbach's conjecture.
"""

from decimal import Decimal
import unittest

from experiments.case7_budget_probe import (
    A,
    B_bound,
    C_threshold,
    LAMBDA1,
    PRINTED_B0,
    PRINTED_C7,
    S,
    THETA,
    W0,
)


class Case7BudgetProbeTests(unittest.TestCase):
    def test_candidate_theta_envelopes_and_threshold(self):
        w = Decimal(1) / THETA
        self.assertGreater(A(w), Decimal("0.867137477"))
        self.assertLess(A(w), Decimal("0.867137478"))
        self.assertGreater(B_bound(w), Decimal("1.799686622"))
        self.assertLess(B_bound(w), Decimal("1.799686623"))
        self.assertGreater(
            C_threshold(w), Decimal("0.070196743953"))
        self.assertLess(
            C_threshold(w), Decimal("0.070196743954"))

    def test_printed_c7_and_old_b_are_diagnostic_not_certificates(self):
        w = Decimal(1) / THETA
        self.assertGreater(S(A(w), PRINTED_B0, PRINTED_C7), Decimal("1"))
        self.assertGreater(
            S(A(w), B_bound(w), PRINTED_C7), Decimal("1"))
        self.assertEqual(LAMBDA1, Decimal("2.421"))
        self.assertEqual(W0, Decimal(25) / Decimal(7))

    def test_transfer_factor_from_w0_is_larger_than_one(self):
        w = Decimal(1) / THETA
        factor = (w / W0) * ((W0 - w) * LAMBDA1).exp()
        self.assertGreater(factor, Decimal("1.02757858"))
        self.assertLess(factor, Decimal("1.02757859"))
        self.assertGreater(PRINTED_C7 * factor, Decimal("0.07347186"))


if __name__ == "__main__":
    unittest.main()
