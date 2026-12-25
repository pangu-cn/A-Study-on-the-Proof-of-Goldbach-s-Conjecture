"""Regression checks for the conditional rational Case 8 residual enclosure."""

from fractions import Fraction
import unittest

from experiments.case8_rational_interval_probe import residual_interval


class Case8RationalIntervalProbeTests(unittest.TestCase):
    def test_theta_bracket_and_endpoint_residual_are_certified(self):
        theta, lower_sign, upper_sign, derivative, f0, residual, secondary = (
            residual_interval(include_secondary=True)
        )
        self.assertGreater(lower_sign.lo, 0)
        self.assertLess(upper_sign.hi, 0)
        self.assertLess(derivative.hi, 0)
        self.assertGreater(f0.lo, 0)
        self.assertLess(residual.hi, 0)
        self.assertGreater(residual.lo, Fraction(-1, 500))
        self.assertLess(residual.hi, Fraction(-1, 1000))
        self.assertGreater(secondary.lo, Fraction(-1, 5))
        self.assertLess(secondary.hi, Fraction(-1, 10))
        self.assertEqual(theta.lo, Fraction(9873757058, 10**10))
        self.assertEqual(theta.hi, Fraction(9873757059, 10**10))


if __name__ == "__main__":
    unittest.main()
