"""Finite divisibility-pattern checks; these are not zero-density proofs."""

from fractions import Fraction
from math import gcd, lcm
import unittest


def divisibility_pattern(m, conductors):
    """Return the canonical index pattern of conductors dividing m."""
    if not isinstance(m, int) or m <= 0:
        raise ValueError("m must be a positive integer")
    if any(not isinstance(r, int) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    return tuple(i for i, r in enumerate(conductors) if m % r == 0)


def pattern_lcm(pattern, conductors):
    """LCM of the conductors selected by one index pattern."""
    return lcm(*(conductors[i] for i in pattern)) if pattern else 1


def pattern_classes(limit, conductors):
    """Group 1 <= m <= limit by their unique divisibility pattern."""
    classes = {}
    for m in range(1, limit + 1):
        pattern = divisibility_pattern(m, conductors)
        classes.setdefault(pattern, []).append(m)
    return classes


def exact_pattern_count(lower, upper, conductors, pattern):
    """Count integers in [lower, upper] with exactly one index pattern.

    The inclusion-exclusion formula is an exact finite identity, not an
    estimate for exceptional zeros or any analytic number-theory input.
    """
    if not isinstance(lower, int) or not isinstance(upper, int):
        raise ValueError("interval endpoints must be integers")
    if lower <= 0 or upper < lower:
        raise ValueError("require 1 <= lower <= upper")
    if any(not isinstance(r, int) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    pattern = frozenset(pattern)
    if any(not isinstance(i, int) or i < 0 or i >= len(conductors)
           for i in pattern):
        raise ValueError("pattern indices are out of range")

    complement = tuple(i for i in range(len(conductors)) if i not in pattern)
    count = 0
    for mask in range(1 << len(complement)):
        selected = tuple(pattern) + tuple(
            complement[j] for j in range(len(complement))
            if mask & (1 << j)
        )
        modulus = lcm(*(conductors[i] for i in selected)) if selected else 1
        multiples = upper // modulus - (lower - 1) // modulus
        count += (-1 if mask.bit_count() % 2 else 1) * multiples
    return count


def reduced_conductors(conductors, multiplier):
    """Reduce r | multiplier*m to an equivalent conductor s | m.

    This helper is valid only for a positive integer multiplier.  It is a
    finite divisibility identity, not an assumption about Pintz's C(eta).
    """
    if not isinstance(multiplier, int) or multiplier <= 0:
        raise ValueError("multiplier must be a positive integer")
    if any(not isinstance(r, int) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    return tuple(r // gcd(r, multiplier) for r in conductors)


def pattern_period(conductors):
    """Return the common period of all divisibility conditions."""
    if any(not isinstance(r, int) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    return lcm(*conductors) if conductors else 1


def periodic_pattern_counts(conductors):
    """Count each pattern on one positive complete period."""
    period = pattern_period(conductors)
    counts = {}
    for m in range(1, period + 1):
        pattern = divisibility_pattern(m, conductors)
        counts[pattern] = counts.get(pattern, 0) + 1
    return period, counts


def pattern_density(conductors, pattern):
    """Return the exact periodic density from inclusion-exclusion."""
    pattern = frozenset(pattern)
    complement = tuple(i for i in range(len(conductors)) if i not in pattern)
    density = Fraction(0, 1)
    for mask in range(1 << len(complement)):
        selected = tuple(pattern) + tuple(
            complement[j] for j in range(len(complement))
            if mask & (1 << j)
        )
        modulus = lcm(*(conductors[i] for i in selected)) if selected else 1
        term = Fraction(1, modulus)
        density += -term if mask.bit_count() % 2 else term
    return density


def scaled_pattern(m, conductors, multiplier):
    """Pattern for the conditions r_i | multiplier*m."""
    return divisibility_pattern(multiplier * m, conductors)


class DivisibilityPatternTests(unittest.TestCase):
    def test_each_positive_integer_has_one_unique_pattern(self):
        conductors = (2, 3, 5, 7)
        classes = pattern_classes(120, conductors)
        covered = [m for values in classes.values() for m in values]
        self.assertEqual(sorted(covered), list(range(1, 121)))
        self.assertEqual(len(covered), len(set(covered)))
        for m in range(1, 121):
            self.assertEqual(
                sum(m in values for values in classes.values()), 1)
            pattern = divisibility_pattern(m, conductors)
            for i, r in enumerate(conductors):
                self.assertEqual(i in pattern, m % r == 0)
        self.assertLessEqual(len(classes), 2 ** len(conductors))

    def test_pattern_lcm_divides_every_member(self):
        conductors = (2, 3, 5, 6, 10)
        classes = pattern_classes(300, conductors)
        for pattern, values in classes.items():
            q = pattern_lcm(pattern, conductors)
            for m in values:
                self.assertEqual(m % q, 0,
                                 msg=(pattern, q, m))

    def test_duplicate_conductors_one_and_empty_pattern(self):
        # Repeated conductors produce a single deterministic index pattern;
        # conductor 1 divides every target, while no selected conductor gives
        # the empty pattern when 1 is absent.
        repeated = (1, 3, 3, 5)
        self.assertEqual(divisibility_pattern(15, repeated), (0, 1, 2, 3))
        self.assertEqual(divisibility_pattern(2, repeated), (0,))
        self.assertEqual(pattern_lcm((0, 1, 2, 3), repeated), 15)
        without_one = (4, 6)
        self.assertEqual(divisibility_pattern(1, without_one), ())
        self.assertEqual(pattern_lcm((), without_one), 1)
        self.assertEqual(divisibility_pattern(12, without_one), (0, 1))

    def test_fixed_C_divisibility_equivalence(self):
        for r in range(1, 31):
            for C in range(1, 31):
                reduced = r // gcd(r, C)
                for m in range(1, 101):
                    self.assertEqual(
                        (C * m) % r == 0,
                        m % reduced == 0,
                        msg=(r, C, reduced, m))

    def test_large_lcm_patterns_obey_strict_threshold_bound(self):
        conductors = (2, 3, 5)
        X = 240
        Q = 10  # Integer Q is a permitted special case of a real threshold.
        classes = pattern_classes(X, conductors)
        large = {
            pattern: values for pattern, values in classes.items()
            if pattern_lcm(pattern, conductors) > Q
        }
        # The strict condition excludes a pattern whose lcm is exactly Q.
        self.assertEqual(pattern_lcm((0, 2), conductors), Q)
        self.assertNotIn((0, 2), large)
        count = sum(len(values) for values in large.values())
        bound = (2 ** len(conductors)) * (X // Q)
        self.assertGreater(count, 0)
        self.assertLess(bound, X)  # Ensure the chosen budget is nonvacuous.
        self.assertLessEqual(count, bound)
        for pattern, values in large.items():
            q = pattern_lcm(pattern, conductors)
            self.assertGreater(q, Q)
            self.assertLessEqual(len(values), X // q)

    def test_strict_threshold_excludes_equal_lcm(self):
        conductors = (2, 5)
        classes = pattern_classes(50, conductors)
        Q = 10
        pattern = (0, 1)
        self.assertEqual(pattern_lcm(pattern, conductors), Q)
        self.assertNotIn(pattern, {
            p for p in classes if pattern_lcm(p, conductors) > Q})
        self.assertIn(pattern, {
            p for p in classes if pattern_lcm(p, conductors) >= Q})

    def test_exact_pattern_inclusion_exclusion_matches_enumeration(self):
        cases = (
            ((2, 3, 5), 1, 180),
            ((1, 3, 3, 5), 7, 150),
            ((4, 6, 9), 11, 211),
            ((), 1, 37),
        )
        for conductors, lower, upper in cases:
            for mask in range(1 << len(conductors)):
                pattern = tuple(i for i in range(len(conductors))
                                if mask & (1 << i))
                direct = sum(
                    divisibility_pattern(m, conductors) == pattern
                    for m in range(lower, upper + 1)
                )
                exact = exact_pattern_count(
                    lower, upper, conductors, pattern)
                self.assertEqual(exact, direct,
                                 msg=(conductors, lower, upper, pattern))

    def test_exact_pattern_empty_and_impossible_cases(self):
        # Index 0 and 1 have identical conductor, so exactly one of them
        # cannot divide a target: these patterns must have count zero.
        conductors = (6, 6, 10)
        self.assertEqual(exact_pattern_count(1, 100, conductors, (0,)), 0)
        self.assertEqual(exact_pattern_count(1, 100, conductors, (1,)), 0)
        self.assertEqual(exact_pattern_count(1, 100, (), ()), 100)

    def test_exact_pattern_validation(self):
        with self.assertRaises(ValueError):
            exact_pattern_count(0, 10, (2,), ())
        with self.assertRaises(ValueError):
            exact_pattern_count(5, 4, (2,), ())
        with self.assertRaises(ValueError):
            exact_pattern_count(1, 10, (2,), (1,))

    def test_integer_multiplier_reduces_scaled_divisibility_patterns(self):
        conductors = (6, 10, 15, 16, 1)
        multiplier = 12
        reduced = reduced_conductors(conductors, multiplier)
        self.assertEqual(reduced, (1, 5, 5, 4, 1))
        for m in range(1, 241):
            scaled = divisibility_pattern(multiplier * m, conductors)
            normalized = divisibility_pattern(m, reduced)
            self.assertEqual(scaled, normalized, msg=(m, scaled, normalized))

    def test_reduced_conductor_exact_counts_match_scaled_condition(self):
        conductors = (4, 6, 9, 14)
        multiplier = 18
        reduced = reduced_conductors(conductors, multiplier)
        for mask in range(1 << len(conductors)):
            pattern = tuple(i for i in range(len(conductors))
                            if mask & (1 << i))
            scaled_count = sum(
                divisibility_pattern(multiplier * m, conductors) == pattern
                for m in range(11, 211)
            )
            reduced_count = exact_pattern_count(
                11, 210, reduced, pattern)
            self.assertEqual(scaled_count, reduced_count,
                    msg=(pattern, scaled_count, reduced_count))

    def test_reduced_conductor_multiplier_validation(self):
        with self.assertRaises(ValueError):
            reduced_conductors((2, 3), 0)
        with self.assertRaises(ValueError):
            reduced_conductors((2, 3), 1.5)
        with self.assertRaises(ValueError):
            reduced_conductors((2, 0), 2)

    def test_patterns_are_periodic_with_the_global_lcm(self):
        conductors = (4, 6, 9, 14)
        period, counts = periodic_pattern_counts(conductors)
        self.assertEqual(period, 252)
        self.assertEqual(sum(counts.values()), period)
        for m in range(1, 4 * period + 1):
            self.assertEqual(
                divisibility_pattern(m, conductors),
                divisibility_pattern(m + period, conductors),
            )

    def test_complete_periods_have_exact_pattern_density(self):
        conductors = (2, 3, 5)
        period, counts = periodic_pattern_counts(conductors)
        for repetitions in (1, 2, 7):
            upper = repetitions * period
            for pattern, one_period_count in counts.items():
                self.assertEqual(
                    exact_pattern_count(1, upper, conductors, pattern),
                    repetitions * one_period_count,
                )

    def test_inclusion_exclusion_density_matches_one_period(self):
        conductors = (4, 6, 9, 14)
        period, counts = periodic_pattern_counts(conductors)
        for mask in range(1 << len(conductors)):
            pattern = tuple(i for i in range(len(conductors))
                            if mask & (1 << i))
            self.assertEqual(
                pattern_density(conductors, pattern),
                Fraction(counts.get(pattern, 0), period),
            )

    def test_scaled_patterns_have_reduced_conductor_period(self):
        conductors = (6, 10, 15, 16)
        multiplier = 12
        reduced = reduced_conductors(conductors, multiplier)
        period = pattern_period(reduced)
        for m in range(1, 3 * period + 1):
            self.assertEqual(
                scaled_pattern(m, conductors, multiplier),
                scaled_pattern(m + period, conductors, multiplier),
            )

    def test_scaled_period_density_matches_reduced_density(self):
        conductors = (4, 6, 9, 14)
        multiplier = 18
        reduced = reduced_conductors(conductors, multiplier)
        period, counts = periodic_pattern_counts(reduced)
        for mask in range(1 << len(conductors)):
            pattern = tuple(i for i in range(len(conductors))
                            if mask & (1 << i))
            direct = sum(
                scaled_pattern(m, conductors, multiplier) == pattern
                for m in range(1, period + 1)
            )
            self.assertEqual(direct, counts.get(pattern, 0))


if __name__ == "__main__":
    unittest.main()
