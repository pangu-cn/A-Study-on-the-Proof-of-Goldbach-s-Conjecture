"""Finite endpoint checks for Pintz II §9 Case 7/8 ranges.

These tests check only the printed interval partition, not the cited
zero-free estimates or the Goldbach exceptional-set theorem.
"""
from fractions import Fraction
import unittest


class Case78PartitionTests(unittest.TestCase):
    def test_case7_and_case8_ranges_have_overlap_and_no_gap(self):
        # The printed table has Case 7: [0.04, 0.14), Case 8: (0, 0.06).
        # Case 8's proof text uses the narrower lambda_1 <= 0.04 range.
        case7 = lambda x: Fraction(1, 25) <= x < Fraction(7, 50)
        case8_table = lambda x: 0 < x < Fraction(3, 50)
        case8_proof = lambda x: 0 < x <= Fraction(1, 25)

        # Check the endpoint conventions and the overlap explicitly.
        self.assertTrue(case7(Fraction(1, 25)))
        self.assertTrue(case8_table(Fraction(1, 25)))
        self.assertTrue(case8_table(Fraction(1, 20)))
        self.assertTrue(case7(Fraction(1, 20)))
        self.assertFalse(case8_proof(Fraction(1, 20)))
        self.assertFalse(case8_proof(Fraction(3, 50)))
        self.assertTrue(case7(Fraction(3, 50)))
        self.assertFalse(case7(Fraction(7, 50)))
        self.assertFalse(case8_table(Fraction(0)))

        # Rational representatives in each subinterval check the union
        # (Case 8 proof range) U (Case 7 range) covers (0, 0.14); these proof
        # ranges overlap only at 0.04.  The wider table ranges overlap on
        # [0.04, 0.06), but the test does not conflate those two statements.
        points = (Fraction(1, 100), Fraction(1, 25), Fraction(1, 20),
                  Fraction(3, 50), Fraction(1, 10), Fraction(139, 1000))
        for x in points:
            self.assertTrue(case8_proof(x) or case7(x), msg=x)

    def test_min_cap_inactive_criterion_exact_rational_example(self):
        # Write c=12/11-epsilon and u=log(log(q)).  For q>e^e,
        # A<=B is equivalent to u >= lambda_1**(-3*c).  Pick epsilon=1/11,
        # hence c=1, and lambda_1=1/25 to make the critical value exact.
        lam = Fraction(1, 25)
        c = Fraction(1)
        critical_u = lam ** (-3 * c)
        self.assertEqual(critical_u, Fraction(15625))
        self.assertFalse(Fraction(15624) >= critical_u)
        self.assertTrue(critical_u >= critical_u)
        self.assertTrue(Fraction(15626) >= critical_u)

        # The condition is not automatic on 0 < lambda_1 <= 0.04:
        # decreasing lambda_1 makes the required u threshold larger.
        self.assertGreater(Fraction(1, 100) ** (-3 * c), critical_u)

    def test_min_cap_threshold_lambda_and_coefficient_boundary(self):
        # The exponent v=lambda^(-3c) is the quantity inside the outer
        # double exponential q0=exp(exp(v)).  These exact rational cases check
        # the sign/domain boundaries without numerically evaluating exp.
        self.assertEqual(Fraction(1) ** (-3 * Fraction(7, 5)), 1)
        self.assertEqual(Fraction(25) ** (-3 * Fraction(0)), 1)
        self.assertEqual(Fraction(2) ** (-3), Fraction(1, 8))
        # For lambda>1,c>0, A<0 and v<1, so e<q0<e^e.  The usual Case 8
        # restriction q>e^e then lies wholly past the cap threshold.
        v = Fraction(1, 8)
        self.assertGreater(v, 0)
        self.assertLess(v, 1)

    def test_combining_min_cap_with_fixed_table_floor(self):
        # If one source supplies min(A,B) and a table supplies L, their
        # combined lower bound is max(min(A,B), L). It equals max(A,L) iff
        # A<=L or B>=A. Check this algebraic identity on a rational grid.
        levels = tuple(Fraction(k, 2) for k in range(0, 11))
        for A in levels:
            for B in levels:
                for L in levels:
                    combined = max(min(A, B), L)
                    target = max(A, L)
                    self.assertEqual(combined == target,
                                      A <= L or B >= A,
                                      msg=(A, B, L, combined, target))

    def test_min_cap_saturation_boundary_and_strict_failure_case(self):
        # Exact iff boundary: A=L saturates for all B; B=A saturates for all L.
        A = Fraction(7, 3)
        for B in (Fraction(-5), Fraction(0), Fraction(9)):
            self.assertEqual(max(min(A, B), A), max(A, A))
        for L in (Fraction(-2), Fraction(0), Fraction(4)):
            self.assertEqual(max(min(A, A), L), max(A, L))

        # In the strict complementary region A>L and B<A, equality fails.
        L, B = Fraction(1), Fraction(2)
        self.assertLess(L, A)
        self.assertLess(B, A)
        self.assertLess(max(min(A, B), L), max(A, L))


if __name__ == "__main__":
    unittest.main()
