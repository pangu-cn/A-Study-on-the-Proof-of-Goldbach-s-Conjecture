"""Finite rational checks of bridge algebra, not analytic or Goldbach proofs."""

from fractions import Fraction
import math
import unittest


def finite_block_union_guarantees(block_size, budgets):
    """Return (max_bad, min_good), flooring each category budget first."""
    if (isinstance(block_size, bool) or not isinstance(block_size, int)
            or block_size < 0):
        raise ValueError("block_size must be a nonnegative integer")
    total_bad = 0
    for budget in budgets:
        if isinstance(budget, bool) or not isinstance(
                budget, (int, float, Fraction)):
            raise ValueError("budgets must be finite nonnegative numbers")
        if isinstance(budget, float) and not math.isfinite(budget):
            raise ValueError("budgets must be finite nonnegative numbers")
        if budget < 0:
            raise ValueError("budgets must be nonnegative")
        exact_budget = (Fraction(str(budget))
                        if isinstance(budget, float) else Fraction(budget))
        total_bad += exact_budget.numerator // exact_budget.denominator
    max_bad = min(block_size, total_bad)
    return max_bad, block_size - max_bad


def weighted_finite_block_guarantees(block_size, weighted_budget,
                                     minimum_weight):
    """Return (max_bad, min_good) when each target weight >= minimum_weight."""
    if (isinstance(block_size, bool) or not isinstance(block_size, int)
            or block_size < 0):
        raise ValueError("block_size must be a nonnegative integer")
    values = (weighted_budget, minimum_weight)
    if any(isinstance(value, bool) or not isinstance(
            value, (int, float, Fraction)) or
            (isinstance(value, float) and not math.isfinite(value))
            for value in values):
        raise ValueError("weights and budget must be finite numeric values")
    if weighted_budget < 0 or minimum_weight <= 0:
        raise ValueError("budget must be nonnegative and minimum weight positive")
    budget = (Fraction(str(weighted_budget))
              if isinstance(weighted_budget, float)
              else Fraction(weighted_budget))
    weight = (Fraction(str(minimum_weight))
              if isinstance(minimum_weight, float)
              else Fraction(minimum_weight))
    quotient = budget / weight
    max_bad = min(block_size, quotient.numerator // quotient.denominator)
    return max_bad, block_size - max_bad


def multiblock_union_guarantees(block_sizes, budgets):
    """Combine budgets over pairwise-disjoint blocks.

    The caller supplies disjoint block sizes; low-end targets outside these
    blocks are intentionally not included. Float budgets use decimal-string
    toy semantics (for exact proofs/tests prefer Fraction).
    """
    sizes = tuple(block_sizes)
    bounds = tuple(budgets)
    if len(sizes) != len(bounds):
        raise ValueError("block sizes and budgets must have equal length")
    if any(isinstance(size, bool) or not isinstance(size, int) or size < 0
           for size in sizes):
        raise ValueError("block sizes must be nonnegative integers")
    converted = []
    for bound in bounds:
        if (isinstance(bound, bool) or not isinstance(
                bound, (int, float, Fraction)) or
                (isinstance(bound, float) and not math.isfinite(bound)) or
                bound < 0):
            raise ValueError("budgets must be finite nonnegative numbers")
        converted.append(Fraction(str(bound))
                        if isinstance(bound, float) else Fraction(bound))
    bad = sum(min(size, bound.numerator // bound.denominator)
              for size, bound in zip(sizes, converted))
    return bad, sum(sizes) - bad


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

    def test_finite_block_union_budget_integer_boundaries(self):
        # A total budget below one forces an empty union; exactly one does not.
        self.assertEqual(finite_block_union_guarantees(
            8, (Fraction(1, 3), Fraction(1, 2))), (0, 8))
        self.assertEqual(finite_block_union_guarantees(
            8, (Fraction(2, 3), Fraction(1, 3))), (0, 8))
        # Less than the block size guarantees at least one good target.
        self.assertEqual(finite_block_union_guarantees(
            8, (3, 4)), (7, 1))
        self.assertEqual(finite_block_union_guarantees(
            8, (4, 4)), (8, 0))
        # Independent category budgets <1 each force each category empty,
        # even though their raw sum exceeds one.
        self.assertEqual(finite_block_union_guarantees(
            8, (Fraction(3, 5),) * 4), (0, 8))

    def test_weighted_finite_block_empty_set_threshold(self):
        self.assertEqual(weighted_finite_block_guarantees(
            5, Fraction(9, 2), 1), (4, 1))
        self.assertEqual(weighted_finite_block_guarantees(
            5, Fraction(5), 1), (5, 0))
        self.assertEqual(weighted_finite_block_guarantees(
            5, Fraction(7, 2), Fraction(2)), (1, 4))
        self.assertEqual(weighted_finite_block_guarantees(5, 1, 1), (1, 4))
        self.assertEqual(weighted_finite_block_guarantees(5,
                                                          Fraction(1, 2), 1),
                         (0, 5))

    def test_finite_block_budget_rejects_invalid_inputs(self):
        with self.assertRaises(ValueError):
            finite_block_union_guarantees(True, (1,))
        with self.assertRaises(ValueError):
            finite_block_union_guarantees(3, (float("inf"),))
        with self.assertRaises(ValueError):
            weighted_finite_block_guarantees(3, 1, 0)

    def test_multiblock_integer_budget_combination(self):
        self.assertEqual(multiblock_union_guarantees(
            (4, 5, 6), (Fraction(1, 2), Fraction(3, 2), Fraction(1, 3))),
                         (1, 14))
        self.assertEqual(multiblock_union_guarantees(
            (4, 5), (Fraction(1, 3), Fraction(1, 2))), (0, 9))
        self.assertEqual(multiblock_union_guarantees((), ()), (0, 0))

    def test_multiblock_budget_validation(self):
        with self.assertRaises(ValueError):
            multiblock_union_guarantees((3,), ())
        with self.assertRaises(ValueError):
            multiblock_union_guarantees((3,), (float("inf"),))
        self.assertEqual(multiblock_union_guarantees((0, 3), (0, 10)), (3, 0))
        self.assertEqual(multiblock_union_guarantees((), ()), (0, 0))


if __name__ == "__main__":
    unittest.main()
