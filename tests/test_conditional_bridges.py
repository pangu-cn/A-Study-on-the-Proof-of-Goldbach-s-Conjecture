"""Finite rational checks of bridge algebra, not analytic or Goldbach proofs."""

from fractions import Fraction
import unittest


class ConditionalBridgeAlgebraTests(unittest.TestCase):
    def test_normalized_margin_budget(self):
        # Section 11.7: allow at most kappa in each error bucket.
        for denominator in (9, 10, 16, 100, 1000):
            kappa = Fraction(1, denominator)
            with self.subTest(kappa=kappa):
                star = (1 + kappa) * (1 - 4 * kappa)
                nonstar = (1 + kappa) * kappa / 2
                formula_error = kappa
                self.assertLessEqual(star, 1 - 3 * kappa)
                self.assertLessEqual(nonstar, kappa)
                self.assertGreaterEqual(
                    1 - star - nonstar - formula_error, kappa)

    def test_part_ii_star_threshold_leaves_positive_margin(self):
        for denominator in (10, 100, 1000):
            eps = Fraction(1, denominator)
            singular_series_floor = Fraction(4, 3)  # > 1 as 2*C_2.
            star = 1 - 2 * eps
            nonstar = eps / singular_series_floor
            inflation = 1 + eps / 4
            formula_error = eps / 4
            secondary = inflation * (star + nonstar)
            with self.subTest(epsilon=eps):
                self.assertLessEqual(secondary, 1 - 3 * eps / 4)
                self.assertGreaterEqual(
                    1 - secondary - formula_error, eps / 2)

    def test_full_pair_truncation_preserves_high_lcm_pairs(self):
        # Synthetic heights have square roots so all bounds stay rational.
        # The coefficient and gamma bounds here are assumed finite inputs.
        roots = (1, 2, 4)
        conductors = (1, 3, 5)
        retained_root = 2
        p_cutoff = 5
        removed = []
        retained = []
        for i, root_i in enumerate(roots):
            for j, root_j in enumerate(roots):
                term = Fraction((-1) ** (i + j), max(root_i, root_j))
                target = (retained if max(root_i, root_j) <= retained_root
                          else removed)
                target.append((i, j, term))
        self.assertLessEqual(
            abs(sum(term for _, _, term in removed)),
            Fraction(len(roots) ** 2, retained_root))
        # Add conductor 5 as a low-height zero: LCM(3,5)>P must still remain.
        low_heights = (1, 2, 2)
        full_low_pairs = {(i, j) for i in range(3) for j in range(3)
                          if max(low_heights[i], low_heights[j]) <= 2}
        self.assertIn((1, 2), full_low_pairs)
        self.assertGreater(conductors[1] * conductors[2], p_cutoff)
        self.assertEqual(len(retained) + len(removed), len(roots) ** 2)

    def test_naive_same_epsilon_mapping_conflicts_with_cutoff(self):
        outer_width = Fraction(1, 1000)
        for zero_count in (0, 1, 5, 100):
            for width_ratio in (Fraction(1, 2), Fraction(1)):
                chosen_width = outer_width * width_ratio
                epsilon0 = chosen_width / (10 * (zero_count + 1) ** 2)
                with self.subTest(zero_count=zero_count, ratio=width_ratio):
                    self.assertLess(epsilon0, outer_width)
                    # Direct II Theorem A invocation would need the opposite.
                    self.assertFalse(outer_width < epsilon0)


if __name__ == "__main__":
    unittest.main()
