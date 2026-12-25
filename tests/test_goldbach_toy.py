"""Bounded toy Goldbach checks; never evidence for the infinite conjecture."""

from pathlib import Path
from math import isqrt
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from goldbach_toy import primes_up_to, run


class GoldbachToyExperimentTests(unittest.TestCase):
    @staticmethod
    def trial_division_primes(limit):
        return [n for n in range(2, limit + 1)
                if all(n % d for d in range(2, isqrt(n) + 1))]

    def test_small_sieve_boundary(self):
        self.assertEqual(primes_up_to(0), [])
        self.assertEqual(primes_up_to(1), [])
        self.assertEqual(primes_up_to(2), [2])
        self.assertEqual(primes_up_to(10), [2, 3, 5, 7])
        with self.assertRaises(ValueError):
            primes_up_to(-1)
        with self.assertRaises(ValueError):
            primes_up_to(True)
        with self.assertRaises(ValueError):
            run(limit=10, block_start=0)
        with self.assertRaises(ValueError):
            run(limit=5, block_start=5)

    def test_sieve_matches_independent_trial_division_oracle(self):
        for limit in range(0, 201):
            with self.subTest(limit=limit):
                self.assertEqual(primes_up_to(limit),
                                 self.trial_division_primes(limit))

    def test_odd_start_is_rounded_and_reported_as_actual_block(self):
        result = run(limit=20, block_start=11)
        self.assertEqual(result["block"], (12, 20))
        self.assertEqual(result["target_count"], 5)

    def test_each_unordered_pair_count_matches_independent_oracle(self):
        limit = 200
        trial_primes = self.trial_division_primes(limit)
        expected_counts = dict.fromkeys(range(4, limit + 1, 2), 0)
        # Independent oracle by unordered pair enumeration, not by the
        # production complement-membership formula.
        for index, p in enumerate(trial_primes):
            for q in trial_primes[index:]:
                if p + q in expected_counts:
                    expected_counts[p + q] += 1

        for m in range(4, limit + 1, 2):
            with self.subTest(target=m):
                expected = expected_counts[m]
                actual = run(limit=m, block_start=m)
                self.assertEqual(actual["block"], (m, m))
                self.assertEqual(actual["target_count"], 1)
                self.assertEqual(actual["min_pair_count"], expected)
                self.assertEqual(actual["max_pair_count"], expected)
                self.assertGreater(expected, 0)

        self.assertEqual(expected_counts[4], 1)  # Only 2 + 2.
        self.assertEqual(expected_counts[6], 1)  # Only 3 + 3.
        self.assertEqual(expected_counts[10], 2)  # 3 + 7 and 5 + 5.

        # Odd upper endpoint 199 is reported but does not add an odd target.
        odd_end = run(limit=199, block_start=4)
        odd_counts = [count for m, count in expected_counts.items() if m <= 199]
        self.assertEqual(odd_end["block"], (4, 199))
        self.assertEqual(odd_end["target_count"], len(odd_counts))
        self.assertEqual(odd_end["bad_count"], sum(count == 0 for count in odd_counts))
        self.assertEqual(odd_end["min_pair_count"], min(odd_counts))
        self.assertEqual(odd_end["max_pair_count"], max(odd_counts))

    def test_recorded_finite_experiment_is_reproducible(self):
        result = run(limit=10_000, block_start=5_000)
        self.assertEqual(result["prime_count"], 1229)
        self.assertEqual(result["target_count"], 2501)
        self.assertEqual(result["bad_count"], 0)
        self.assertEqual(result["min_pair_count"], 51)
        self.assertEqual(result["max_pair_count"], 329)
        self.assertEqual(result["high_lcm_count"], 1358)
        self.assertEqual(sum(result["pattern_counts"].values()), 2501)


if __name__ == "__main__":
    unittest.main()
