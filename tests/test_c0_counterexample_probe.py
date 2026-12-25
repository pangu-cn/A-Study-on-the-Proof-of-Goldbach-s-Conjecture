"""Regression checks for the finite model of the literal C0 = eta^3 gap.

The model assumes an abstract exceptional zero; these checks certify only
the arithmetic and the stated logical gap, not L-function zero existence.
"""

import unittest

from experiments.c0_counterexample_probe import values


class C0CounterexampleProbeTests(unittest.TestCase):
    def test_literal_and_corrected_threshold_regimes(self):
        data = values()
        self.assertLess(data["C0_literal"], 1)
        self.assertGreater(data["C0_corrected"], 1)
        self.assertLess(data["C3_literal"], 1)
        self.assertGreater(data["C3_corrected"], 1)
        self.assertLess(data["S0_literal"], data["target"])

    def test_literal_s0_is_empty_while_w_can_exceed_one(self):
        data = values()
        self.assertEqual(data["S0_literal"], 0)
        self.assertGreater(data["W_m"], 1)
        self.assertGreater(data["W_m"], data["target"])
        self.assertGreater(data["X_minus_delta"], 0)

    def test_corrected_s0_dominates_w(self):
        data = values()
        self.assertGreaterEqual(data["S0_corrected"], data["W_m"])
        self.assertGreater(data["S0_corrected"], data["target"])


if __name__ == "__main__":
    unittest.main()
