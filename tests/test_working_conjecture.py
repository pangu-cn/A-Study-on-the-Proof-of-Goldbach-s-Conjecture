"""Toy checks for the §11.11 quantifiers; not analytic-number-theory evidence."""

import math
from fractions import Fraction
import unittest


def _is_finite_numeric(value):
    """Return whether ``value`` is finite without coercing huge integers."""
    try:
        return math.isfinite(value)
    except OverflowError:
        # ``math.isfinite`` may convert an enormous int to float first.  An
        # integer itself has no NaN/Inf values, so preserve it as finite.
        return isinstance(value, int) and not isinstance(value, bool)
    except (TypeError, ValueError):
        return False


def toy_star_sum(X, deltas, star_pairs):
    """Compute a finite toy analogue of W_m for selected zero pairs."""
    if not isinstance(X, int) or X <= 1:
        raise ValueError("X must be an integer greater than one")
    if any(delta < 0 for delta in deltas):
        raise ValueError("toy deltas must be nonnegative")
    return sum(X ** (-(deltas[i] + deltas[j])) for i, j in star_pairs)


def uniform_toy_bound(X, even_targets, deltas_by_target, star_pairs_by_target,
                     threshold):
    """Check one common-X block bound, allowing one fixed toy R per X."""
    values = {
        m: toy_star_sum(X, deltas_by_target[m], star_pairs_by_target[m])
        for m in even_targets
    }
    return max(values.values(), default=0.0) <= threshold, values


def validate_working_parameters(
    X, P, theta, epsilon, H, T, K, eta, targets,
    common_P_by_target=None, common_R_by_target=None,
    error=None, singular_scale=1.0,
    part_i_P0=None, part_i_epsilon=None,
):
    """Static toy validation of the §11.11 parameter quantifiers.

    This checks only strict inequalities, block membership, common-P/R
    bookkeeping, and the displayed error budget.  It does not evaluate any
    zero-density, major-arc, or minor-arc assertion.
    """
    errors = []
    warnings = []
    if not isinstance(X, int) or X <= 1:
        errors.append("X must be an integer greater than one")
        return False, errors, warnings
    for name, value in (
        ("P", P), ("theta", theta), ("epsilon", epsilon), ("H", H),
        ("T", T), ("eta", eta), ("singular_scale", singular_scale),
    ):
        try:
            if not _is_finite_numeric(value):
                errors.append(f"{name} must be finite")
        except (TypeError, ValueError):
            errors.append(f"{name} must be numeric")
    if error is not None:
        try:
            if not _is_finite_numeric(error):
                errors.append("error must be finite")
        except (TypeError, ValueError):
            errors.append("error must be numeric")
    if errors:
        return False, errors, warnings
    if (part_i_P0 is None) != (part_i_epsilon is None):
        errors.append("Part I P0 and epsilon_I must be supplied together")
    if part_i_P0 is not None:
        part_i_valid = True
        for name, value in (("Part I P0", part_i_P0),
                            ("Part I epsilon_I", part_i_epsilon)):
            if (isinstance(value, bool) or
                    not isinstance(value, (int, float)) or
                    not _is_finite_numeric(value)):
                errors.append(f"{name} must be finite numeric")
                part_i_valid = False
        if part_i_valid and (part_i_P0 <= 0 or part_i_epsilon <= 0):
            errors.append("Part I P0 and epsilon_I must be positive")
            part_i_valid = False
        if part_i_valid and (P <= 0 or not (math.log(part_i_P0)
                                            - part_i_epsilon * math.log(X)
                                            <= math.log(P)
                                            <= math.log(part_i_P0))):
            errors.append("P is outside the Part I toy window")
        if part_i_valid and not errors:
            part_i_lower_log = math.log(part_i_P0) - part_i_epsilon * math.log(X)
            part_ii_lower_log = (theta - epsilon) * math.log(X)
            part_upper_log = min(math.log(part_i_P0), theta * math.log(X))
            if max(part_i_lower_log, part_ii_lower_log) >= part_upper_log:
                warnings.append("Part I and Part II toy windows do not overlap")
    if epsilon <= 0:
        errors.append("epsilon must be positive")
    if not (epsilon < theta < 4 / 9 - epsilon):
        errors.append("theta must satisfy epsilon < theta < 4/9-epsilon")
    log_x = math.log(X)
    if P <= 0:
        errors.append("P must be positive")
    elif not ((theta - epsilon) * log_x < math.log(P) < theta * log_x):
        errors.append("P is outside the strict toy window")
    if H <= 0:
        errors.append("H must be positive")
    if T < 1 or T > math.sqrt(X):
        errors.append("T must satisfy 1 <= T <= sqrt(X)")
    if isinstance(K, bool) or not isinstance(K, int) or K <= 0:
        errors.append("K must be a positive integer")
    expected_eta = epsilon / (K ** 2) if isinstance(K, int) and K > 0 else None
    if expected_eta is not None and not math.isclose(
        eta, expected_eta, rel_tol=1e-12, abs_tol=1e-15
    ):
        errors.append("eta does not equal epsilon/K^2 in the toy budget")
    target_list = list(targets)
    for m in target_list:
        if not isinstance(m, int) or m % 2 or not (X / 2 <= m <= X):
            errors.append("targets must be even integers in [X/2, X]")
            break
    if not target_list:
        warnings.append("empty target block is not evidence for a theorem")

    if common_P_by_target is not None:
        if set(common_P_by_target) != set(target_list):
            errors.append("common P mapping must cover exactly the target block")
        p_values = list(common_P_by_target.values())
        if len({repr(value) for value in p_values}) > 1:
            errors.append("P changes across targets; it is not common on the block")
        if all(isinstance(value, (int, float)) and not isinstance(value, bool)
               for value in p_values):
            if any(not math.isclose(value, P, rel_tol=1e-12, abs_tol=1e-15)
                   for value in p_values):
                errors.append("common P mapping does not equal parameter P")
        elif p_values:
            warnings.append("common P labels are symbolic; numeric equality unchecked")
    if common_R_by_target is not None:
        if set(common_R_by_target) != set(target_list):
            errors.append("common R mapping must cover exactly the target block")
        r_values = list(common_R_by_target.values())
        if len({repr(value) for value in r_values}) > 1:
            errors.append("R changes across targets; it is not common on the block")
        for value in r_values:
            try:
                if K < len(value):
                    errors.append("K is smaller than the supplied toy R")
                    break
            except TypeError:
                warnings.append("toy R has no finite length; K condition unchecked")
                break
    if error is not None:
        if singular_scale <= 0:
            errors.append("singular_scale must be positive")
        elif error < 0 or error > epsilon * singular_scale / 4:
            errors.append("error exceeds the displayed epsilon/4 budget")
    return not errors, errors, warnings


def weighted_full_bad_mass(widths, bad_overlaps):
    """Return full-bad candidate mass and its supplied overlap budget."""
    if set(widths) != set(bad_overlaps):
        raise ValueError("width and overlap maps must have identical keys")
    if any(not isinstance(value, (int, float)) or
           isinstance(value, bool) or not _is_finite_numeric(value)
           for mapping in (widths, bad_overlaps)
           for value in mapping.values()):
        raise ValueError("widths and overlaps must be finite numeric values")
    if any(widths[m] < 0 or bad_overlaps[m] < 0
           or bad_overlaps[m] > widths[m] for m in widths):
        raise ValueError("overlaps must lie between zero and candidate widths")
    full_bad_mass = sum(widths[m] for m in widths
                        if bad_overlaps[m] >= widths[m])
    return full_bad_mass, sum(bad_overlaps.values())


def weighted_bad_count_bound(widths, bad_overlaps, delta_star):
    """Bound full-bad targets of width at least delta_star."""
    _, bad_budget = weighted_full_bad_mass(widths, bad_overlaps)
    if (isinstance(delta_star, bool) or
            not isinstance(delta_star, (int, float)) or
            not _is_finite_numeric(delta_star) or delta_star <= 0):
        raise ValueError("delta_star must be positive and finite")
    full_bad_count = sum(
        widths[m] >= delta_star and bad_overlaps[m] >= widths[m]
        for m in widths
    )
    return full_bad_count, bad_budget / delta_star


def toy_window_intersection(X, P0, epsilon_i, theta, epsilon,
                            shifted=False):
    """Return log endpoints for the Part I/II toy-window intersection.

    Part I is closed; Part II is open.  With shifted=True, the Part II
    interval is (X**(theta+epsilon), X**(theta+2*epsilon)), matching the
    (2.22) parameter shift.  This is only a static endpoint check.
    """
    values = (X, P0, epsilon_i, theta, epsilon)
    if not all(isinstance(value, (int, float)) and
               not isinstance(value, bool) and _is_finite_numeric(value)
               for value in values):
        raise ValueError("window parameters must be finite numeric")
    if X <= 1 or P0 <= 0 or epsilon_i <= 0 or epsilon <= 0:
        raise ValueError("window bases and epsilons must be positive")
    log_x = math.log(X)
    part_i_lower = math.log(P0) - epsilon_i * log_x
    part_i_upper = math.log(P0)
    if shifted:
        part_ii_lower = (theta + epsilon) * log_x
        part_ii_upper = (theta + 2 * epsilon) * log_x
    else:
        part_ii_lower = (theta - epsilon) * log_x
        part_ii_upper = theta * log_x
    lower = max(part_i_lower, part_ii_lower)
    upper = min(part_i_upper, part_ii_upper)
    return lower, upper, lower < upper


def toy_joint_window_constraints(X, P0, epsilon_i, theta, epsilon,
                                 minor_limit=0.4):
    """Intersect shifted windows with a closed cap using float logs.

    The closed-end singleton test is conservative at floating precision; use
    ``exact_joint_window_exponents`` for exact rational endpoint decisions.
    """
    lower, upper, _ = toy_window_intersection(
        X, P0, epsilon_i, theta, epsilon, shifted=True)
    if (not isinstance(minor_limit, (int, float)) or
            isinstance(minor_limit, bool) or
            not _is_finite_numeric(minor_limit) or minor_limit <= 0):
        raise ValueError("minor limit must be positive and finite")
    capped_upper = min(upper, minor_limit * math.log(X))
    # The two open Part II endpoints normally force a strict lower<upper
    # test.  There is one closed-closed degenerate case: the Part I lower
    # endpoint can equal the closed minor cap while lying strictly inside
    # the shifted Part II interval.
    log_x = math.log(X)
    part_i_lower = math.log(P0) - epsilon_i * log_x
    part_i_upper = math.log(P0)
    part_ii_lower = (theta + epsilon) * log_x
    part_ii_upper = (theta + 2 * epsilon) * log_x
    cap = minor_limit * log_x
    singleton = (
        part_i_lower <= cap
        and abs(part_i_lower - cap) <= 8 * max(math.ulp(part_i_lower),
                                               math.ulp(cap))
        and part_ii_lower < part_i_lower < part_ii_upper
        and part_i_lower <= part_i_upper
    )
    return lower, capped_upper, lower < capped_upper or singleton


def exact_joint_window_exponents(p0, epsilon_i, theta, epsilon, minor_limit):
    """Exact-rational exponent check for the shifted closed-cap window.

    Inputs represent log_X(P0), epsilon_I, theta, epsilon and lambda, so the
    windows are [p0-epsilon_I,p0], (theta+epsilon,theta+2epsilon), and
    (-infinity,lambda].  Integers and Fractions are exact; floats are rejected
    to avoid claiming exact endpoint decisions after rounding.
    """
    values = (p0, epsilon_i, theta, epsilon, minor_limit)
    if not all(isinstance(value, (int, Fraction)) and
               not isinstance(value, bool)
               for value in values):
        raise ValueError("exact exponents must be integers or Fractions")
    if epsilon_i <= 0 or epsilon <= 0:
        raise ValueError("epsilons must be positive")
    a = p0 - epsilon_i
    b = p0
    c = theta + epsilon
    d = theta + 2 * epsilon
    lower = max(a, c)
    upper = min(b, d, minor_limit)
    singleton = a == minor_limit and c < a < min(b, d)
    return lower, upper, lower < upper or singleton


def validate_shifted_constraints(theta, epsilon, minor_limit=0.4,
                                 theorem_limit=4 / 9,
                                 zero_free_limit=None):
    """Check independent upper constraints after the (2.22) shift."""
    values = (theta, epsilon, minor_limit, theorem_limit)
    if not all(isinstance(value, (int, float)) and
               not isinstance(value, bool) and _is_finite_numeric(value)
               for value in values):
        raise ValueError("constraint parameters must be finite numeric")
    if epsilon <= 0 or minor_limit <= 0 or theorem_limit <= 0:
        raise ValueError("constraint bases and epsilon must be positive")
    errors = []
    if theta + 2 * epsilon > minor_limit:
        errors.append("shifted P upper endpoint exceeds minor limit")
    if theta + 3 * epsilon >= theorem_limit:
        errors.append("shifted parameters exceed Theorem A limit")
    if zero_free_limit is not None:
        if (not isinstance(zero_free_limit, (int, float)) or
                isinstance(zero_free_limit, bool) or
                not _is_finite_numeric(zero_free_limit) or zero_free_limit <= 0):
            raise ValueError("zero-free limit must be positive and finite")
        if theta + 2 * epsilon > zero_free_limit:
            errors.append("shifted endpoint exceeds zero-free limit")
    return not errors, errors


def weighted_target_budget(widths, bad_overlaps, target_weights):
    """Compute the discrete target-weighted bad budget."""
    if set(widths) != set(bad_overlaps) or set(widths) != set(target_weights):
        raise ValueError("all weighted maps must have identical keys")
    if any(not isinstance(value, (int, float)) or isinstance(value, bool)
           or not _is_finite_numeric(value)
           for mapping in (widths, bad_overlaps, target_weights)
           for value in mapping.values()):
        raise ValueError("weighted maps must contain finite numeric values")
    if any(widths[m] < 0 or bad_overlaps[m] < 0
           or bad_overlaps[m] > widths[m] or target_weights[m] < 0
           for m in widths):
        raise ValueError("invalid width, overlap, or target weight")
    return sum(target_weights[m] * bad_overlaps[m] for m in widths)


class WorkingConjectureToyTests(unittest.TestCase):
    def test_one_common_toy_zero_set_is_used_across_a_block(self):
        targets = (10, 12, 14, 16)
        deltas = {m: (0.25, 0.35) for m in targets}
        pairs = {m: ((0, 1),) for m in targets}
        ok, values = uniform_toy_bound(10_000, targets, deltas, pairs, 0.01)
        self.assertTrue(ok)
        self.assertEqual(set(values), set(targets))
        self.assertEqual(len({tuple(deltas[m]) for m in targets}), 1)

    def test_toy_counterexample_rejects_uniform_star_threshold(self):
        targets = (10, 12, 14, 16)
        deltas = {m: (0.25, 0.35) for m in targets}
        deltas[14] = (0.01, 0.01)
        pairs = {m: ((0, 1),) for m in targets}
        ok, values = uniform_toy_bound(10_000, targets, deltas, pairs, 0.01)
        self.assertFalse(ok)
        self.assertGreater(values[14], 0.01)

    def test_empty_star_set_is_zero_but_not_a_proof(self):
        targets = (10, 12)
        deltas = {m: (0.1,) for m in targets}
        pairs = {m: () for m in targets}
        ok, values = uniform_toy_bound(100, targets, deltas, pairs, 0.0)
        self.assertTrue(ok)
        self.assertEqual(values, {10: 0, 12: 0})

    def test_invalid_toy_inputs(self):
        with self.assertRaises(ValueError):
            toy_star_sum(1, (0.1,), ())
        with self.assertRaises(ValueError):
            toy_star_sum(100, (-0.1,), ())

    def test_parameter_validator_accepts_one_common_block(self):
        X = 10**6
        targets = (500_000, 500_002, 600_000)
        ok, errors, warnings = validate_working_parameters(
            X=X, P=X ** 0.2795, theta=0.28, epsilon=0.001,
            H=10, T=100, K=4, eta=0.001 / 16, targets=targets,
            common_P_by_target={m: "P(X)" for m in targets},
            common_R_by_target={m: ("rho1", "rho2") for m in targets},
            error=100, singular_scale=10**6,
        )
        self.assertTrue(ok, (errors, warnings))
        self.assertEqual(errors, [])

    def test_parameter_validator_rejects_endpoint_and_noncommon_inputs(self):
        X = 10**6
        targets = (500_000, 500_002)
        ok, errors, warnings = validate_working_parameters(
            X=X, P=X ** 0.28, theta=0.28, epsilon=0.001,
            H=10, T=100, K=1, eta=0.5, targets=targets,
            common_P_by_target={500000: 1, 500002: 2},
            common_R_by_target={500000: ("a",), 500002: ("b", "c")},
            error=1000, singular_scale=1,
        )
        self.assertFalse(ok)
        self.assertGreaterEqual(len(errors), 4)
        self.assertEqual(warnings, [])

    def test_parameter_validator_rejects_outside_block_and_too_large_T(self):
        ok, errors, _ = validate_working_parameters(
            X=10**6, P=10**4, theta=0.445, epsilon=0.001,
            H=10, T=2000, K=2, eta=0.001 / 4,
            targets=(499_998, 500_000),
        )
        self.assertFalse(ok)
        self.assertTrue(any("theta" in message for message in errors))
        self.assertTrue(any("T" in message for message in errors))

    def test_parameter_validator_warns_on_empty_block(self):
        X = 10**6
        ok, errors, warnings = validate_working_parameters(
            X=10**6, P=X ** 0.2795, theta=0.28, epsilon=0.001,
            H=10, T=100, K=2, eta=0.001 / 4, targets=(),
        )
        self.assertTrue(ok)
        self.assertEqual(errors, [])
        self.assertTrue(any("empty" in message for message in warnings))

    def test_parameter_validator_rejects_nonfinite_and_incomplete_mappings(self):
        ok, errors, _ = validate_working_parameters(
            X=10**6, P=float("nan"), theta=0.28, epsilon=0.001,
            H=10, T=100, K=2, eta=0.001 / 4,
            targets=(500_000, 500_002),
        )
        self.assertFalse(ok)
        self.assertTrue(any("finite" in message for message in errors))

        ok, errors, _ = validate_working_parameters(
            X=10**6, P=10**6 ** 0.2795, theta=0.28, epsilon=0.001,
            H=10, T=100, K=2, eta=0.001 / 4,
            targets=(500_000, 500_002),
            common_P_by_target={500_000: "P(X)"},
            common_R_by_target={500_000: ("r1",), 500_002: ("r1",)},
        )
        self.assertFalse(ok)
        self.assertTrue(any("cover" in message for message in errors))

        ok, errors, _ = validate_working_parameters(
            X=10**6, P=10**3, theta=0.28, epsilon=0.001,
            H=10, T=100, K=2, eta=0.001 / 4,
            targets=(500_000, 500_002), error=float("nan"),
        )
        self.assertFalse(ok)
        self.assertTrue(any("error must be finite" in message
                            for message in errors))

    def test_weighted_fubini_toy_mass_bound(self):
        widths = {10: 0.2, 12: 0.4, 14: 0.1}
        overlaps = {10: 0.2, 12: 0.05, 14: 0.1}
        full_mass, budget = weighted_full_bad_mass(widths, overlaps)
        self.assertLessEqual(full_mass, budget)
        count, bound = weighted_bad_count_bound(widths, overlaps, 0.1)
        self.assertLessEqual(count, bound)

    def test_weighted_fubini_requires_good_parameter_for_partial_overlap(self):
        widths = {10: 0.2, 12: 0.4}
        overlaps = {10: 0.2, 12: 0.1}
        _, budget = weighted_full_bad_mass(widths, overlaps)
        self.assertGreaterEqual(budget, sum(overlaps.values()))
        self.assertLess(overlaps[12], widths[12])

    def test_weighted_fubini_rejects_invalid_overlap_maps(self):
        with self.assertRaises(ValueError):
            weighted_full_bad_mass({10: 0.2}, {12: 0.1})
        with self.assertRaises(ValueError):
            weighted_full_bad_mass({10: 0.2}, {10: 0.3})
        with self.assertRaises(ValueError):
            weighted_full_bad_mass({10: float("nan")}, {10: 0.1})
        with self.assertRaises(ValueError):
            weighted_bad_count_bound({10: 0.2}, {10: 0.1}, float("nan"))

    def test_part_i_part_ii_window_intersection_has_strict_open_end(self):
        lower, upper, nonempty = toy_window_intersection(
            10**6, P0=10**(0.28 * 6), epsilon_i=0.01,
            theta=0.28, epsilon=0.001,
        )
        self.assertTrue(nonempty)
        self.assertLess(lower, upper)

        _, _, endpoint_empty = toy_window_intersection(
            10**6, P0=10**(0.281 * 6), epsilon_i=0.001,
            theta=0.28, epsilon=0.001,
        )
        self.assertFalse(endpoint_empty)

    def test_shifted_window_intersection_matches_log_cross_conditions(self):
        X = 10**6
        theta = 0.281
        epsilon = 0.001
        epsilon_i = 0.01
        # Choose log_X(P0) strictly between theta+epsilon and
        # theta+2*epsilon+epsilon_i.
        P0 = X ** (theta + 0.006)
        lower, upper, nonempty = toy_window_intersection(
            X, P0, epsilon_i, theta, epsilon, shifted=True)
        self.assertTrue(nonempty)
        self.assertLess(lower, upper)

    def test_shifted_window_is_checked_separately_from_minor_upper_bound(self):
        _, _, nonempty = toy_window_intersection(
            10**6, P0=10**(0.283 * 6), epsilon_i=0.01,
            theta=0.281, epsilon=0.001, shifted=True,
        )
        self.assertTrue(nonempty)
        # The independent minor condition is theta+2 epsilon <= 2/5;
        # this helper does not silently infer or certify that condition.
        self.assertLess(0.281 + 2 * 0.001, 0.4)

    def test_window_intersection_rejects_invalid_metadata(self):
        with self.assertRaises(ValueError):
            toy_window_intersection(10**6, 1, 0, 0.28, 0.001)
        with self.assertRaises(ValueError):
            toy_window_intersection(10**6, 1, 0.01, float("nan"), 0.001)

    def test_shifted_constraints_are_independent_of_window_intersection(self):
        ok, errors = validate_shifted_constraints(
            theta=0.281, epsilon=0.001, zero_free_limit=0.44)
        self.assertTrue(ok, errors)
        self.assertEqual(errors, [])
        ok, errors = validate_shifted_constraints(
            theta=0.399, epsilon=0.001)
        self.assertFalse(ok)
        self.assertTrue(any("minor" in message for message in errors))
        ok, errors = validate_shifted_constraints(
            theta=0.442, epsilon=0.001)
        self.assertFalse(ok)
        self.assertTrue(any("Theorem A" in message for message in errors))

    def test_target_weighted_discrete_budget(self):
        widths = {10: 0.2, 12: 0.4, 14: 0.1}
        overlaps = {10: 0.2, 12: 0.05, 14: 0.1}
        weights = {10: 2.0, 12: 3.0, 14: 5.0}
        budget = weighted_target_budget(widths, overlaps, weights)
        self.assertEqual(budget, 1.05)
        self.assertLessEqual(weights[10] * widths[10] +
                             weights[14] * widths[14], budget)

    def test_target_weighted_budget_rejects_invalid_maps(self):
        with self.assertRaises(ValueError):
            weighted_target_budget({10: 0.2}, {10: 0.1}, {12: 1.0})
        with self.assertRaises(ValueError):
            weighted_target_budget({10: 0.2}, {10: 0.1}, {10: float("nan")})

    def test_joint_shifted_window_with_minor_cap(self):
        X = 10**6
        lower, upper, nonempty = toy_joint_window_constraints(
            X, P0=X ** 0.283, epsilon_i=0.01,
            theta=0.281, epsilon=0.001, minor_limit=0.4,
        )
        self.assertTrue(nonempty)
        self.assertLess(lower, upper)

        _, _, capped_empty = toy_joint_window_constraints(
            X, P0=X ** 0.41, epsilon_i=0.001,
            theta=0.399, epsilon=0.001, minor_limit=0.4,
        )
        self.assertFalse(capped_empty)

    def test_joint_window_accepts_closed_closed_singleton(self):
        X = 10**6
        theta = 0.281
        epsilon = 0.001
        epsilon_i = 0.01
        P0 = X ** (0.2825 + epsilon_i)
        cap_exponent = (math.log(P0) - epsilon_i * math.log(X)) / math.log(X)
        _, _, nonempty = toy_joint_window_constraints(
            X, P0=P0, epsilon_i=epsilon_i, theta=theta,
            epsilon=epsilon, minor_limit=cap_exponent,
        )
        self.assertTrue(nonempty)

    def test_joint_window_cap_just_below_closed_lower_endpoint_is_empty(self):
        X = 10**6
        theta = 0.281
        epsilon = 0.001
        epsilon_i = 0.01
        lower_exponent = 0.2825
        P0 = X ** (lower_exponent + epsilon_i)
        _, _, nonempty = toy_joint_window_constraints(
            X, P0=P0, epsilon_i=epsilon_i, theta=theta,
            epsilon=epsilon, minor_limit=lower_exponent - 1e-10,
        )
        self.assertFalse(nonempty)

    def test_joint_window_cap_just_above_lower_endpoint_has_interval(self):
        X = 10**6
        theta = 0.281
        epsilon = 0.001
        epsilon_i = 0.01
        lower_exponent = 0.2825
        P0 = X ** (lower_exponent + epsilon_i)
        lower, upper, nonempty = toy_joint_window_constraints(
            X, P0=P0, epsilon_i=epsilon_i, theta=theta,
            epsilon=epsilon, minor_limit=lower_exponent + 1e-10,
        )
        self.assertTrue(nonempty)
        self.assertLess(lower, upper)

    def test_exact_rational_joint_window_endpoint_classification(self):
        # A=p0-epsilon_I=lambda, strictly inside the shifted Part II window.
        singleton = exact_joint_window_exponents(
            Fraction(3, 10), Fraction(1, 100), Fraction(11, 40),
            Fraction(1, 100), Fraction(29, 100),
        )
        self.assertEqual(singleton, (Fraction(29, 100),
                                     Fraction(29, 100), True))
        empty = exact_joint_window_exponents(
            Fraction(3, 10), Fraction(1, 100), Fraction(28, 100),
            Fraction(1, 100), Fraction(289, 1000),
        )
        self.assertFalse(empty[2])
        with self.assertRaises(ValueError):
            exact_joint_window_exponents(
                0.3, Fraction(1, 100), Fraction(11, 40),
                Fraction(1, 100), Fraction(29, 100),
            )

    def test_parameter_validator_checks_optional_part_i_window(self):
        X = 10**6
        ok, errors, _ = validate_working_parameters(
            X=X, P=X ** 0.2795, theta=0.28, epsilon=0.001,
            H=10, T=100, K=2, eta=0.001 / 4,
            targets=(500_000, 500_002),
            part_i_P0=50, part_i_epsilon=0.01,
        )
        self.assertTrue(ok, errors)

        ok, errors, _ = validate_working_parameters(
            X=X, P=X ** 0.2795, theta=0.28, epsilon=0.001,
            H=10, T=100, K=2, eta=0.001 / 4,
            targets=(500_000, 500_002),
            part_i_P0=40, part_i_epsilon=0.01,
        )
        self.assertFalse(ok)
        self.assertTrue(any("Part I" in message for message in errors))

    def test_parameter_validator_handles_extreme_theta_without_overflow(self):
        ok, errors, _ = validate_working_parameters(
            X=10**6, P=10**3, theta=1000.0, epsilon=0.001,
            H=10, T=100, K=2, eta=0.001 / 4,
            targets=(500_000, 500_002),
        )
        self.assertFalse(ok)
        self.assertTrue(any("theta" in message for message in errors))

    def test_parameter_validator_handles_huge_integer_metadata(self):
        ok, errors, _ = validate_working_parameters(
            X=10**6, P=10**1000, theta=0.28, epsilon=0.001,
            H=10, T=100, K=2, eta=0.001 / 4,
            targets=(500_000, 500_002),
            part_i_P0=10**1000, part_i_epsilon=0.01,
        )
        self.assertFalse(ok)
        self.assertTrue(any("outside" in message for message in errors))
        self.assertFalse(any("must be finite" in message for message in errors))

    def test_parameter_validator_rejects_invalid_part_i_metadata(self):
        ok, errors, _ = validate_working_parameters(
            X=10**6, P=10**3, theta=0.28, epsilon=0.001,
            H=10, T=100, K=2, eta=0.001 / 4,
            targets=(500_000, 500_002),
            part_i_P0="not numeric", part_i_epsilon=0.01,
        )
        self.assertFalse(ok)
        self.assertTrue(any("Part I P0" in message for message in errors))


if __name__ == "__main__":
    unittest.main()
