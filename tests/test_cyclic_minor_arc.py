"""Exact Q=4 cyclic Fourier sanity checks; not continuous arc estimates."""

from fractions import Fraction
import unittest


ROOTS_Q4 = ((1, 0), (0, 1), (-1, 0), (0, -1))


def gaussian_mul(z, w):
    a, b = z
    c, d = w
    return (a * c - b * d, a * d + b * c)


def gaussian_add(z, w):
    return (z[0] + w[0], z[1] + w[1])


def sampled_values(coefficients):
    """Evaluate Σ a_n z^n at all fourth roots of unity exactly."""
    values = []
    for j in range(4):
        value = (0, 0)
        for n, coefficient in enumerate(coefficients):
            term = ROOTS_Q4[(n * j) % 4]
            value = gaussian_add(value, (coefficient * term[0],
                                         coefficient * term[1]))
        values.append(value)
    return values


def sampled_arc_coefficient(values, selected, frequency):
    """Q^-1 Σ_{j in A} S(j/Q)^2 e(-frequency*j/Q), Q=4."""
    total = (0, 0)
    for j in selected:
        square = gaussian_mul(values[j], values[j])
        phase = ROOTS_Q4[(-frequency * j) % 4]
        total = gaussian_add(total, gaussian_mul(square, phase))
    return (Fraction(total[0], 4), Fraction(total[1], 4))


def norm_squared(z):
    return z[0] * z[0] + z[1] * z[1]


class CyclicMinorArcTests(unittest.TestCase):
    def test_exact_subset_bound_and_full_coefficient(self):
        # S(z)=1+2z; its squared coefficient of z^2 is exactly 4.
        values = sampled_values([1, 2])
        all_points = (0, 1, 2, 3)
        selected = (0, 1, 2)
        self.assertEqual(sum(norm_squared(v) for v in values),
                         4 * (1 ** 2 + 2 ** 2))

        full = sampled_arc_coefficient(values, all_points, frequency=2)
        self.assertEqual(full, (Fraction(4), Fraction(0)))

        arc_coefficient = sampled_arc_coefficient(values, selected, frequency=1)
        self.assertEqual(arc_coefficient, (Fraction(3), Fraction(3, 4)))
        mu = Fraction(len(selected), 4)
        energy = Fraction(sum(norm_squared(v) for v in values), 4)
        bound_squared = max(norm_squared(values[j]) for j in selected) * mu * energy
        self.assertLessEqual(norm_squared(arc_coefficient), bound_squared)

    def test_small_cycle_aliases_frequency_four(self):
        # (1+z^2)^2=1+2z^2+z^4. On Q=4, frequencies 0 and 4 alias.
        values = sampled_values([1, 0, 1])
        cyclic_zero_coefficient = sampled_arc_coefficient(values, (0, 1, 2, 3), 0)
        self.assertEqual(cyclic_zero_coefficient, (Fraction(2), Fraction(0)))
        continuous_constant_coefficient = sum(
            coefficients_left * coefficients_right
            for left, coefficients_left in enumerate((1, 0, 1))
            for right, coefficients_right in enumerate((1, 0, 1))
            if left + right == 0)
        self.assertEqual(continuous_constant_coefficient, 1)
        self.assertNotEqual(cyclic_zero_coefficient[0], continuous_constant_coefficient)

    def test_fourth_moment_parseval_and_markov_count(self):
        values = sampled_values([1, 2])
        selected = (0, 1, 2)
        coefficients = [sampled_arc_coefficient(values, selected, k)
                        for k in range(4)]
        coefficient_energy = sum(norm_squared(c) for c in coefficients)
        fourth_moment = Fraction(
            sum(norm_squared(values[j]) ** 2 for j in selected), 4)
        self.assertEqual(coefficient_energy, fourth_moment)

        threshold = 3
        exceptional_count = sum(norm_squared(c) > threshold ** 2
                                for c in coefficients)
        self.assertLessEqual(exceptional_count,
                            fourth_moment / (threshold ** 2))


if __name__ == "__main__":
    unittest.main()
