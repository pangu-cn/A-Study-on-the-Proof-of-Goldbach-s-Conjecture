"""Exact small-instance checks; these are not proofs of Goldbach."""

from fractions import Fraction
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from verify_research_basics import check, verify


def convolution_coefficient(sequence, n):
    """Return [z**n] (sum_{m=1}^{L} a_m z**m)**2 exactly."""
    return sum(sequence[m] * sequence[n - m]
               for m in range(1, len(sequence))
               if 1 <= n - m < len(sequence))


def residue_class_sums(sequence, n, modulus):
    """Group the discrete Fourier sum by frequency modulo modulus."""
    groups = [0 for _ in range(modulus)]
    for m1 in range(1, len(sequence)):
        for m2 in range(1, len(sequence)):
            groups[(m1 + m2 - n) % modulus] += sequence[m1] * sequence[m2]
    return groups


class FiniteFourierIdentityTests(unittest.TestCase):
    def check_sequence(self, sequence, n):
        coefficient = convolution_coefficient(sequence, n)
        # Independent naive polynomial multiplication, not the same
        # complement-index loop as convolution_coefficient.
        polynomial_square = [0] * (2 * len(sequence) - 1)
        for m1 in range(1, len(sequence)):
            for m2 in range(1, len(sequence)):
                polynomial_square[m1 + m2] += sequence[m1] * sequence[m2]
        expected = polynomial_square[n] if n < len(polynomial_square) else 0
        self.assertEqual(coefficient, expected)

        # Frequencies m1+m2-n lie in [2-n, 2L-n].  This modulus exceeds
        # their absolute values, so the residue-zero group contains only
        # the true zero-frequency terms.
        length = len(sequence) - 1
        modulus = 2 * (length + n + 1)
        groups = residue_class_sums(sequence, n, modulus)
        self.assertEqual(groups[0], coefficient)

    def test_arbitrary_integer_sequences(self):
        self.check_sequence([0, 2, -1, 3, 0, 4], 4)
        self.check_sequence([0, 1, 1, 1, 1, 1], 5)
        self.check_sequence([0, 0, 0, 0, 0], 6)

    def test_rational_coefficients(self):
        self.check_sequence(
            [Fraction(0), Fraction(1, 2), Fraction(-2, 3), Fraction(5, 7)], 4)

    def test_prime_indicator_examples(self):
        # a(m)=1_{m prime} on 1 <= m <= 5.
        prime_indicator = [0, 0, 1, 1, 0, 1]
        self.check_sequence(prime_indicator, 4)
        self.assertEqual(convolution_coefficient(prime_indicator, 4), 1)
        self.check_sequence(prime_indicator, 5)
        self.assertEqual(convolution_coefficient(prime_indicator, 5), 2)
        self.check_sequence(prime_indicator, 6)
        self.assertEqual(convolution_coefficient(prime_indicator, 6), 1)

    def test_square_is_not_absolute_square(self):
        sequence = [0, 2, 3, 5]
        sum_coefficient = convolution_coefficient(sequence, 4)
        difference_coefficient = sum(
            sequence[m1] * sequence[m2]
            for m1 in range(1, len(sequence))
            for m2 in range(1, len(sequence)) if m1 - m2 == 4)
        self.assertEqual(sum_coefficient, 29)
        self.assertEqual(difference_coefficient, 0)

    def test_small_modulus_can_alias(self):
        sequence = [0, 1, 1, 1]
        self.assertEqual(convolution_coefficient(sequence, 4), 3)
        self.assertEqual(residue_class_sums(sequence, 4, 2)[0], 5)


class ValidationGuardTests(unittest.TestCase):
    def test_failed_check_raises_even_with_optimization(self):
        with self.assertRaisesRegex(AssertionError, "deliberate failure"):
            check(False, "deliberate failure")

    def test_invalid_api_inputs(self):
        for limit in (0, 5, 10001, 6.5, True):
            with self.subTest(limit=limit):
                with self.assertRaises(ValueError):
                    verify(limit)


if __name__ == "__main__":
    unittest.main()
