"""Integrity and text-anchor checks for the preserved Heath-Brown source.

This guards the local citation artifact and transcription anchors only; it
does not verify the cited analytic proof or its transfer to Pintz II.
"""
from hashlib import sha256
from decimal import Decimal
from fractions import Fraction
from math import factorial
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "references" / "sources"


def _exp_rational_bounds(x, terms=50):
    """Return rational lower/upper bounds for exp(x), for 0 < x < terms+2."""
    if (not isinstance(x, Fraction) or x <= 0 or terms < 0
            or x >= terms + 2):
        raise ValueError(
            "require a positive Fraction, nonnegative terms, and x < terms+2")
    partial = sum((x ** k / factorial(k) for k in range(terms + 1)),
                  Fraction(0))
    first_tail = x ** (terms + 1) / factorial(terms + 1)
    ratio_bound = x / (terms + 2)
    upper = partial + first_tail / (1 - ratio_bound)
    return partial, upper


def _log_rational_bounds(y, terms=12):
    """Return exact rational bounds for log(y), y>0, by range reduction."""
    if not isinstance(y, Fraction) or y <= 0 or terms < 0:
        raise ValueError("require a positive Fraction and nonnegative terms")

    def unit_interval_bounds(z):
        # log((1+z)/(1-z)) = 2 sum_{k>=0} z^(2k+1)/(2k+1).
        partial = 2 * sum(
            (z ** (2 * k + 1) / (2 * k + 1) for k in range(terms + 1)),
            Fraction(0))
        exponent = 2 * terms + 3
        tail = 2 * z ** exponent / (exponent * (1 - z * z))
        return partial, partial + tail

    # Choose m so s=y/2**m belongs to [1,2), hence its atanh parameter
    # (s-1)/(s+1) is in [0,1/3).  The same series bounds log(2).
    s, m = y, 0
    while s < 1:
        s *= 2
        m -= 1
    while s >= 2:
        s /= 2
        m += 1
    s_lower, s_upper = unit_interval_bounds((s - 1) / (s + 1))
    log2_lower, log2_upper = unit_interval_bounds(Fraction(1, 3))
    if m >= 0:
        return (m * log2_lower + s_lower,
                m * log2_upper + s_upper)
    return (m * log2_upper + s_lower,
            m * log2_lower + s_upper)


class Case8SourceRecordTests(unittest.TestCase):
    def test_preserved_pdf_hash_and_table_anchors(self):
        pdf = SOURCE_DIR / "heath-brown-1992-linnik.pdf"
        text = SOURCE_DIR / "heath-brown-1992-linnik.txt"
        self.assertEqual(
            sha256(pdf.read_bytes()).hexdigest().upper(),
            "365DEE4A7E32EBC5963C3C0EECFA266C226486BC54F487F13497B190219EF0BB",
        )
        extracted = text.read_text(encoding="utf-8")
        self.assertIn("Table 2: λ′ for realχ1 and ρ1", extracted)
        self.assertIn("Table 5: λ2 for realχ1 and ρ1", extracted)
        self.assertIn("0.04 0.94 3.96 3.511", extracted)
        self.assertIn("0.040 1.025 7.06 6.43", extracted)
        for row in (
                "0.05 0.93 3.67 3.268", "0.06 0.92 3.44 3.069",
                "0.08 0.90 3.08 2.755", "0.10 0.89 2.83 2.511",
                "0.12 0.88 2.612 2.313", "0.14 0.86 2.421 2.144",
                "0.16 0.85 2.257 1.999", "0.18 0.84 2.111 1.870",
                "0.20 0.83 1.985 1.755"):
            self.assertIn(row, extracted)
        self.assertIn("the estimates of this section have not been proved", extracted)
        self.assertIn("extremely small values ofλ1", extracted)

    def test_lemma85_text_anchor_separates_psi_phi_and_epsilon(self):
        extracted = (SOURCE_DIR / "heath-brown-1992-linnik.txt").read_text(
            encoding="utf-8")
        paragraph = extracted[extracted.index("Lemma 8.5"):
                              extracted.index("Lemma 8.6")]
        # The text layer concatenates simple fractions.  Record the printed
        # token strings, but do not claim this test itself visually verifies
        # their fraction bars or the analytic statement.
        self.assertIn("φ(χ1) = 14", extracted)
        self.assertIn("f (0)( 1124 + ε)", paragraph)
        self.assertIn("ψ = 12 φ(χ1)", extracted)
        self.assertIn("1124", extracted[extracted.index("Lemma 8.5"):])
        self.assertIn("97216", extracted)

    def test_phi_weight_arithmetic_reproduces_eleven_over_twenty_four(self):
        # Arithmetic cross-check only: with weights 1/2,1/2,1/4,1/4,
        # phi(chi_1)=1/4, and the other three phi-values bounded by 1/3,
        # the displayed upper bound is exactly 11/24.
        psi_upper = (Fraction(1, 2) * Fraction(1, 4)
                     + (Fraction(1, 2) + Fraction(1, 4) + Fraction(1, 4))
                     * Fraction(1, 3))
        self.assertEqual(psi_upper, Fraction(11, 24))
        weights = (Fraction(1, 2), Fraction(1, 2),
                   Fraction(1, 4), Fraction(1, 4))
        phi_max = (Fraction(1, 4), Fraction(1, 3),
                   Fraction(1, 3), Fraction(1, 3))
        phi_one_lower = (Fraction(1, 4), Fraction(1, 4),
                         Fraction(1, 3), Fraction(1, 3))
        psi_at_max = sum(w * phi for w, phi in zip(weights, phi_max))
        psi_lower_one = sum(w * phi for w, phi in zip(weights, phi_one_lower))
        self.assertEqual(psi_at_max, Fraction(11, 24))
        self.assertEqual(psi_at_max - psi_lower_one, Fraction(1, 24))
        self.assertLess(psi_lower_one, Fraction(11, 24))
        # Under these positive weights, equality requires all three bounded
        # phi terms to attain 1/3; reducing any one term by d creates slack
        # exactly equal to its coefficient times d.
        d = Fraction(1, 12)
        for index in (1, 2, 3):
            with self.subTest(phi_index=index):
                lowered = list(phi_max)
                lowered[index] -= d
                psi_lowered = sum(w * phi for w, phi in zip(weights, lowered))
                self.assertEqual(psi_at_max - psi_lowered, weights[index] * d)

    def test_extended_printed_table5_rows_have_positive_endpoint_margin(self):
        # Finite transcription/arithmetic audit only.  For each adjacent pair
        # through b=.20, the later row's printed lambda_2 exceeds a certified
        # rational upper bound for A0 at the earlier endpoint.  Conditional on
        # a uniform row floor for all lambda_1<=b, this handles (a,b]; it does
        # not establish that row quantifier or any zero-free input.
        rows = (
            ("0.010", "5.68"), ("0.015", "5.18"),
            ("0.020", "4.83"), ("0.03", "4.33"),
            ("0.04", "3.96"), ("0.05", "3.67"),
            ("0.06", "3.44"), ("0.08", "3.08"),
            ("0.10", "2.83"), ("0.12", "2.612"),
            ("0.14", "2.421"), ("0.16", "2.257"),
            ("0.18", "2.111"), ("0.20", "1.985"),
        )
        margins = []
        for (left, _), (_, printed) in zip(rows, rows[1:]):
            with self.subTest(left=left):
                upper_a0 = Fraction(12, 11) * _log_rational_bounds(
                    1 / Fraction(left), terms=12)[1]
                margin = Fraction(printed) - upper_a0
                self.assertGreater(margin, 0)
                margins.append(margin)
        # The tightest printed adjacent comparison is .06 -> .08; even its
        # exact rational certificate exceeds 0.01.
        self.assertGreater(min(margins), Fraction(1, 100))

    def test_extended_adjacent_margin_minimum_is_the_printed_006_to_008_pair(self):
        rows = (
            ("0.010", "5.68"), ("0.015", "5.18"),
            ("0.020", "4.83"), ("0.03", "4.33"),
            ("0.04", "3.96"), ("0.05", "3.67"),
            ("0.06", "3.44"), ("0.08", "3.08"),
            ("0.10", "2.83"), ("0.12", "2.612"),
            ("0.14", "2.421"), ("0.16", "2.257"),
            ("0.18", "2.111"), ("0.20", "1.985"),
        )
        margins = []
        for (left, _), (_, printed) in zip(rows, rows[1:]):
            upper_a0 = Fraction(12, 11) * _log_rational_bounds(
                1 / Fraction(left), terms=12)[1]
            margins.append((Fraction(printed) - upper_a0, left))
        minimum, left = min(margins)
        self.assertEqual(left, "0.06")
        self.assertGreater(minimum, Fraction(1, 100))
        self.assertLess(minimum, Fraction(11, 1000))

    def test_full_table_margin_survives_hypothetical_lambda2_rounding_only(self):
        # Conditional sensitivity check: if each printed lambda_2 is a nearest
        # two-decimal value with absolute error <=.005, while printed lambda_1
        # endpoints are exact, the weakest certified margin still exceeds
        # .01-.005=.005.  The source does not establish this rounding model.
        rows = (
            ("0.010", "5.68"), ("0.015", "5.18"),
            ("0.020", "4.83"), ("0.03", "4.33"),
            ("0.04", "3.96"), ("0.05", "3.67"),
            ("0.06", "3.44"), ("0.08", "3.08"),
            ("0.10", "2.83"), ("0.12", "2.612"),
            ("0.14", "2.421"), ("0.16", "2.257"),
            ("0.18", "2.111"), ("0.20", "1.985"),
        )
        margins = []
        for (left, _), (_, printed) in zip(rows, rows[1:]):
            upper_a0 = Fraction(12, 11) * _log_rational_bounds(
                1 / Fraction(left), terms=12)[1]
            margins.append(Fraction(printed) - upper_a0)
        hypothetical_floor_error = Fraction(1, 200)
        self.assertGreater(min(margins), Fraction(1, 100))
        self.assertGreater(min(margins) - hypothetical_floor_error, 0)

    def test_full_table_uniform_floor_loss_budget_is_more_than_one_hundredth(self):
        # For each row after the first, compute a certified budget p-U where
        # U>A0(a).  All budgets exceed .01, so a hypothetical common downward
        # floor error delta<=.01 leaves strict endpoint separation, with the
        # displayed lambda_1 endpoints held exact.  No such source error bound
        # or endpoint exactness is asserted by this test.
        rows = (
            ("0.010", "5.68"), ("0.015", "5.18"),
            ("0.020", "4.83"), ("0.03", "4.33"),
            ("0.04", "3.96"), ("0.05", "3.67"),
            ("0.06", "3.44"), ("0.08", "3.08"),
            ("0.10", "2.83"), ("0.12", "2.612"),
            ("0.14", "2.421"), ("0.16", "2.257"),
            ("0.18", "2.111"), ("0.20", "1.985"),
        )
        delta = Fraction(1, 100)
        budgets = []
        for (left, _), (_, printed) in zip(rows, rows[1:]):
            U = Fraction(12, 11) * _log_rational_bounds(
                1 / Fraction(left), terms=12)[1]
            budget = Fraction(printed) - U
            self.assertGreater(budget, delta)
            self.assertGreater(Fraction(printed) - delta, U)
            budgets.append(budget)
        self.assertEqual(len(budgets), 13)

    def test_left_endpoint_rounding_can_exceed_printed_comparison_margin(self):
        # If the displayed .06 endpoint were only a nearest-.01 value, .055
        # could be the actual left endpoint.  The resulting increase in A0
        # is (12/11)log(12/11), far larger than the .06 -> .08 printed margin.
        # Bound it by exact rational atanh certificates, not float arithmetic.
        _, log_upper = _log_rational_bounds(Fraction(12, 11), terms=12)
        log_lower, _ = _log_rational_bounds(Fraction(12, 11), terms=12)
        endpoint_drift_lower = Fraction(12, 11) * log_lower
        endpoint_drift_upper = Fraction(12, 11) * log_upper
        self.assertGreater(endpoint_drift_lower, Fraction(9492150, 10 ** 8))
        self.assertLess(endpoint_drift_upper, Fraction(9492151, 10 ** 8))
        self.assertGreater(endpoint_drift_lower, Fraction(9, 100))
        self.assertLess(endpoint_drift_upper, Fraction(1, 10))
        printed_pair_margin = Fraction("3.08") - Fraction(12, 11) * (
            _log_rational_bounds(Fraction(50, 3), terms=12)[1])
        self.assertGreater(printed_pair_margin,
                           Fraction(1082467262, 10 ** 11))
        self.assertLess(printed_pair_margin,
                        Fraction(1082467263, 10 ** 11))
        self.assertGreater(printed_pair_margin, 0)
        self.assertLess(printed_pair_margin, Fraction(11, 1000))
        self.assertGreater(endpoint_drift_lower, printed_pair_margin)

    def test_assumed_row_floor_passes_adjacent_band_by_monotonicity(self):
        # Conditional endpoint propagation: if a row floor L >= A0(a),
        # then A0(x)<L for every a<x<=b, since A0 strictly decreases.
        # Here L is a printed rational stand-in, not a certified zero bound.
        a, b, floor = Fraction(3, 50), Fraction(2, 25), Fraction("3.08")
        _, endpoint_log_upper = _log_rational_bounds(1 / a, terms=12)
        endpoint_a0_upper = Fraction(12, 11) * endpoint_log_upper
        self.assertGreater(floor, endpoint_a0_upper)
        midpoint = (a + b) / 2
        _, midpoint_log_lower = _log_rational_bounds(1 / midpoint, terms=12)
        midpoint_a0_lower = Fraction(12, 11) * midpoint_log_lower
        self.assertLess(midpoint_a0_lower, floor)

    def test_printed_table5_rows_cover_adjacent_endpoint_comparisons(self):
        # Finite decimal transcription check only.  If row b is an interval
        # lower bound on lambda_2 for lambda_1 <= b, then on (a,b] it suffices
        # that this row's lambda_2 exceed A0(a), where
        # A0(x)=(12/11)log(1/x) decreases with x.  The displayed decimals
        # pass these endpoint comparisons; the test does not prove the table's
        # interval quantifiers, rounding, or analytic transfer.
        rows = (
            ("0.010", "5.68", "5.023"),
            ("0.015", "5.18", "4.581"),
            ("0.020", "4.83", "4.267"),
            ("0.03", "4.33", "3.825"),
            ("0.04", "3.96", "3.511"),
        )
        for endpoint, lambda2, displayed_log in rows:
            with self.subTest(endpoint=endpoint):
                self.assertGreater(Decimal(lambda2), Decimal(displayed_log))
        for lower, upper in zip(rows, rows[1:]):
            lower_endpoint, _, lower_log = lower
            upper_endpoint, upper_lambda2, _ = upper
            with self.subTest(interval=(lower_endpoint, upper_endpoint)):
                self.assertGreater(Decimal(upper_lambda2), Decimal(lower_log))

    def test_rational_log_certificates_verify_actual_endpoint_inequalities(self):
        # This removes reliance on the table's last-column transcription for
        # these four comparisons.  The lambda_2 inputs remain printed decimals,
        # not certified outward bounds from Heath-Brown's analytic argument.
        checks = (
            ("5.18", Fraction(100), 5023822021078, "0.156177978922"),
            ("4.83", Fraction(200, 3), 4581496448597, "0.248503551403"),
            ("4.33", Fraction(50), 4267661460468, "0.062338539532"),
            ("3.96", Fraction(100, 3), 3825335887986, "0.134664112014"),
        )
        certified_margin_lowers = []
        for (printed_lambda2, reciprocal_endpoint, upper_certificate,
             margin_lower) in checks:
            with self.subTest(endpoint=reciprocal_endpoint):
                lower_log, upper_log = _log_rational_bounds(
                    reciprocal_endpoint, terms=12)
                lower_a0 = Fraction(12, 11) * lower_log
                upper_a0 = Fraction(12, 11) * upper_log
                self.assertLess(lower_a0, upper_a0)
                self.assertLess(upper_a0, Fraction(upper_certificate, 10 ** 12))
                self.assertGreater(Fraction(printed_lambda2), upper_a0)
                margin_lower = Fraction(margin_lower)
                self.assertEqual(
                    Fraction(printed_lambda2)
                    - Fraction(upper_certificate, 10 ** 12), margin_lower)
                self.assertGreater(Fraction(printed_lambda2) - upper_a0,
                                   margin_lower)
                certified_margin_lowers.append(margin_lower)
        self.assertEqual(min(certified_margin_lowers), Fraction("0.062338539532"))

        # On each assigned band, its row floor L dominates A0 throughout:
        # the first band has A0<=5.68 exactly; the other bands use the
        # certified upper endpoint bounds above.  Thus max(min(A,B),L)=L
        # for every B, and also max(A,L)=L, on this finite conditional cover.
        row_floors = tuple(map(Fraction, ("5.68", "5.18", "4.83", "4.33", "3.96")))
        a_upper_bounds = (
            Fraction("5.68"),
            Fraction(5023822021078, 10 ** 12),
            Fraction(4581496448597, 10 ** 12),
            Fraction(4267661460468, 10 ** 12),
            Fraction(3825335887986, 10 ** 12),
        )
        for floor, a_upper in zip(row_floors, a_upper_bounds):
            self.assertGreaterEqual(floor, a_upper)
            for A in (Fraction(0), a_upper / 2, a_upper):
                for B in (Fraction(0), A, floor + 1):
                    self.assertEqual(max(min(A, B), floor), floor)
                    self.assertEqual(max(A, floor), floor)
        # The theorem's positive epsilon makes its coefficient strictly
        # smaller than 12/11; at the exact first cutoff this gives A<L even
        # though A0=L there.  This checks one rational epsilon instance only.
        epsilon = Fraction(1, 100)
        coefficient = Fraction(12, 11) - epsilon
        self.assertGreater(coefficient, 0)
        self.assertLess(coefficient * Fraction(781, 150), Fraction("5.68"))
        with self.assertRaises(ValueError):
            _log_rational_bounds(Fraction(0))
        half_lower, half_upper = _log_rational_bounds(Fraction(1, 2))
        two_lower, two_upper = _log_rational_bounds(Fraction(2))
        self.assertEqual((half_lower, half_upper),
                         (-two_upper, -two_lower))

    def test_row_lower_bound_error_budget_has_inclusive_sufficient_endpoint(self):
        # Let p be the printed row value, U a rational number with A0<U,
        # and suppose the actual row lower bound ell satisfies ell>=p-delta.
        # Then delta<=p-U suffices: ell>=U>A0.  The data are exact rational
        # inputs; no actual error estimate for the printed row is asserted.
        checks = (
            ("5.18", Fraction(100), 5023822021078),
            ("4.83", Fraction(200, 3), 4581496448597),
            ("4.33", Fraction(50), 4267661460468),
            ("3.96", Fraction(100, 3), 3825335887986),
        )
        budget_lowers = []
        for printed, reciprocal_endpoint, upper_certificate in checks:
            with self.subTest(endpoint=reciprocal_endpoint):
                _, log_upper = _log_rational_bounds(
                    reciprocal_endpoint, terms=12)
                a0_upper = Fraction(12, 11) * log_upper
                U = Fraction(upper_certificate, 10 ** 12)
                p = Fraction(printed)
                budget = p - U
                self.assertGreater(U, a0_upper)
                self.assertGreater(budget, 0)
                # At the full inclusive budget, ell>=U>A0 still gives strict
                # endpoint separation; at half the budget it has slack.
                self.assertEqual(p - budget, U)
                self.assertGreater(p - budget, a0_upper)
                self.assertGreater(p - budget / 2, a0_upper)
                budget_lowers.append(budget)
        self.assertEqual(min(budget_lowers), Fraction("0.062338539532"))
        common_budget = min(budget_lowers)
        self.assertTrue(all(
            Fraction(printed) - common_budget >= Fraction(upper_certificate, 10 ** 12)
            for printed, _, upper_certificate in checks
        ))
        # Exceeding one budget only invalidates this sufficient certificate;
        # it does not disprove the desired inequality.  A witness ell=U is
        # still above A0, even though p-delta<U for delta>p-U.
        printed, reciprocal_endpoint, upper_certificate = checks[2]
        U = Fraction(upper_certificate, 10 ** 12)
        _, log_upper = _log_rational_bounds(reciprocal_endpoint, terms=12)
        self.assertGreater(U, Fraction(12, 11) * log_upper)
        over_budget = Fraction(printed) - U + Fraction(1, 1000)
        self.assertLess(Fraction(printed) - over_budget, U)

    def test_nonuniform_row_budgets_are_endpoint_specific(self):
        # Each row may carry its own certified loss; the common loss must be
        # bounded by the smallest row budget.  This is a finite arithmetic
        # check, not an estimate of any Heath--Brown rounding error.
        checks = (
            ("5.18", 5023822021078),
            ("4.83", 4581496448597),
            ("4.33", 4267661460468),
            ("3.96", 3825335887986),
        )
        budgets = tuple(
            Fraction(p) - Fraction(U, 10 ** 12)
            for p, U in checks)
        self.assertEqual(budgets[2], Fraction("0.062338539532"))
        common = min(budgets)
        for (printed, upper_certificate), row_budget in zip(checks, budgets):
            with self.subTest(printed=printed):
                U = Fraction(upper_certificate, 10 ** 12)
                self.assertEqual(Fraction(printed) - row_budget, U)
                self.assertLessEqual(common, row_budget)

    def test_first_row_cutoff_error_budget_requires_strict_endpoint(self):
        # At cutoff x=exp(-t0), t0=781/150, A0 equals the printed floor.
        # For positive epsilon the coefficient reduces A by epsilon*t0.
        # A loss equal to that amount preserves only a non-strict comparison.
        t0, p = Fraction(781, 150), Fraction("5.68")
        self.assertEqual(Fraction(12, 11) * t0, p)
        for epsilon in (Fraction(1, 10000), Fraction(1, 100), Fraction(1)):
            with self.subTest(epsilon=epsilon):
                A = (Fraction(12, 11) - epsilon) * t0
                budget = epsilon * t0
                self.assertGreater(A, 0)
                self.assertEqual(p - A, budget)
                self.assertGreater(p - budget / 2, A)
                self.assertEqual(p - budget, A)
                # A loss over budget does not guarantee failure of the true
                # floor, but the lower estimate alone can then fall below A.
                self.assertLess(p - 2 * budget, A)

    def test_first_row_budget_propagates_over_entire_cutoff_band(self):
        # Put t=log(1/lambda_1).  On the first band, 0<t<=t0, so the
        # maximum of A=(12/11-epsilon)t is at t0.  A uniform loss strictly
        # below epsilon*t0 therefore gives ell>A throughout the band.
        t0, p = Fraction(781, 150), Fraction("5.68")
        _, log100_upper = _log_rational_bounds(Fraction(100), terms=12)
        for epsilon in (Fraction(1, 10000), Fraction(1, 100)):
            c = Fraction(12, 11) - epsilon
            budget = epsilon * t0
            delta = budget / 2
            with self.subTest(epsilon=epsilon):
                interior_t = t0 - Fraction(1, 10)
                self.assertGreater(interior_t, log100_upper)
                for t in (interior_t, t0):
                    A = c * t
                    ell_lower = p - delta
                    self.assertGreater(ell_lower, A)
                self.assertEqual(c * t0 + budget, p)

    def test_uniform_loss_and_positive_epsilon_joint_budget(self):
        # For all five finite bands together, the first-band margin is
        # epsilon*t0 while each later band has an A0 endpoint margin m_i.
        # A uniform delta smaller than their minimum suffices for strictness.
        t0 = Fraction(781, 150)
        later_margins = tuple(map(Fraction, (
            "0.156177978922", "0.248503551403",
            "0.062338539532", "0.134664112014")))
        common_later_budget = min(later_margins)
        for epsilon, delta in (
                (Fraction(1, 100), Fraction(1, 1000)),
                (Fraction(1, 100), Fraction(1, 20)),
                (Fraction(1, 1000), Fraction(1, 1000))):
            with self.subTest(epsilon=epsilon, delta=delta):
                first_margin = epsilon * t0
                self.assertGreater(Fraction(12, 11) - epsilon, 0)
                self.assertLess(delta, first_margin)
                self.assertLessEqual(delta, common_later_budget)
                self.assertGreater(Fraction("5.68") - delta,
                                   (Fraction(12, 11) - epsilon) * t0)
                for p, endpoint_margin in zip(
                        (Fraction("5.18"), Fraction("4.83"),
                         Fraction("4.33"), Fraction("3.96")),
                        later_margins):
                    self.assertGreater(p - delta, p - endpoint_margin)

        # At the first-band budget boundary, the cutoff itself is equality
        # even when the same loss is comfortably below every later-band cap.
        epsilon = Fraction(1, 1000)
        first_budget = epsilon * t0
        later_cap = Fraction("0.062338539532")
        self.assertLess(first_budget, later_cap)
        self.assertEqual(Fraction("5.68") - first_budget,
                         (Fraction(12, 11) - epsilon) * t0)

    def test_nondecreasing_endpoint_sign_does_not_exclude_flat_zero_segment(self):
        # H is nondecreasing, but H(s)=0 and H(y)>=0 do not imply y>=s.
        H = lambda y: max(Fraction(0), y - 1)
        s, y = Fraction(1), Fraction(1, 2)
        self.assertLess(y, s)
        self.assertLessEqual(H(s), 0)
        self.assertGreaterEqual(H(y), 0)
        # A strict sign at s, or strict increase throughout the excluded
        # range, is what rules out such a smaller admissible y.
        strict_H = lambda x: x - s
        self.assertEqual(strict_H(s), 0)
        self.assertLess(strict_H(y), 0)

    def test_perturbation_subtracts_baseline_constant(self):
        # K is a toy constant, NOT a transcription of Lemma 8.5.
        D, F0, f0 = Fraction(2), Fraction(3), Fraction(4)
        K, eta = Fraction(2, 5), Fraction(1, 100)
        baseline = D - F0 + K * f0
        perturbed = D - F0 + (K + eta) * f0
        self.assertEqual(perturbed - baseline, eta * f0)
        self.assertNotEqual(perturbed - baseline, (K + eta) * f0)

    def test_generic_endpoint_root_perturbation_bound_and_boundary(self):
        # Exact rational model H0(y)=m(y-r), whose derivative lower bound is
        # attained.  H_eta=H0+eta*c has root r-eta*c/m; test interior, closed
        # left-endpoint equality, and the no-root witness beyond the budget.
        r, d, m, c = Fraction(5), Fraction(2), Fraction(3), Fraction(2)
        budget = m * d
        for eta in (Fraction(0), Fraction(1, 2), Fraction(3), Fraction(7, 2)):
            shift = eta * c
            with self.subTest(eta=eta):
                if shift <= budget:
                    root = r - shift / m
                    self.assertGreaterEqual(root, r - d)
                    self.assertLessEqual(root, r)
                    self.assertEqual(m * (root - r) + shift, 0)
                else:
                    left_value = m * ((r - d) - r) + shift
                    self.assertGreater(left_value, 0)

        # For a strictly increasing H_eta with H_eta(r)>=0, a root on the
        # closed interval exists exactly when the left endpoint is <=0.
        q = Fraction(7)  # exceeds the uniform certificate m*d=6
        slow_left = m * ((r - d) - r) + q
        fast_left = 2 * m * ((r - d) - r) + q
        self.assertGreater(slow_left, 0)  # no root for slope exactly m
        self.assertLess(fast_left, 0)     # but a steeper admissible function can
        fast_root = r - q / (2 * m)
        self.assertGreaterEqual(fast_root, r - d)
        self.assertEqual(2 * m * (fast_root - r) + q, 0)

    def test_root_perturbation_needs_a_derivative_lower_bound(self):
        # Without H0' >= m, H0(r)=0 alone does not control root displacement.
        # H0(y)=(y-r)^3 has a unique increasing zero, but its derivative
        # vanishes at r and a constant perturbation moves the root by a cube
        # root rather than by eta*c/m for any fixed positive m near r.
        r, eta, c = Fraction(0), Fraction(1, 1000), Fraction(1)
        shifted_root = -Fraction(1, 10)
        self.assertEqual(shifted_root ** 3 + eta * c, 0)
        for m in (Fraction(1), Fraction(1, 10), Fraction(1, 100)):
            self.assertLessEqual((shifted_root - r) * m, -eta * c)
        # The cubic derivative has infimum zero on any interval containing r;
        # this is why the preceding linear-style displacement certificate
        # cannot be invoked from monotonicity alone.
        self.assertEqual(3 * r * r, 0)

    def test_variable_root_perturbation_requires_derivative_control(self):
        # Safe variable perturbation: H0'=2, eta*c'=1/40, c in [1,5/4].
        # The unique root and displacement bound are exact rationals.
        eta = Fraction(1, 10)
        root = Fraction(76, 81)
        H0_at_root = 2 * (root - 1)
        c_at_root = 1 + root / 4
        self.assertEqual(H0_at_root + eta * c_at_root, 0)
        self.assertLessEqual(abs(eta * Fraction(1, 4)), Fraction(2) - 1)
        self.assertLessEqual(eta * Fraction(5, 4), Fraction(2))
        self.assertGreaterEqual(Fraction(2) - eta * Fraction(1, 4), 1)
        self.assertLess(2 * (Fraction(0) - 1) + eta, 0)
        self.assertGreater(eta * Fraction(5, 4), 0)
        displacement = 1 - root
        bound = eta * Fraction(5, 4) / 2
        self.assertLessEqual(displacement, bound)

        # Variable perturbation at the inclusive endpoint budget need not put
        # the root at the left endpoint when the envelope C is non-sharp.
        boundary_eta, C = Fraction(2), Fraction(1)
        boundary_root = Fraction(4, 5)
        boundary_c = boundary_root / 4
        self.assertEqual(2 * (boundary_root - 1)
                         + boundary_eta * boundary_c, 0)
        self.assertEqual(boundary_eta * C, Fraction(2))
        self.assertGreater(boundary_root, 0)

        # The derivative-control bound may be attained: eta*c'=-1, so
        # H_eta'=2-1=1, and the endpoint root remains unique.
        left_root = Fraction(0)
        c_left_model = 1 - left_root / 2
        self.assertEqual(2 * (left_root - 1) + boundary_eta * c_left_model, 0)
        self.assertEqual(2 + boundary_eta * Fraction(-1, 2), 1)

        # Without derivative control uniqueness fails despite c>=0, c<=1,
        # eta*C=md, and endpoint signs: H=(y-1)+4y(1-y) has two roots.
        roots = (Fraction(1, 4), Fraction(1))
        for y in roots:
            H = (y - 1) + 4 * y * (1 - y)
            self.assertEqual(H, 0)

    def test_finite_row_coverage_classification_to_rational_cutoff_bracket(self):
        # Conditional on the method-based reading that row b applies uniformly
        # for lambda_1 <= b, the .01 row reaches the exact cutoff
        # exp(-781/150); the next four rows cover adjacent half-open bands.
        # At the cutoff A0 equals the printed 5.68, so strict positivity of a
        # margin would require the open endpoint there (or extra table margin).
        # Together these are a finite classification of [cutoff, .04], not a
        # certification of the analytic table quantifiers or printed rounding.
        endpoints = tuple(map(Fraction, (
            "0.01", "0.015", "0.02", "0.03", "0.04")))
        bands = ((None, endpoints[0]),) + tuple(
            (endpoints[i - 1], endpoints[i])
            for i in range(1, len(endpoints)))
        self.assertEqual(bands, (
            (None, Fraction(1, 100)),
            (Fraction(1, 100), Fraction(3, 200)),
            (Fraction(3, 200), Fraction(1, 50)),
            (Fraction(1, 50), Fraction(3, 100)),
            (Fraction(3, 100), Fraction(1, 25)),
        ))
        for left, right in zip(bands, bands[1:]):
            self.assertEqual(left[1], right[0])
        cutoff_lower, cutoff_upper = Fraction(27, 5000), Fraction(11, 2000)
        self.assertLess(cutoff_lower, cutoff_upper)
        self.assertLess(cutoff_lower, endpoints[0])
        self.assertLess(cutoff_upper, endpoints[0])
        # The exact cutoff lies in (.0054,.0055), and the finite row bands
        # continue from it through .04 with no gap; the lower endpoint is
        # equality for the displayed numbers, not a certified strict margin.
        adjacent_margins = tuple(
            Decimal(upper[1]) - Decimal(lower[2])
            for lower, upper in zip(
                ((".010", "5.68", "5.023"),
                 (".015", "5.18", "4.581"),
                 (".020", "4.83", "4.267"),
                 (".03", "4.33", "3.825")),
                ((".015", "5.18", "4.581"),
                 (".020", "4.83", "4.267"),
                 (".03", "4.33", "3.825"),
                 (".04", "3.96", "3.511"))))
        self.assertEqual(adjacent_margins, tuple(map(
            Decimal, (".157", ".249", ".063", ".135"))))
        self.assertEqual(min(adjacent_margins), Decimal(".063"))

    def test_lower_limit_from_point_zero_one_row_is_rationally_bracketed(self):
        # The .01 row has lambda_2=5.68.  The simple sufficient condition
        # (12/11)log(1/lambda_1) <= 5.68 is exactly
        # lambda_1 >= exp(-5.68*11/12)=exp(-781/150).
        # Bound this cutoff using the Taylor series with a geometric bound
        # for its positive tail; no floating-point logarithms are used.
        x = Fraction(781, 150)
        exp_lower, exp_upper = _exp_rational_bounds(x, terms=50)
        cutoff_lower = 1 / exp_upper
        cutoff_upper = 1 / exp_lower
        self.assertLess(Fraction(27, 5000), cutoff_lower)
        self.assertLess(cutoff_upper, Fraction(11, 2000))
        with self.assertRaises(ValueError):
            _exp_rational_bounds(Fraction(52), terms=50)


if __name__ == "__main__":
    unittest.main()
