"""Bounded toy Goldbach checks; never evidence for the infinite conjecture."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from goldbach_toy import primes_up_to, run


class GoldbachToyExperimentTests(unittest.TestCase):
    @staticmethod
    def trial_division_primes(limit):
        return [n for n in range(2, limit + 1)
                if all(n % d for d in range(2, int(n ** 0.5) + 1))]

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
