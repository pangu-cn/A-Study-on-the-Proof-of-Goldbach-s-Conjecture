"""Finite exact checks for the low-LCM feasibility probe.

These tests only verify integer/Fraction bookkeeping for fixed toy conductor
lists.  They do not verify zero-density estimates, exceptional-zero counts,
minor-arc bounds, or any Goldbach statement.
"""

from fractions import Fraction
from pathlib import Path
from math import gcd, lcm
import sys
import unittest


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from lowlcm_budget_probe import (  # noqa: E402
    ceil_rational_power,
    divisibility_pattern,
    exact_pattern_count,
    floor_rational_power,
    integer_nth_root,
    is_high_lcm,
    le_rational_power,
    pattern_density,
    pattern_lcm,
    probe,
    reduced_conductors,
    scaled_pattern,
    target_block,
)


def _patterns(k):
    return [
        tuple(i for i in range(k) if mask & (1 << i))
        for mask in range(1 << k)
    ]


class LowLcmBudgetProbeTests(unittest.TestCase):
    def test_target_block_matches_direct_even_targets(self):
        for X in range(4, 121):
            with self.subTest(X=X):
                lower, upper, count = target_block(X)
                direct = [
                    m for m in range(0, X + 1)
                    if m % 2 == 0 and 2 * m >= X and m <= X and m > 0
                ]
                self.assertEqual([2 * n for n in range(lower, upper + 1)],
                                 direct)
                self.assertEqual(count, len(direct))

    def test_reduction_equivalence_for_scaled_and_even_targets(self):
        conductors = (4, 6, 9, 14)
        multiplier = 18
        reduced_m = reduced_conductors(conductors, multiplier)
        reduced_n = reduced_conductors(conductors, 2 * multiplier)
        for value in range(1, 241):
            with self.subTest(value=value):
                self.assertEqual(
                    divisibility_pattern(multiplier * value, conductors),
                    divisibility_pattern(value, reduced_m))
                self.assertEqual(
                    divisibility_pattern(2 * multiplier * value, conductors),
                    divisibility_pattern(value, reduced_n))

    def test_pattern_density_matches_complete_period_enumeration(self):
        conductors = (4, 6, 9)
        period = lcm(*conductors)
        for pattern in _patterns(len(conductors)):
            with self.subTest(pattern=pattern):
                expected = sum(
                    divisibility_pattern(m, conductors) == pattern
                    for m in range(1, period + 1))
                self.assertEqual(pattern_density(conductors, pattern),
                                 Fraction(expected, period))

    def test_exact_pattern_count_and_probe_counts_match_enumeration(self):
        X = 120
        conductors = (2, 3, 4, 5)
        multiplier = 6
        lower, upper, count = target_block(X)
        reduced_n = reduced_conductors(conductors, 2 * multiplier)
        result = probe(X, conductors, multiplier)
        records = {tuple(record["pattern"]): record
                   for record in result["reachable_records"]}
        period = lcm(*reduced_n)
        for pattern in _patterns(len(conductors)):
            with self.subTest(pattern=pattern):
                direct = sum(
                    divisibility_pattern(2 * multiplier * n, conductors)
                    == pattern
                    for n in range(lower, upper + 1))
                self.assertEqual(
                    exact_pattern_count(lower, upper, reduced_n, pattern),
                    direct)
                if pattern in records:
                    self.assertEqual(records[pattern]["exact_count"], direct)
                # Period-density enumeration independent of the probe formula.
                periodic = sum(
                    divisibility_pattern(m, reduced_n) == pattern
                    for m in range(1, period + 1))
                self.assertEqual(
                    pattern_density(reduced_n, pattern),
                    Fraction(periodic, period))
        self.assertEqual(sum(
            record["exact_count"] for record in result["reachable_records"]),
            count)
        self.assertEqual(sum(
            record["density"] for record in result["reachable_records"]),
            Fraction(1))

    def test_high_lcm_uses_original_conductors_not_reduced_lcm(self):
        X = 10**6
        conductors = (2, 3, 5, 7, 11, 13)
        multiplier = 60
        result = probe(X, conductors, multiplier)
        records = {tuple(record["pattern"]): record
                   for record in result["reachable_records"]}
        auto_low = records[(0, 1, 2)]
        self.assertEqual(auto_low["original_lcm"], 30)
        self.assertEqual(auto_low["reduced_lcm"], 1)
        self.assertFalse(auto_low["high_lcm"])
        with_seven = records[(0, 1, 2, 3)]
        self.assertEqual(with_seven["original_lcm"], 210)
        self.assertEqual(with_seven["reduced_lcm"], 7)
        self.assertTrue(with_seven["high_lcm"])
        for record in result["reachable_records"]:
            self.assertEqual(
                record["high_lcm"],
                is_high_lcm(record["original_lcm"], X))

    def test_high_lcm_exact_power_boundary(self):
        # For X=10^6, X^0.281 is about 48.53, so 48 is low and 49 is high.
        self.assertFalse(is_high_lcm(48, 10**6))
        self.assertTrue(is_high_lcm(49, 10**6))
        self.assertEqual(floor_rational_power(10**6, 281, 1000), 48)
        self.assertEqual(ceil_rational_power(10**6, 281, 1000), 49)
        self.assertEqual(integer_nth_root(27, 3), 3)
        self.assertEqual(integer_nth_root(26, 3), 2)
        self.assertTrue(le_rational_power(48, 10**6, 281, 1000))
        self.assertFalse(le_rational_power(49, 10**6, 281, 1000))

    def test_reachable_only_refinement_can_make_budget_nontrivial(self):
        result = probe(10**3, (2, 3, 5, 7, 11, 13), 6)
        self.assertEqual(result["target_count"], 251)
        self.assertEqual(result["exact_high_lcm_count"], 107)
        self.assertEqual(result["retention_fraction"], Fraction(144, 251))
        self.assertEqual(result["high_error_budget_E"], 553)
        self.assertEqual(result["high_error_budget_E_reachable"], 65)
        self.assertEqual(
            result["aggregate_budget_N_delta_plus_E"], Fraction(660228, 1001))
        self.assertEqual(result["aggregate_integer_upper_strict"], 251)
        self.assertFalse(result["aggregate_budget_is_nontrivial"])
        self.assertEqual(
            result["reachable_only_budget"], Fraction(171740, 1001))
        self.assertEqual(result["reachable_only_integer_upper_strict"], 171)
        self.assertTrue(result["reachable_only_budget_is_nontrivial"])
        self.assertEqual(result["dual_reachable_integer_upper_strict"], 122)
        self.assertEqual(
            result["automatic_indices_for_even_block"], [0, 1])
        self.assertEqual(result["automatic_lcm_for_even_block"], 6)
        self.assertFalse(result["G_is_empty"])
        self.assertEqual(
            result["per_class_q_bound_sum_reachable"], Fraction(45845, 143))
        self.assertEqual(
            result["per_class_reduced_t_bound_sum_reachable"],
            Fraction(120412, 715))
        self.assertGreater(
            result["per_class_q_bound_sum_reachable"], result["target_count"])
        self.assertLess(
            result["per_class_reduced_t_bound_sum_reachable"],
            result["target_count"])

    def test_recorded_mixed_scenario(self):
        result = probe(10**6, (2, 3, 5, 7, 11, 13), 60)
        self.assertEqual(result["target_count"], 250001)
        self.assertEqual(result["pattern_count_reachable"], 8)
        self.assertEqual(result["high_pattern_count_all"], 45)
        self.assertEqual(result["high_pattern_count_reachable"], 7)
        self.assertEqual(result["exact_high_lcm_count"], 70180)
        self.assertEqual(
            result["retention_fraction"], Fraction(179821, 250001))
        self.assertEqual(result["high_density_delta"], Fraction(281, 1001))
        self.assertEqual(result["high_error_budget_E"], 297)
        self.assertEqual(result["high_error_budget_E_reachable"], 19)
        self.assertEqual(result["aggregate_integer_upper_strict"], 70477)
        self.assertEqual(
            result["reachable_only_integer_upper_strict"], 70199)
        self.assertEqual(result["dual_reachable_integer_upper_strict"], 70188)
        self.assertEqual(
            result["reduced_conductors_for_m"], [1, 1, 1, 7, 11, 13])
        self.assertEqual(
            result["automatic_indices_for_even_block"], [0, 1, 2])
        self.assertEqual(result["automatic_lcm_for_even_block"], 30)
        self.assertFalse(result["automatic_lcm_high_for_even_block"])
        self.assertFalse(result["G_is_empty"])

    def test_recorded_large_conductor_scenario(self):
        result = probe(
            10**12, (2357, 2371, 2381, 2393, 2411, 2417), 1)
        self.assertEqual(result["high_pattern_count_all"], 63)
        self.assertEqual(result["high_pattern_count_reachable"], 63)
        self.assertEqual(result["exact_high_lcm_count"], 627445329)
        self.assertEqual(
            result["retention_fraction"],
            Fraction(249372554672, 250000000001))
        self.assertEqual(result["high_error_budget_E"], 665)
        self.assertEqual(result["aggregate_integer_upper_strict"], 627445996)
        self.assertEqual(result["dual_reachable_integer_upper_strict"], 627445395)
        self.assertEqual(result["automatic_indices_for_even_block"], [])
        self.assertEqual(result["automatic_lcm_for_even_block"], 1)
        self.assertTrue(result["all_conductors_within_P_upper"])
        self.assertFalse(result["G_is_empty"])

    def test_automatic_reduction_can_force_empty_G(self):
        for X, expected_retention in ((10**4, 0), (10**9, 1)):
            with self.subTest(X=X):
                result = probe(X, (2, 3, 5, 7), 210)
                self.assertEqual(
                    result["automatic_indices_for_even_block"], [0, 1, 2, 3])
                self.assertEqual(result["automatic_lcm_for_even_block"], 210)
                self.assertEqual(
                    result["automatic_lcm_high_for_even_block"], X == 10**4)
                self.assertEqual(result["exact_high_lcm_count"],
                                 result["target_count"] if X == 10**4 else 0)
                self.assertEqual(result["retention_fraction"],
                                 Fraction(expected_retention, 1))
                self.assertEqual(result["G_is_empty"], X == 10**4)
                # When every reachable pattern is high, the low reachable
                # side is empty and no strict dual ceiling-minus-one bound is
                # allowed.
                if X == 10**4:
                    self.assertEqual(
                        result["dual_reachable_integer_upper_strict"],
                        result["target_count"])

    def test_empty_conductor_list_and_duplicate_conductors(self):
        empty = probe(100, (), 60)
        self.assertEqual(empty["K"], 0)
        self.assertEqual(empty["pattern_count_total"], 1)
        self.assertEqual(empty["pattern_count_reachable"], 1)
        self.assertEqual(empty["high_pattern_count_all"], 0)
        self.assertEqual(empty["retention_fraction"], Fraction(1))
        self.assertEqual(empty["reduced_conductors_for_m"], [])

        duplicates = probe(1000, (2, 2, 2), 1)
        self.assertEqual(sum(
            record["exact_count"]
            for record in duplicates["reachable_records"]),
            duplicates["target_count"])
        self.assertEqual(sum(
            record["density"]
            for record in duplicates["reachable_records"]),
            Fraction(1))

    def test_budget_and_class_bounds_hold_on_small_examples(self):
        examples = (
            (1000, (2, 3, 5, 7, 11, 13), 6),
            (120, (4, 6, 9), 18),
            (10**4, (2, 3, 5, 7), 210),
            (1000, (2, 4, 8), 2),
        )
        for X, conductors, multiplier in examples:
            with self.subTest(X=X, conductors=conductors, multiplier=multiplier):
                result = probe(X, conductors, multiplier)
                N = result["target_count"]
                records = result["reachable_records"]
                self.assertEqual(sum(
                    record["exact_count"] for record in records), N)
                self.assertEqual(sum(
                    record["density"] for record in records), Fraction(1))
                exact_high = sum(
                    record["exact_count"] for record in records
                    if record["high_lcm"])
                self.assertEqual(result["exact_high_lcm_count"], exact_high)
                for record in records:
                    self.assertLess(
                        abs(record["discrepancy"]), record["mode_error"])
                    refined = (
                        (record["mode_error"] - 1)
                        * (1 - Fraction(1, result["original_period"]))
                        + (1 - Fraction(1, record["original_lcm"])))
                    self.assertLessEqual(
                        abs(record["discrepancy"]), refined)
                    self.assertLessEqual(
                        record["size_lower_strict"], record["exact_count"])
                    self.assertLessEqual(
                        record["exact_count"], record["size_upper_strict"])
                    if record["high_lcm"]:
                        self.assertLessEqual(
                            record["exact_count"],
                            Fraction(multiplier * X,
                                     2 * record["original_lcm"]) + 1)
                        self.assertLessEqual(
                            record["exact_count"],
                            Fraction(N, record["reduced_lcm"]) + 1)
                if result["high_pattern_count_all"]:
                    self.assertLessEqual(
                        result["exact_high_lcm_count"],
                        result["aggregate_integer_upper_strict"])
                    self.assertLessEqual(
                        result["exact_high_lcm_count"],
                        result["per_class_q_bound_sum"])
                if result["high_pattern_count_reachable"]:
                    self.assertLessEqual(
                        result["exact_high_lcm_count"],
                        result["reachable_only_integer_upper_strict"])
                    self.assertLessEqual(
                        result["exact_high_lcm_count"],
                        result["dual_reachable_integer_upper_strict"])
                    self.assertLessEqual(
                        result["exact_high_lcm_count"],
                        result["per_class_q_bound_sum_reachable"])
                    self.assertLessEqual(
                        result["exact_high_lcm_count"],
                        result["per_class_floor_q_bound_sum_reachable"])
                    self.assertLessEqual(
                        result["exact_high_lcm_count"],
                        result["per_class_reduced_t_bound_sum_reachable"])
                else:
                    self.assertEqual(result["exact_high_lcm_count"], 0)

    def test_validation(self):
        with self.assertRaises(ValueError):
            target_block(3)
        with self.assertRaises(ValueError):
            target_block(True)
        with self.assertRaises(ValueError):
            reduced_conductors((2, 3), 0)
        with self.assertRaises(ValueError):
            reduced_conductors((2, 0), 2)
        with self.assertRaises(ValueError):
            pattern_lcm((2,), (2, 3))
        with self.assertRaises(ValueError):
            divisibility_pattern(0, (2, 3))
        with self.assertRaises(ValueError):
            scaled_pattern(1, (2, 3), False)
        with self.assertRaises(ValueError):
            exact_pattern_count(0, 10, (2, 3), ())
        with self.assertRaises(ValueError):
            is_high_lcm(0, 10**6)
        with self.assertRaises(ValueError):
            le_rational_power(0, 10**6, 281, 1000)
        with self.assertRaises(ValueError):
            probe(10**6, (2, 3), 60, theta=(1, 1))
        with self.assertRaises(ValueError):
            probe(10**6, (2, 0), 60)


if __name__ == "__main__":
    unittest.main()
