"""Finite divisibility-pattern checks; these are not zero-density proofs."""

from fractions import Fraction
import math
from math import gcd, lcm
from collections.abc import Mapping
from itertools import combinations, product
import unittest


def _is_int_not_bool(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _valid_conductors(conductors):
    return all(_is_int_not_bool(r) and r > 0 for r in conductors)


def divisibility_pattern(m, conductors):
    """Return the canonical index pattern of conductors dividing m."""
    conductors = tuple(conductors)
    if not _is_int_not_bool(m) or m <= 0:
        raise ValueError("m must be a positive integer")
    if not _valid_conductors(conductors):
        raise ValueError("conductors must be positive integers")
    return tuple(i for i, r in enumerate(conductors) if m % r == 0)


def pattern_lcm(pattern, conductors):
    """LCM of the conductors selected by one index pattern."""
    pattern = tuple(pattern)
    conductors = tuple(conductors)
    if not _valid_conductors(conductors):
        raise ValueError("conductors must be positive integers")
    if any(not _is_int_not_bool(i) or i < 0 or i >= len(conductors)
           for i in pattern):
        raise ValueError("pattern indices are out of range")
    return lcm(*(conductors[i] for i in pattern)) if pattern else 1


def pattern_classes(limit, conductors):
    """Group 1 <= m <= limit by their unique divisibility pattern."""
    conductors = tuple(conductors)
    if not _is_int_not_bool(limit) or limit < 0:
        raise ValueError("limit must be a nonnegative integer")
    if not _valid_conductors(conductors):
        raise ValueError("conductors must be positive integers")
    classes = {}
    for m in range(1, limit + 1):
        pattern = divisibility_pattern(m, conductors)
        classes.setdefault(pattern, []).append(m)
    return classes


def exact_pattern_count(lower, upper, conductors, pattern):
    """Count integers in positive [lower, upper] with one index pattern.

    The test helper intentionally restricts to 1 <= lower <= upper; the
    mathematical §11.16 identity itself also works for arbitrary integer
    endpoints with lower <= upper. The inclusion-exclusion formula is an exact
    finite identity, not an
    estimate for exceptional zeros or any analytic number-theory input.
    """
    conductors = tuple(conductors)
    if not _is_int_not_bool(lower) or not _is_int_not_bool(upper):
        raise ValueError("interval endpoints must be integers")
    if lower <= 0 or upper < lower:
        raise ValueError("require 1 <= lower <= upper")
    if not _valid_conductors(conductors):
        raise ValueError("conductors must be positive integers")
    pattern = frozenset(pattern)
    if any(not _is_int_not_bool(i) or i < 0 or i >= len(conductors)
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
    conductors = tuple(conductors)
    if not _is_int_not_bool(multiplier) or multiplier <= 0:
        raise ValueError("multiplier must be a positive integer")
    if not _valid_conductors(conductors):
        raise ValueError("conductors must be positive integers")
    return tuple(r // gcd(r, multiplier) for r in conductors)


def pattern_period(conductors):
    """Return the common period of all divisibility conditions."""
    conductors = tuple(conductors)
    if not _valid_conductors(conductors):
        raise ValueError("conductors must be positive integers")
    return lcm(*conductors) if conductors else 1


def periodic_pattern_counts(conductors):
    """Count each pattern on one positive complete period."""
    conductors = tuple(conductors)
    period = pattern_period(conductors)
    counts = {}
    for m in range(1, period + 1):
        pattern = divisibility_pattern(m, conductors)
        counts[pattern] = counts.get(pattern, 0) + 1
    return period, counts


def pattern_density(conductors, pattern):
    """Return the exact periodic density from inclusion-exclusion."""
    conductors = tuple(conductors)
    if not _valid_conductors(conductors):
        raise ValueError("conductors must be positive integers")
    pattern = frozenset(pattern)
    if any(not _is_int_not_bool(i) or i < 0 or i >= len(conductors)
           for i in pattern):
        raise ValueError("pattern indices are out of range")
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


def pattern_density_discrepancy(lower, upper, conductors, pattern):
    """Return exact count, periodic density, and strict discrepancy bound."""
    conductors = tuple(conductors)
    pattern = frozenset(pattern)
    count = exact_pattern_count(lower, upper, conductors, pattern)
    density = pattern_density(conductors, pattern)
    return count, density, 1 << (len(conductors) - len(pattern))


def high_lcm_pattern_budget(lower, upper, conductors, threshold):
    """Aggregate exact high-LCM count and its density/error budgets."""
    conductors = tuple(conductors)
    if not _is_int_not_bool(threshold) or threshold < 0:
        raise ValueError("threshold must be a nonnegative integer")
    total_count = 0
    density_budget = Fraction(0, 1)
    error_budget = 0
    reciprocal_budget = Fraction(0, 1)
    for mask in range(1 << len(conductors)):
        pattern = tuple(i for i in range(len(conductors))
                        if mask & (1 << i))
        q = pattern_lcm(pattern, conductors)
        if q <= threshold:
            continue
        count, density, error = pattern_density_discrepancy(
            lower, upper, conductors, pattern)
        total_count += count
        density_budget += density
        error_budget += error
        reciprocal_budget += Fraction(1, q)
    return (total_count, density_budget, error_budget, reciprocal_budget)


def high_lcm_refined_pattern_error_budget(conductors, threshold):
    """Return the summed §11.16 refined discrepancy budget for q_A>Q."""
    conductors = tuple(conductors)
    if not _valid_conductors(conductors):
        raise ValueError("conductors must be positive integers")
    if not _is_int_not_bool(threshold) or threshold < 0:
        raise ValueError("threshold must be a nonnegative integer")
    period = pattern_period(conductors)
    error_budget = Fraction(0)
    for mask in range(1 << len(conductors)):
        pattern = tuple(i for i in range(len(conductors))
                        if mask & (1 << i))
        q = pattern_lcm(pattern, conductors)
        if q <= threshold:
            continue
        term_count = 1 << (len(conductors) - len(pattern))
        error_budget += ((term_count - 1) * (1 - Fraction(1, period))
                         + (1 - Fraction(1, q)))
    return error_budget


def consolidated_high_lcm_interval_bound(lower, upper, conductors, threshold):
    """Bound high-LCM targets after merging equal-modulus IE coefficients.

    For the high-pattern indicator, combine all signed inclusion-exclusion
    terms with the same divisor d before taking an L1 error budget. Returns
    (integer_count_upper_bound, exact_periodic_density, consolidated_L1).
    """
    conductors = tuple(conductors)
    if (not _is_int_not_bool(lower) or not _is_int_not_bool(upper)
            or lower <= 0 or upper < lower):
        raise ValueError("require positive integer endpoints lower <= upper")
    if not _valid_conductors(conductors):
        raise ValueError("conductors must be positive integers")
    if isinstance(threshold, bool) or not isinstance(
            threshold, (int, float, Fraction)):
        raise ValueError("threshold must be finite and nonnegative")
    if isinstance(threshold, float):
        if not math.isfinite(threshold):
            raise ValueError("threshold must be finite and nonnegative")
        threshold = Fraction(str(threshold))
    else:
        threshold = Fraction(threshold)
    if threshold < 0:
        raise ValueError("threshold must be nonnegative")

    density = Fraction(0)
    coefficients = {}
    for mask in range(1 << len(conductors)):
        pattern = tuple(i for i in range(len(conductors))
                        if mask & (1 << i))
        q = pattern_lcm(pattern, conductors)
        if q <= threshold:
            continue
        density += pattern_density(conductors, pattern)
        complement = tuple(i for i in range(len(conductors))
                           if i not in pattern)
        for submask in range(1 << len(complement)):
            selected = pattern + tuple(
                complement[j] for j in range(len(complement))
                if submask & (1 << j)
            )
            divisor = lcm(*(conductors[i] for i in selected))
            sign = -1 if submask.bit_count() % 2 else 1
            coefficients[divisor] = coefficients.get(divisor, 0) + sign
    coefficients = {d: c for d, c in coefficients.items() if c}
    l1_budget = sum(abs(c) for c in coefficients.values())
    if l1_budget == 0:
        return 0, density, 0
    N = upper - lower + 1
    upper_endpoint_budget = Fraction(0)
    lower_endpoint_budget = Fraction(0)
    has_positive = any(c > 0 for c in coefficients.values())
    has_negative = any(c < 0 for c in coefficients.values())
    for d, c in coefficients.items():
        b = Fraction(upper, d) - upper // d
        a = Fraction(lower - 1, d) - (lower - 1) // d
        if c > 0:
            upper_endpoint_budget += c * (1 - b)
            lower_endpoint_budget += c * a
        else:
            upper_endpoint_budget += (-c) * b
            lower_endpoint_budget += (-c) * (1 - a)
    candidates = []
    upper_value = N * density + upper_endpoint_budget
    if has_positive:
        candidates.append(
            (upper_value.numerator + upper_value.denominator - 1)
            // upper_value.denominator - 1)
    else:
        candidates.append(upper_value.numerator // upper_value.denominator)
    lower_value = N * density + lower_endpoint_budget
    if has_negative:
        candidates.append(
            (lower_value.numerator + lower_value.denominator - 1)
            // lower_value.denominator - 1)
    else:
        candidates.append(lower_value.numerator // lower_value.denominator)
    return min(N, max(0, min(candidates))), density, l1_budget


def consolidated_high_lcm_interval_bracket(lower, upper, conductors,
                                            threshold):
    """Return signed endpoint lower/upper bounds for the high-LCM count.

    The result is (lower_count, upper_count, periodic_density, L1_budget).
    Coefficients may have either sign; each endpoint budget is derived from
    the signed discrepancy, not by assuming the coefficients are positive.
    """
    conductors = tuple(conductors)
    if (not _is_int_not_bool(lower) or not _is_int_not_bool(upper)
            or lower <= 0 or upper < lower):
        raise ValueError("require positive integer endpoints lower <= upper")
    if not _valid_conductors(conductors):
        raise ValueError("conductors must be positive integers")
    if isinstance(threshold, bool) or not isinstance(
            threshold, (int, float, Fraction)):
        raise ValueError("threshold must be finite and nonnegative")
    if isinstance(threshold, float):
        if not math.isfinite(threshold):
            raise ValueError("threshold must be finite and nonnegative")
        threshold = Fraction(str(threshold))
    else:
        threshold = Fraction(threshold)
    if threshold < 0:
        raise ValueError("threshold must be nonnegative")

    density = Fraction(0)
    coefficients = {}
    for mask in range(1 << len(conductors)):
        pattern = tuple(i for i in range(len(conductors))
                        if mask & (1 << i))
        if pattern_lcm(pattern, conductors) <= threshold:
            continue
        density += pattern_density(conductors, pattern)
        complement = tuple(i for i in range(len(conductors))
                           if i not in pattern)
        for submask in range(1 << len(complement)):
            selected = pattern + tuple(
                complement[j] for j in range(len(complement))
                if submask & (1 << j)
            )
            d = lcm(*(conductors[i] for i in selected))
            coefficients[d] = coefficients.get(d, 0) + \
                (-1 if submask.bit_count() % 2 else 1)
    coefficients = {d: c for d, c in coefficients.items() if c}
    l1 = sum(abs(c) for c in coefficients.values())
    if not l1:
        return 0, 0, density, 0

    N = upper - lower + 1
    pos = any(c > 0 for c in coefficients.values())
    neg = any(c < 0 for c in coefficients.values())
    upper_budgets = [Fraction(0), Fraction(0)]
    lower_budgets = [Fraction(0), Fraction(0)]
    for d, c in coefficients.items():
        a = Fraction(lower - 1, d) - (lower - 1) // d
        b = Fraction(upper, d) - upper // d
        if c > 0:
            upper_budgets[0] += c * a
            upper_budgets[1] += c * (1 - b)
            lower_budgets[0] += c * b
            lower_budgets[1] += c * (1 - a)
        else:
            c = -c
            upper_budgets[0] += c * (1 - a)
            upper_budgets[1] += c * b
            lower_budgets[0] += c * a
            lower_budgets[1] += c * (1 - b)

    upper_candidates = []
    for budget, strict in zip(upper_budgets, (neg, pos)):
        value = N * density + budget
        upper_candidates.append(
            (value.numerator + value.denominator - 1) // value.denominator - 1
            if strict else value.numerator // value.denominator)
    lower_candidates = []
    for budget, strict in zip(lower_budgets, (False, True)):
        value = N * density - budget
        lower_candidates.append(
            value.numerator // value.denominator + 1
            if strict else
            -((-value.numerator) // value.denominator))
    lower_count = min(N, max(0, max(lower_candidates)))
    upper_count = min(N, max(0, min(upper_candidates)))
    return lower_count, upper_count, density, l1


def high_lcm_dual_error_bound(lower, upper, conductors, threshold):
    """Bound high-LCM count using discrepancy on both sides of the split."""
    conductors = tuple(conductors)
    if (not _is_int_not_bool(lower) or not _is_int_not_bool(upper)
            or lower <= 0 or upper < lower):
        raise ValueError("require positive integer endpoints lower <= upper")
    if isinstance(threshold, bool) or not isinstance(
            threshold, (int, float, Fraction)):
        raise ValueError("threshold must be finite and positive")
    if isinstance(threshold, float):
        if not math.isfinite(threshold):
            raise ValueError("threshold must be finite and positive")
        threshold = Fraction(str(threshold))
    else:
        threshold = Fraction(threshold)
    if threshold <= 0:
        raise ValueError("threshold must be positive")
    high_density = Fraction(0, 1)
    high_error = 0
    low_error = 0
    high_present = False
    low_present = False
    for mask in range(1 << len(conductors)):
        pattern = tuple(i for i in range(len(conductors))
                        if mask & (1 << i))
        error = 1 << (len(conductors) - len(pattern))
        if pattern_lcm(pattern, conductors) > threshold:
            high_present = True
            high_density += pattern_density(conductors, pattern)
            high_error += error
        else:
            low_present = True
            low_error += error
    N = upper - lower + 1
    if not high_present:
        return 0
    if not low_present:
        return N
    high_plus_error = N * high_density + high_error
    high_from_complement = N * high_density + low_error
    bounds = []
    for value in (high_plus_error, high_from_complement):
        bounds.append((value.numerator + value.denominator - 1) //
                      value.denominator - 1)
    return max(0, min(N, *bounds))


def conductor_log_tail_density_bound(conductors, threshold):
    """Numerically evaluate the conductor-only Markov tail bound."""
    conductors = tuple(conductors)
    if any(not _is_int_not_bool(r) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    if isinstance(threshold, bool) or not isinstance(
            threshold, (int, float, Fraction)):
        raise ValueError("threshold must be finite and greater than one")
    threshold = float(threshold)
    if not math.isfinite(threshold) or threshold <= 1:
        raise ValueError("threshold must be finite and greater than one")
    log_moment_bound = sum(math.log(r) / r for r in conductors)
    return min(1.0, log_moment_bound / math.log(threshold))


def _prime_factor_exponents(n):
    factors = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def conductor_prime_log_moment_coefficients(conductors):
    """Return exact c_p in E(log q_I(m)) = sum_p c_p*log(p).

    This uses union densities of divisibility events, so shared prime powers
    are counted once per target instead of by a union bound.
    """
    conductors = tuple(conductors)
    if any(not _is_int_not_bool(r) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    factor_data = [_prime_factor_exponents(r) for r in conductors]
    all_primes = sorted({p for factors in factor_data for p in factors})
    coefficients = {}
    for p in all_primes:
        maximum = max(factors.get(p, 0) for factors in factor_data)
        coefficient = Fraction(0, 1)
        for k in range(1, maximum + 1):
            indices = tuple(i for i, factors in enumerate(factor_data)
                            if factors.get(p, 0) >= k)
            union_density = Fraction(0, 1)
            for mask in range(1, 1 << len(indices)):
                selected = tuple(indices[j] for j in range(len(indices))
                                 if mask & (1 << j))
                modulus = lcm(*(conductors[i] for i in selected))
                union_density += (Fraction(1, modulus) if mask.bit_count() % 2
                                  else Fraction(-1, modulus))
            coefficient += union_density
        coefficients[p] = coefficient
    return coefficients


def conductor_log_second_moment_coefficients(conductors):
    """Return exact coefficients in E[(log q_I)^2].

    For each prime-power event U_(p,k) = {some r_i | m with p**k | r_i},
    the returned map is keyed by ((p, k), (q, ell)) and stores the exact
    density of the intersection U_(p,k) intersect U_(q,ell). Thus
    E[(log q_I)**2] is the sum of coefficient*log(p)*log(q).
    Inclusion-exclusion is performed over both event-index sets; no
    independence assumption is made.
    """
    conductors = tuple(conductors)
    if any(not _is_int_not_bool(r) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    factor_data = [_prime_factor_exponents(r) for r in conductors]
    events = []
    primes = sorted({p for factors in factor_data for p in factors})
    for p in primes:
        maximum = max(factors.get(p, 0) for factors in factor_data)
        for k in range(1, maximum + 1):
            indices = tuple(i for i, factors in enumerate(factor_data)
                            if factors.get(p, 0) >= k)
            events.append(((p, k), indices))

    def intersection_density(left, right):
        total = Fraction(0, 1)
        for left_mask in range(1, 1 << len(left)):
            left_indices = tuple(left[j] for j in range(len(left))
                                 if left_mask & (1 << j))
            for right_mask in range(1, 1 << len(right)):
                selected = left_indices + tuple(
                    right[j] for j in range(len(right))
                    if right_mask & (1 << j)
                )
                modulus = lcm(*(conductors[i] for i in selected))
                sign = (-1) ** (left_mask.bit_count() +
                                right_mask.bit_count())
                total += Fraction(sign, modulus)
        return total

    coefficients = {}
    for left_event, left_indices in events:
        for right_event, right_indices in events:
            coefficients[(left_event, right_event)] = intersection_density(
                left_indices, right_indices)
    return coefficients


def conductor_lcm_first_moment(conductors):
    """Return exact periodic E[q_I(m)] for a fixed conductor list."""
    conductors = tuple(conductors)
    if any(not _is_int_not_bool(r) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    moment = Fraction(0, 1)
    for mask in range(1 << len(conductors)):
        pattern = tuple(i for i in range(len(conductors))
                        if mask & (1 << i))
        moment += pattern_lcm(pattern, conductors) * pattern_density(
            conductors, pattern)
    return moment


def conductor_lcm_second_moment(conductors):
    """Return exact periodic E[q_I(m)**2] for a fixed conductor list."""
    conductors = tuple(conductors)
    if any(not _is_int_not_bool(r) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    moment = Fraction(0, 1)
    for mask in range(1 << len(conductors)):
        pattern = tuple(i for i in range(len(conductors))
                        if mask & (1 << i))
        q = pattern_lcm(pattern, conductors)
        moment += q * q * pattern_density(conductors, pattern)
    return moment


def conductor_lcm_affine_tail_bound(conductors, threshold):
    """Bound P(q_I > Q) via integer support and exact E[q_I], Q >= 1."""
    conductors = tuple(conductors)
    if any(not _is_int_not_bool(r) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    if isinstance(threshold, bool) or not isinstance(
            threshold, (int, float, Fraction)):
        raise ValueError("threshold must be finite and at least one")
    if isinstance(threshold, float):
        if not math.isfinite(threshold):
            raise ValueError("threshold must be finite and at least one")
        threshold = Fraction(str(threshold))
    else:
        threshold = Fraction(threshold)
    if threshold < 1:
        raise ValueError("threshold must be at least one")
    floor_threshold = threshold.numerator // threshold.denominator
    moment = conductor_lcm_first_moment(conductors)
    return min(Fraction(1), (moment - 1) / floor_threshold)


def conductor_lcm_second_moment_tail_bound(conductors, threshold):
    """Combine the affine bound with Cantelli using exact first two moments."""
    conductors = tuple(conductors)
    if any(not _is_int_not_bool(r) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    if isinstance(threshold, bool) or not isinstance(
            threshold, (int, float, Fraction)):
        raise ValueError("threshold must be finite and at least one")
    if isinstance(threshold, float):
        if not math.isfinite(threshold):
            raise ValueError("threshold must be finite and at least one")
        threshold = Fraction(str(threshold))
    else:
        threshold = Fraction(threshold)
    if threshold < 1:
        raise ValueError("threshold must be at least one")
    n = threshold.numerator // threshold.denominator + 1
    mean = conductor_lcm_first_moment(conductors)
    affine = min(Fraction(1), (mean - 1) / (n - 1))
    if n <= mean:
        return affine
    variance = conductor_lcm_second_moment(conductors) - mean * mean
    if variance < 0:
        raise ArithmeticError("exact variance must be nonnegative")
    gap = n - mean
    cantelli = (variance / (variance + gap * gap)
                if variance else Fraction(0))
    return min(affine, cantelli)


def conductor_lcm_support_moment_tail_bound(conductors, threshold):
    """Exact rational LP bound using attainable q-support and first moments.

    The LP ranges over probability distributions on distinct attainable q
    values with the same first two moments as the periodic conductor model.
    It is an envelope, not the exact periodic tail probability.
    """
    conductors = tuple(conductors)
    if any(not _is_int_not_bool(r) or r <= 0 for r in conductors):
        raise ValueError("conductors must be positive integers")
    if isinstance(threshold, bool) or not isinstance(
            threshold, (int, float, Fraction)):
        raise ValueError("threshold must be finite and at least one")
    if isinstance(threshold, float):
        if not math.isfinite(threshold):
            raise ValueError("threshold must be finite and at least one")
        threshold = Fraction(str(threshold))
    else:
        threshold = Fraction(threshold)
    if threshold < 1:
        raise ValueError("threshold must be at least one")

    support = sorted({
        pattern_lcm(tuple(i for i in range(len(conductors))
                         if mask & (1 << i)), conductors)
        for mask in range(1 << len(conductors))
        if pattern_density(
            conductors,
            tuple(i for i in range(len(conductors))
                  if mask & (1 << i))) > 0
    })
    mean = conductor_lcm_first_moment(conductors)
    second = conductor_lcm_second_moment(conductors)
    tail_minimum = threshold.numerator // threshold.denominator + 1
    best = None

    # Any extreme point of the moment polytope has at most three positive
    # support atoms, since normalization and two moments give three affine
    # equalities. Enumerating supports up to size three is therefore exact.
    for size in range(1, min(3, len(support)) + 1):
        for selected in combinations(support, size):
            matrix = [[Fraction(1) for _ in selected] + [Fraction(1)],
                      [Fraction(s) for s in selected] + [mean],
                      [Fraction(s * s) for s in selected] + [second]]
            row = 0
            pivots = []
            for col in range(size):
                pivot = next((r for r in range(row, 3)
                              if matrix[r][col] != 0), None)
                if pivot is None:
                    continue
                matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
                divisor = matrix[row][col]
                matrix[row] = [entry / divisor for entry in matrix[row]]
                for r in range(3):
                    if r != row and matrix[r][col] != 0:
                        factor = matrix[r][col]
                        matrix[r] = [x - factor * y
                                     for x, y in zip(matrix[r], matrix[row])]
                pivots.append(col)
                row += 1
            if any(all(matrix[r][c] == 0 for c in range(size)) and
                   matrix[r][size] != 0 for r in range(3)):
                continue
            if len(pivots) != size:
                continue
            probabilities = [Fraction(0) for _ in selected]
            for r, col in enumerate(pivots):
                probabilities[col] = matrix[r][size]
            if any(p < 0 for p in probabilities):
                continue
            value = sum((p for s, p in zip(selected, probabilities)
                         if s >= tail_minimum), Fraction(0))
            best = value if best is None else max(best, value)
    if best is None:
        raise ArithmeticError("moment constraints have no feasible support")
    return best


def _independent_support_lp_oracle(support, mean, second, threshold):
    """Enumerate feasible moment-LP vertices by interpolation formulas.

    This intentionally uses explicit one-, two-, and three-node formulas
    rather than the row-reduction implementation in the production helper.
    """
    support = tuple(sorted(set(support)))
    tail_minimum = threshold.numerator // threshold.denominator + 1
    best = None

    def consider(nodes, probabilities):
        nonlocal best
        if any(p < 0 for p in probabilities):
            return
        if (sum(probabilities, Fraction(0)) != 1
                or sum((s * p for s, p in zip(nodes, probabilities)),
                       Fraction(0)) != mean
                or sum((s * s * p for s, p in zip(nodes, probabilities)),
                       Fraction(0)) != second):
            return
        value = sum((p for s, p in zip(nodes, probabilities)
                     if s >= tail_minimum), Fraction(0))
        best = value if best is None else max(best, value)

    for a in support:
        consider((a,), (Fraction(1),))
    for a, b in combinations(support, 2):
        p_a = (Fraction(b) - mean) / (b - a)
        consider((a, b), (p_a, 1 - p_a))
    for a, b, c in combinations(support, 3):
        p_a = (second - (b + c) * mean + b * c) / ((a - b) * (a - c))
        p_b = (second - (a + c) * mean + a * c) / ((b - a) * (b - c))
        p_c = (second - (a + b) * mean + a * b) / ((c - a) * (c - b))
        consider((a, b, c), (p_a, p_b, p_c))
    if best is None:
        raise ArithmeticError("moment constraints have no feasible vertex")
    return best


def mode_specific_high_lcm_bound(lower, upper, conductors, threshold,
                                 mode_budgets):
    """Bound high-LCM bad targets using per-pattern budgets.

    ``mode_budgets`` maps pattern tuples to supplied bad-subset bounds.  Both
    sources are integerized mode by mode: |H_A| <= floor(b_A), and the strict
    mode-size bound |M_A| < x_A gives |M_A| <= ceil(x_A)-1.  This is finite
    conditional bookkeeping, not an analytic zero-density estimate.
    """
    conductors = tuple(conductors)
    if not isinstance(mode_budgets, Mapping):
        raise ValueError("mode_budgets must be a mapping")
    if isinstance(threshold, bool) or not isinstance(
            threshold, (int, float, Fraction)):
        raise ValueError("threshold must be a finite positive number")
    if isinstance(threshold, float):
        if not math.isfinite(threshold):
            raise ValueError("threshold must be a finite positive number")
        threshold = Fraction(str(threshold))
    else:
        threshold = Fraction(threshold)
    if threshold <= 0:
        raise ValueError("threshold must be positive")
    total = 0
    for mask in range(1 << len(conductors)):
        pattern = tuple(i for i in range(len(conductors))
                        if mask & (1 << i))
        if pattern_lcm(pattern, conductors) <= threshold:
            continue
        count, density, error = pattern_density_discrepancy(
            lower, upper, conductors, pattern)
        mode_bound = mode_budgets.get(pattern, count)
        if isinstance(mode_bound, bool) or not isinstance(
                mode_bound, (int, float, Fraction)):
            raise ValueError("mode budgets must be finite nonnegative numbers")
        if isinstance(mode_bound, float):
            if not math.isfinite(mode_bound):
                raise ValueError("mode budgets must be finite nonnegative numbers")
            mode_bound = Fraction(str(mode_bound))
        else:
            mode_bound = Fraction(mode_bound)
        if mode_bound < 0:
            raise ValueError("mode budgets must be nonnegative")
        size_bound = (upper - lower + 1) * density + error
        floor_budget = mode_bound.numerator // mode_bound.denominator
        ceil_size_minus_one = ((size_bound.numerator +
                                size_bound.denominator - 1) //
                               size_bound.denominator) - 1
        interval_size = upper - lower + 1
        total += max(0, min(interval_size, floor_budget,
                            ceil_size_minus_one))
    return total


def mode_specific_high_lcm_good_lower_bound(lower, upper, conductors,
                                             threshold, mode_budgets):
    """Lower-bound good targets in high-LCM modes from density and budgets.

    For each mode, the strict discrepancy estimate gives
    |M_A| >= floor(N*delta_A - error_A) + 1.  Subtract the integerized
    supplied bad-mode budget, clipped by the exactly counted mode size.
    Missing mode budgets use the trivial budget |M_A|, hence give no assumed
    goodness.  This is finite conditional bookkeeping only.
    """
    conductors = tuple(conductors)
    if not isinstance(mode_budgets, Mapping):
        raise ValueError("mode_budgets must be a mapping")
    if isinstance(threshold, bool) or not isinstance(
            threshold, (int, float, Fraction)):
        raise ValueError("threshold must be a finite positive number")
    if isinstance(threshold, float):
        if not math.isfinite(threshold):
            raise ValueError("threshold must be a finite positive number")
        threshold = Fraction(str(threshold))
    else:
        threshold = Fraction(threshold)
    if threshold <= 0:
        raise ValueError("threshold must be positive")
    total_good = 0
    for mask in range(1 << len(conductors)):
        pattern = tuple(i for i in range(len(conductors))
                        if mask & (1 << i))
        if pattern_lcm(pattern, conductors) <= threshold:
            continue
        count, density, error = pattern_density_discrepancy(
            lower, upper, conductors, pattern)
        raw_budget = mode_budgets.get(pattern, count)
        if isinstance(raw_budget, bool) or not isinstance(
                raw_budget, (int, float, Fraction)):
            raise ValueError("mode budgets must be finite nonnegative numbers")
        if isinstance(raw_budget, float):
            if not math.isfinite(raw_budget):
                raise ValueError("mode budgets must be finite nonnegative numbers")
            budget = Fraction(str(raw_budget))
        else:
            budget = Fraction(raw_budget)
        if budget < 0:
            raise ValueError("mode budgets must be nonnegative")
        bad_upper = min(count, budget.numerator // budget.denominator)
        density_lower = ( (upper - lower + 1) * density - error )
        mode_size_lower = max(
            0, density_lower.numerator // density_lower.denominator + 1)
        total_good += max(0, mode_size_lower - bad_upper)
    return total_good


def scaled_pattern(m, conductors, multiplier):
    """Pattern for the conditions r_i | multiplier*m."""
    conductors = tuple(conductors)
    if not _is_int_not_bool(m) or m <= 0:
        raise ValueError("m must be a positive integer")
    if not _is_int_not_bool(multiplier) or multiplier <= 0:
        raise ValueError("multiplier must be a positive integer")
    return divisibility_pattern(multiplier * m, conductors)


class DivisibilityPatternTests(unittest.TestCase):
    def test_signed_bracket_integerizations_are_monotone_and_strict_at_integers(self):
        # For fixed N>0 and E, all signed endpoint candidates are monotone
        # in the density input x.  Thus replacing exact Delta by an upper
        # budget B>=Delta cannot tighten an upper bracket.  Include exact
        # integer arguments, where strict n<z must round to ceil(z)-1.
        def floor_fraction(x):
            return x.numerator // x.denominator

        def ceil_fraction(x):
            return -((-x.numerator) // x.denominator)

        def upper_nonstrict(x, N, E):
            return floor_fraction(N * x + E)

        def upper_strict(x, N, E):
            return ceil_fraction(N * x + E) - 1

        def lower_nonstrict(x, N, E):
            return ceil_fraction(N * x - E)

        def lower_strict(x, N, E):
            return floor_fraction(N * x - E) + 1

        self.assertEqual(upper_nonstrict(Fraction(1), 1, Fraction(0)), 1)
        self.assertEqual(upper_strict(Fraction(1), 1, Fraction(0)), 0)
        self.assertEqual(lower_nonstrict(Fraction(1), 1, Fraction(0)), 1)
        self.assertEqual(lower_strict(Fraction(1), 1, Fraction(0)), 2)

        densities = tuple(Fraction(i, 12) for i in range(25))
        for N in range(1, 6):
            for E in (Fraction(0), Fraction(1, 3), Fraction(2)):
                for x, y in zip(densities, densities[1:]):
                    with self.subTest(N=N, E=E, x=x, y=y):
                        for candidate in (upper_nonstrict, upper_strict,
                                          lower_nonstrict, lower_strict):
                            self.assertLessEqual(candidate(x, N, E),
                                                 candidate(y, N, E))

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

    def test_boolean_values_are_not_integer_metadata(self):
        operations = (
            lambda: divisibility_pattern(True, (2,)),
            lambda: divisibility_pattern(2, (True,)),
            lambda: pattern_classes(True, (2,)),
            lambda: exact_pattern_count(True, 10, (2,), ()),
            lambda: exact_pattern_count(1, 10, (2,), (True,)),
            lambda: reduced_conductors((2,), True),
            lambda: pattern_period((False,)),
            lambda: pattern_lcm((True,), (2, 3)),
            lambda: scaled_pattern(True, (2,), 3),
        )
        for operation in operations:
            with self.subTest(operation=operation):
                with self.assertRaises(ValueError):
                    operation()

    def test_one_shot_conductor_iterators_are_materialized_consistently(self):
        conductors = (value for value in (2, 3, 5))
        count, density, error = pattern_density_discrepancy(
            1, 100, conductors, (0,))
        self.assertEqual(count, exact_pattern_count(1, 100, (2, 3, 5), (0,)))
        self.assertEqual(density, pattern_density((2, 3, 5), (0,)))
        self.assertEqual(error, 4)

    def test_high_lcm_aggregate_matches_direct_target_partition(self):
        conductors = (2, 3, 5, 7)
        lower, upper, threshold = 23, 800, 17
        count, _, _, _ = high_lcm_pattern_budget(
            lower, upper, conductors, threshold)
        direct = sum(
            pattern_lcm(divisibility_pattern(m, conductors), conductors)
            > threshold for m in range(lower, upper + 1)
        )
        self.assertEqual(count, direct)

    def test_high_lcm_refined_error_budget_controls_aggregate_discrepancy(self):
        for conductors in ((), (1,), (1, 1), (2, 3), (1, 2, 2), (2, 3, 5)):
            for threshold in (0, 1, 2, 5, 6):
                refined = high_lcm_refined_pattern_error_budget(
                    conductors, threshold)
                old_error = sum(
                    1 << (len(conductors) - mask.bit_count())
                    for mask in range(1 << len(conductors))
                    if pattern_lcm(
                        tuple(i for i in range(len(conductors))
                              if mask & (1 << i)), conductors) > threshold)
                self.assertLessEqual(refined, old_error)
                for lower, upper in ((-5, 5), (1, 20), (4, 4)):
                    N = upper - lower + 1
                    actual = Fraction(0)
                    density = Fraction(0)
                    strict_mode_lower = 0
                    strict_mode_upper = 0
                    for mask in range(1 << len(conductors)):
                        pattern = tuple(i for i in range(len(conductors))
                                        if mask & (1 << i))
                        if pattern_lcm(pattern, conductors) > threshold:
                            mode_count = sum(
                                tuple(i for i, r in enumerate(conductors)
                                      if m % r == 0) == pattern
                                for m in range(lower, upper + 1))
                            actual += mode_count
                            density += pattern_density(conductors, pattern)
                            e = 1 << (len(conductors) - len(pattern))
                            x = N * pattern_density(conductors, pattern) + e
                            y = N * pattern_density(conductors, pattern) - e
                            strict_mode_lower += (
                                y.numerator // y.denominator + 1)
                            strict_mode_upper += (
                                -((-x.numerator) // x.denominator) - 1)
                    self.assertLessEqual(
                        abs(actual - N * density), refined,
                        msg=(conductors, threshold, lower, upper,
                             actual, density, refined))
                    real_cap = N * density + refined
                    integer_cap = real_cap.numerator // real_cap.denominator
                    self.assertLessEqual(actual, integer_cap)
                    lower_real = N * density - refined
                    aggregate_lower = max(
                        0, -((-lower_real.numerator) // lower_real.denominator))
                    self.assertGreaterEqual(actual, aggregate_lower)
                    self.assertGreaterEqual(actual,
                                            max(0, strict_mode_lower))
                    self.assertLessEqual(actual,
                                         min(N, strict_mode_upper))
                    if lower > 0:
                        signed_upper = consolidated_high_lcm_interval_bracket(
                            lower, upper, conductors, threshold)[1]
                        # Both bounds are valid integer upper bounds, so their
                        # minimum remains valid and can combine distinct
                        # aggregate and signed-endpoint information.
                        self.assertLessEqual(actual,
                                             min(integer_cap, signed_upper))

    def test_high_lcm_refined_error_budget_empty_and_unit_edges(self):
        self.assertEqual(high_lcm_refined_pattern_error_budget((), 1), 0)
        self.assertEqual(high_lcm_refined_pattern_error_budget((1, 1), 1), 0)
        self.assertEqual(high_lcm_refined_pattern_error_budget((2, 3), 6), 0)
        with self.assertRaises(ValueError):
            high_lcm_refined_pattern_error_budget((2, 0), 1)
        with self.assertRaises(ValueError):
            high_lcm_refined_pattern_error_budget((2,), -1)

    def test_signed_upper_can_improve_refined_aggregate_without_candidate_domination(self):
        # On [1,1] the refined aggregate cap is one while signed endpoints
        # certify the exact zero.  This is one direction, not evidence that
        # neither construction universally dominates the other.
        error = high_lcm_refined_pattern_error_budget((2,), 1)
        self.assertEqual(error, Fraction(1, 2))
        real_cap = Fraction(1, 2) + error
        self.assertEqual(real_cap.numerator // real_cap.denominator, 1)
        self.assertEqual(consolidated_high_lcm_interval_bracket(
            1, 1, (2,), 1)[:2], (0, 0))
        # Nor does every raw endpoint budget lie below the per-divisor grid
        # error cap. On [2,2], c_2=1 and b={2/2}=0 give U_U=1>1/2.
        # It is a strict endpoint relaxation; integerization is a separate step.
        raw_right_endpoint_budget = 1 - Fraction(2 % 2, 2)
        self.assertGreater(raw_right_endpoint_budget, error)
        self.assertEqual(consolidated_high_lcm_interval_bracket(
            2, 2, (2,), 1)[:2], (1, 1))

    def test_mode_specific_high_lcm_bound_respects_supplied_budgets(self):
        conductors = (2, 3, 5)
        lower, upper, threshold = 1, 180, 5
        all_patterns = [tuple(i for i in range(len(conductors))
                              if mask & (1 << i))
                        for mask in range(1 << len(conductors))]
        budgets = {pattern: 0 for pattern in all_patterns}
        high_patterns = [pattern for pattern in all_patterns
                         if pattern_lcm(pattern, conductors) > threshold]
        self.assertTrue(high_patterns)
        budgets[high_patterns[0]] = 1
        bound = mode_specific_high_lcm_bound(
            lower, upper, conductors, threshold, budgets)
        self.assertLessEqual(bound, 1)

    def test_mode_specific_bound_can_force_empty_high_lcm_bad_set(self):
        conductors = (2, 3, 5)
        all_patterns = [tuple(i for i in range(len(conductors))
                              if mask & (1 << i))
                        for mask in range(1 << len(conductors))]
        budgets = {pattern: Fraction(0) for pattern in all_patterns}
        self.assertEqual(mode_specific_high_lcm_bound(
            1, 180, conductors, 5, budgets), 0)

    def test_mode_specific_bound_integerizes_each_source(self):
        conductors = (2, 3)
        budgets = {(0,): Fraction(9, 10), (1,): Fraction(9, 10),
                   (): Fraction(9, 10), (0, 1): Fraction(9, 10)}
        # Q=1 selects the three nonempty LCM modes. Each mode budget is <1,
        # so each corresponding integer bad subset must be empty.
        self.assertEqual(mode_specific_high_lcm_bound(
            1, 100, conductors, Fraction(1), budgets), 0)
        for invalid in (True, float("nan"), 0, -1):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    mode_specific_high_lcm_bound(1, 10, conductors,
                                                 invalid, {})
        with self.assertRaises(ValueError):
            mode_specific_high_lcm_bound(1, 100, conductors, 1,
                                         {(0,): True})

    def test_mode_specific_good_lower_bound(self):
        # For r=2 on [1,10], the mode has density 1/2 and error <1, so
        # its exact size is at least floor(5-1)+1=5.  A budget of 3 bad
        # targets leaves at least 2 good targets in this mode.
        self.assertEqual(mode_specific_high_lcm_good_lower_bound(
            1, 10, (2,), 1, {(0,): 3}), 2)
        self.assertEqual(mode_specific_high_lcm_good_lower_bound(
            1, 10, (2,), 1, {}), 0)
        # Strict integerization remains valid at integral and negative values.
        self.assertEqual(
            (Fraction(5) - 1).numerator // (Fraction(5) - 1).denominator + 1,
            5)
        self.assertEqual(
            (Fraction(-2)).numerator // Fraction(-2).denominator + 1, -1)
        # Fractional budgets floor before subtraction; budgets at/above the
        # exact mode size leave no certified good target.
        self.assertEqual(mode_specific_high_lcm_good_lower_bound(
            1, 10, (2,), 1, {(0,): Fraction(2, 3)}), 5)
        self.assertEqual(mode_specific_high_lcm_good_lower_bound(
            1, 10, (2,), 1, {(0,): 3}), 2)
        self.assertEqual(mode_specific_high_lcm_good_lower_bound(
            1, 10, (2,), 1, {(0,): 5}), 0)
        self.assertEqual(mode_specific_high_lcm_good_lower_bound(
            1, 10, (2,), 1, {(0,): 15}), 0)
        # The contradictory repeated-index pattern is empty; it must not
        # contribute a positive lower bound even with a large bad budget.
        self.assertEqual(mode_specific_high_lcm_good_lower_bound(
            1, 10, (2, 2), 1, {(0,): 10, (1,): 10, (0, 1): 10}), 0)

    def test_mode_specific_good_lower_bound_matches_direct_modes(self):
        conductors = (2, 3, 5)
        lower, upper, threshold = 1, 180, 5
        patterns = [tuple(i for i in range(len(conductors))
                          if mask & (1 << i))
                    for mask in range(1 << len(conductors))]
        budgets = {pattern: 1 for pattern in patterns}
        lower_bound = mode_specific_high_lcm_good_lower_bound(
            lower, upper, conductors, threshold, budgets)
        grouped = {}
        for m in range(lower, upper + 1):
            pattern = divisibility_pattern(m, conductors)
            if pattern_lcm(pattern, conductors) > threshold:
                grouped.setdefault(pattern, []).append(m)
        bad = {pattern: values[0] for pattern, values in grouped.items()}
        direct_good = sum(len(values) - int(pattern in bad)
                          for pattern, values in grouped.items())
        self.assertLessEqual(lower_bound, direct_good)

    def test_mode_specific_good_lower_bound_small_grid_oracle(self):
        from itertools import product
        conductor_lists = ((), (1,), (2,), (2, 2), (2, 3), (2, 3, 4))
        intervals = tuple((lower, upper)
                          for lower in range(1, 5)
                          for upper in range(lower, min(7, lower + 3) + 1))
        thresholds = (Fraction(1, 2), Fraction(1), Fraction(2),
                      Fraction(3), Fraction(5))
        budgets = (Fraction(0), Fraction(1, 2), Fraction(1),
                   Fraction(3, 2), Fraction(3))
        checked = 0
        for conductors, (lower, upper), threshold, budget in product(
                conductor_lists, intervals, thresholds, budgets):
            counts = {}
            for target in range(lower, upper + 1):
                pattern = divisibility_pattern(target, conductors)
                if pattern_lcm(pattern, conductors) > threshold:
                    counts[pattern] = counts.get(pattern, 0) + 1
            mode_caps = {pattern: min(count, budget.numerator // budget.denominator)
                         for pattern, count in counts.items()}
            worst_case_good = sum(
                count - mode_caps[pattern]
                for pattern, count in counts.items())
            lower_bound = mode_specific_high_lcm_good_lower_bound(
                lower, upper, conductors, threshold, mode_caps)
            with self.subTest(conductors=conductors, interval=(lower, upper),
                              threshold=threshold, budget=budget):
                self.assertLessEqual(lower_bound, worst_case_good)
                self.assertLessEqual(lower_bound, upper - lower + 1)
            checked += 1
        self.assertEqual(checked, 2400)

    def test_mode_specific_strict_size_integer_and_noninteger_endpoints(self):
        # For the full (2,3) mode on [1,6], x=N*delta+e=2 exactly.
        # Since the mode count is strictly below x, the correct integer cap is 1.
        self.assertEqual(mode_specific_high_lcm_bound(
            1, 6, (2, 3), 5, {(0, 1): 100}), 1)
        # A contradictory duplicate-index pattern is impossible, but the
        # generic discrepancy cap need not identify that: here delta=0,e=2,
        # x=2, so the strict cap remains 1.  Exact mode enumeration gives 0.
        self.assertEqual(exact_pattern_count(1, 1, (2, 2), (0,)), 0)
        self.assertEqual(math.ceil(Fraction(2)) - 1, 1)
        # On [1,1], x=1/6+1=7/6, so ceil(x)-1 is again 1.
        self.assertEqual(mode_specific_high_lcm_bound(
            1, 1, (2, 3), 5, {(0, 1): 100}), 1)
        # The interval has one target.  Even when the discrepancy allowance
        # for a singleton mode exceeds one, a separate N cap keeps the bound
        # within the interval cardinality.
        self.assertEqual(mode_specific_high_lcm_bound(
            1, 1, (2, 2, 2), 1, {(0,): 100}), 1)
        self.assertEqual(exact_pattern_count(1, 1, (2, 3), (0, 1)), 0)
        with self.assertRaises(ValueError):
            mode_specific_high_lcm_bound(1, 10, (2,), 1, None)
        with self.assertRaises(ValueError):
            mode_specific_high_lcm_good_lower_bound(1, 10, (2,), 1, None)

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

    def test_even_block_scaled_pattern_counts_use_half_interval(self):
        # m=2n maps the even targets in [X/2, X] to a half-sized integer
        # interval.  Pattern membership reduces using 2*C, but the LCM cutoff
        # remains the original conductor LCM.
        conductors = (2, 3, 5, 8, 9)
        multiplier = 7  # C in r_i | C*m; 2*C is used after m=2n.
        threshold = 12
        for X in (40, 41):  # Exercise both aligned and unaligned endpoints.
            lower_n = (X + 3) // 4
            upper_n = X // 2
            reduced = reduced_conductors(conductors, 2 * multiplier)
            patterns = [tuple(i for i in range(len(conductors))
                              if mask & (1 << i))
                        for mask in range(1 << len(conductors))]
            total = 0
            high_lcm = 0
            direct_high_lcm = 0
            for pattern in patterns:
                exact = exact_pattern_count(
                    lower_n, upper_n, reduced, pattern)
                direct_targets = [
                    n for n in range(lower_n, upper_n + 1)
                    if divisibility_pattern(2 * multiplier * n,
                                            conductors) == pattern
                ]
                self.assertEqual(exact, len(direct_targets),
                                 msg=(X, pattern, exact, direct_targets))
                total += exact
                if pattern_lcm(pattern, conductors) > threshold:
                    high_lcm += exact
                    direct_high_lcm += len(direct_targets)
            self.assertEqual(total, upper_n - lower_n + 1)
            self.assertEqual(high_lcm, direct_high_lcm)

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

    def test_uniform_pattern_density_discrepancy_on_small_intervals(self):
        for conductors, lower, upper in (
            ((2, 3, 5), 1, 71), ((1, 3, 3, 5), 17, 149),
            ((4, 6, 9), 10, 211), ((), 7, 31),
        ):
            for interval_lower, interval_upper in (
                    (lower, upper), (lower, lower), (upper, upper)):
                for mask in range(1 << len(conductors)):
                    pattern = tuple(i for i in range(len(conductors))
                                    if mask & (1 << i))
                    count, density, bound = pattern_density_discrepancy(
                        interval_lower, interval_upper, conductors, pattern)
                    discrepancy = abs(Fraction(count) -
                                      (interval_upper - interval_lower + 1)
                                      * density)
                    self.assertLess(discrepancy, bound)

    def test_pattern_density_discrepancy_includes_negative_integer_endpoints(self):
        # The proposition is valid for arbitrary integer intervals, not only
        # positive targets; use direct divisibility as an independent oracle.
        for conductors in ((), (1,), (2, 3), (2, 2, 5)):
            for lower, upper in ((-7, -7), (-6, -2), (-1, 3),
                                 (0, 0), (-4, 5)):
                N = upper - lower + 1
                for mask in range(1 << len(conductors)):
                    pattern = tuple(i for i in range(len(conductors))
                                    if mask & (1 << i))
                    count = sum(
                        tuple(i for i, r in enumerate(conductors)
                              if m % r == 0) == pattern
                        for m in range(lower, upper + 1))
                    density = pattern_density(conductors, pattern)
                    discrepancy = abs(Fraction(count) - N * density)
                    complement = tuple(i for i in range(len(conductors))
                                       if i not in pattern)
                    grid_bound = Fraction(0)
                    for submask in range(1 << len(complement)):
                        selected = pattern + tuple(
                            complement[j] for j in range(len(complement))
                            if submask & (1 << j))
                        d = lcm(*(conductors[i] for i in selected)) if selected else 1
                        grid_bound += 1 - Fraction(1, d)
                    self.assertLessEqual(discrepancy, grid_bound)
                    period = pattern_period(conductors)
                    q_A = pattern_lcm(pattern, conductors)
                    uniform_bound = (1 << (len(conductors) - len(pattern))) * (
                        1 - Fraction(1, period))
                    empty_term_refined = (
                        ((1 << (len(conductors) - len(pattern))) - 1)
                        * (1 - Fraction(1, period))
                        + (1 - Fraction(1, q_A)))
                    self.assertLessEqual(grid_bound, uniform_bound)
                    self.assertLessEqual(grid_bound, empty_term_refined)
                    self.assertLessEqual(discrepancy, uniform_bound)
                    self.assertLessEqual(discrepancy, empty_term_refined)
                    self.assertLess(grid_bound,
                                    1 << (len(conductors) - len(pattern)))
                    self.assertLess(discrepancy,
                                    Fraction(1 << (len(conductors)
                                                   - len(pattern))))

    def test_uniform_mode_error_bound_equality_criterion(self):
        # The sum of per-divisor grid bounds equals the uniform period cap
        # exactly iff every d_J=ell; since J=empty has d_J=q_A, this is
        # equivalent to q_A=ell (for ell>1).  At ell=1 every error is zero.
        from itertools import product
        for length in range(4):
            for conductors in product(range(1, 5), repeat=length):
                period = pattern_period(conductors)
                for mask in range(1 << length):
                    pattern = tuple(i for i in range(length)
                                    if mask & (1 << i))
                    complement = tuple(i for i in range(length)
                                       if i not in pattern)
                    sum_bound = Fraction(0)
                    for submask in range(1 << len(complement)):
                        selected = pattern + tuple(
                            complement[j] for j in range(len(complement))
                            if submask & (1 << j))
                        d = lcm(*(conductors[i] for i in selected)) if selected else 1
                        self.assertEqual(period % d, 0)
                        sum_bound += 1 - Fraction(1, d)
                    q_A = pattern_lcm(pattern, conductors)
                    uniform = (1 << (length - len(pattern))) * (
                        1 - Fraction(1, period))
                    with self.subTest(conductors=conductors, pattern=pattern):
                        self.assertLessEqual(sum_bound, uniform)
                        self.assertEqual(sum_bound == uniform,
                                         period == 1 or q_A == period)
                        if period > 1 and q_A < period:
                            self.assertLess(sum_bound, uniform)

        # Equality of the discrepancy budget is not equality of the actual
        # discrepancy: one-mode, one-point example with q_A=ell=3.
        conductors, pattern = (3,), (0,)
        density = pattern_density(conductors, pattern)
        count = exact_pattern_count(1, 1, conductors, pattern)
        sum_bound = Fraction(2, 3)
        actual_discrepancy = abs(Fraction(count) - density)
        self.assertEqual(pattern_period(conductors), 3)
        self.assertEqual(pattern_lcm(pattern, conductors), 3)
        self.assertEqual(sum_bound, 1 - Fraction(1, 3))
        self.assertEqual(actual_discrepancy, Fraction(1, 3))
        self.assertLess(actual_discrepancy, sum_bound)

    def test_multiple_count_grid_bound_is_sharp_for_each_modulus(self):
        # The floor identity works across zero and at negative endpoints too.
        # The per-modulus constant is attained at [d,d], including d=1.
        for d in range(1, 13):
            grid_bound = 1 - Fraction(1, d)
            self.assertEqual(abs(Fraction(1) - Fraction(1, d)), grid_bound)
            for lower in range(-2 * d, 2 * d + 1):
                for length in range(1, 2 * d + 1):
                    upper = lower + length - 1
                    count = upper // d - (lower - 1) // d
                    direct = sum(m % d == 0 for m in range(lower, upper + 1))
                    self.assertEqual(count, direct)
                    self.assertLessEqual(abs(Fraction(count) - Fraction(length, d)),
                                         grid_bound)

    def test_uniform_pattern_error_bound_without_enumerating_huge_period(self):
        conductors = (2**127 - 1, 3**83, 5**61, 7**47)
        lower = 10**90 + 123
        upper = lower + 10**60 + 37
        count, density, bound = pattern_density_discrepancy(
            lower, upper, conductors, (0, 2))
        self.assertLess(
            abs(Fraction(count) - (upper - lower + 1) * density), bound)
        self.assertEqual(bound, 4)

    def test_high_lcm_dual_error_bound_uses_complement(self):
        conductors = (2, 3)
        actual = sum(
            pattern_lcm(divisibility_pattern(m, conductors), conductors) > 1
            for m in range(1, 31)
        )
        # Direct high-side error gives 24; complement-side discrepancy
        # improves this to 23, still an upper bound for the exact count 20.
        self.assertEqual(actual, 20)
        bracket = consolidated_high_lcm_interval_bracket(
            1, 30, conductors, 1)
        self.assertEqual(bracket, (20, 20, Fraction(2, 3), 3))
        self.assertEqual(high_lcm_dual_error_bound(
            1, 30, conductors, Fraction(1)), 23)

    def test_high_lcm_dual_bound_on_small_pattern_grid(self):
        for conductors in ((), (2,), (2, 3), (1, 3, 3)):
            for threshold in (Fraction(1), Fraction(2), Fraction(5, 2),
                              Fraction(6)):
                lower, upper = 3, 47
                actual = sum(
                    pattern_lcm(divisibility_pattern(m, conductors),
                                conductors) > threshold
                    for m in range(lower, upper + 1)
                )
                self.assertLessEqual(actual, high_lcm_dual_error_bound(
                    lower, upper, conductors, threshold))
        # If every mode is high (Q<1), the complement is empty and the
        # bound must retain N rather than applying a strict empty-sum bound.
        self.assertEqual(high_lcm_dual_error_bound(
            1, 30, (2, 3), Fraction(1, 2)), 30)
        # If no mode is high, the count is exactly zero.
        self.assertEqual(high_lcm_dual_error_bound(
            1, 30, (2, 3), Fraction(6)), 0)
        with self.assertRaises(ValueError):
            high_lcm_dual_error_bound(2, 1, (2,), 1)

    def test_conductor_log_moment_markov_bound_controls_periodic_tail(self):
        conductors = (2, 3, 5, 7)
        threshold = 5
        period, counts = periodic_pattern_counts(conductors)
        high_density = sum(
            Fraction(count, period)
            for pattern, count in counts.items()
            if pattern_lcm(pattern, conductors) > threshold
        )
        bound = conductor_log_tail_density_bound(conductors, threshold)
        # Floating logs are used only for this numerical regression oracle.
        self.assertLessEqual(float(high_density), bound + 1e-12)
        for invalid in (True, 1, float("nan"), float("inf")):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    conductor_log_tail_density_bound(conductors, invalid)

    def test_correlation_aware_prime_log_moment_coefficients(self):
        # For r=(2,4), the p=2,k=1 event is just 2|m (density 1/2),
        # not the union-bound value 1/2+1/4; k=2 contributes 1/4.
        corrected = conductor_prime_log_moment_coefficients((2, 4))
        self.assertEqual(corrected, {2: Fraction(3, 4)})
        naive = Fraction(1, 2) + Fraction(2, 4)
        self.assertEqual(naive, 1)
        self.assertLess(corrected[2], naive)
        for conductors in ((), (1, 1), (2, 3, 6), (4, 8, 9, 18)):
            corrected = conductor_prime_log_moment_coefficients(conductors)
            factors = [_prime_factor_exponents(r) for r in conductors]
            for p, coefficient in corrected.items():
                union_bound = sum(Fraction(f.get(p, 0), r)
                                  for r, f in zip(conductors, factors))
                self.assertLessEqual(coefficient, union_bound)
            direct = {}
            for mask in range(1 << len(conductors)):
                pattern = tuple(i for i in range(len(conductors))
                                if mask & (1 << i))
                q = pattern_lcm(pattern, conductors)
                density = pattern_density(conductors, pattern)
                for p, exponent in _prime_factor_exponents(q).items():
                    direct[p] = direct.get(p, Fraction(0)) + density * exponent
            self.assertEqual(corrected, direct)

    def test_exact_second_log_moment_coefficients_match_period_oracle(self):
        # The coefficient for a pair of prime-power layers is the density
        # that both union-events occur; this is not the product of marginals.
        for conductors in ((), (2, 4), (1, 1), (2, 3, 6),
                           (4, 8, 9, 18)):
            coefficients = conductor_log_second_moment_coefficients(
                conductors)
            period, counts = periodic_pattern_counts(conductors)
            direct = {}
            for pattern, count in counts.items():
                q = pattern_lcm(pattern, conductors)
                factors = _prime_factor_exponents(q)
                layers = tuple((p, k) for p, exponent in factors.items()
                               for k in range(1, exponent + 1))
                for left in layers:
                    for right in layers:
                        key = (left, right)
                        direct[key] = direct.get(key, Fraction(0)) + \
                            Fraction(count, period)
            self.assertEqual(coefficients, direct)
            for (left, right), density in coefficients.items():
                self.assertGreaterEqual(density, 0)
                self.assertLessEqual(density, 1)
                self.assertEqual(coefficients[(right, left)], density)
        shared = conductor_log_second_moment_coefficients((2, 4))
        self.assertEqual(shared[((2, 1), (2, 1))], Fraction(1, 2))
        self.assertEqual(shared[((2, 1), (2, 2))], Fraction(1, 4))

    def test_integer_support_affine_lcm_tail_bound(self):
        for conductors in ((), (2,), (2, 4), (2, 3, 6), (1, 1)):
            period, _ = periodic_pattern_counts(conductors)
            for threshold in (Fraction(1), Fraction(3, 2), Fraction(2),
                              Fraction(3), Fraction(4)):
                actual = Fraction(sum(
                    pattern_lcm(divisibility_pattern(m, conductors),
                                conductors) > threshold
                    for m in range(1, period + 1)), period)
                bound = conductor_lcm_affine_tail_bound(
                    conductors, threshold)
                self.assertLessEqual(actual, bound,
                                     msg=(conductors, threshold, actual, bound))
        moment = conductor_lcm_first_moment((2, 4))
        self.assertEqual(moment, Fraction(2))
        actual = Fraction(sum(
            pattern_lcm(divisibility_pattern(m, (2, 4)), (2, 4)) > 2
            for m in range(1, 4 + 1)), 4)
        bound = conductor_lcm_affine_tail_bound((2, 4), Fraction(2))
        self.assertEqual(actual, Fraction(1, 4))
        self.assertEqual(bound, Fraction(1, 2))
        self.assertLess(bound, Fraction(2, 3))  # ordinary E[q]/3 Markov
        self.assertEqual(conductor_lcm_affine_tail_bound((), 1), 0)
        self.assertEqual(conductor_lcm_affine_tail_bound((2, 4), 4),
                         Fraction(1, 4))
        for invalid in (Fraction(1, 2), True, float("inf")):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    conductor_lcm_affine_tail_bound((2, 4), invalid)
        for operation in (
                lambda: conductor_lcm_first_moment((True,)),
                lambda: conductor_lcm_affine_tail_bound((0,), 2),
                lambda: conductor_log_second_moment_coefficients((False,))):
            with self.subTest(operation=operation):
                with self.assertRaises(ValueError):
                    operation()

    def test_affine_tail_bound_dominates_clipped_markov_bound(self):
        # For n=floor(Q)>=1, compare min(1,(M-1)/n) with
        # min(1,M/(n+1)).  The former is strictly smaller exactly for M<n+1.
        for n in range(1, 12):
            for numerator in range(2, 4 * (n + 3) + 1):
                moment = Fraction(numerator, 4)
                if moment < 1:
                    continue
                affine = min(Fraction(1), (moment - 1) / n)
                markov = min(Fraction(1), moment / (n + 1))
                self.assertLessEqual(affine, markov,
                                     msg=(n, moment, affine, markov))
                self.assertEqual(affine < markov, moment < n + 1,
                                 msg=(n, moment, affine, markov))

        # The affine bound is sharp from only integer support q>=1 and M.
        # For M in [1,n+1], use mass at 1 and n+1; beyond n+1, support
        # entirely above the tail threshold makes the best bound equal one.
        for n in range(1, 8):
            for moment in (Fraction(1), Fraction(3, 2), Fraction(n),
                           Fraction(n + 1), Fraction(n + 3, 2)):
                bound = min(Fraction(1), (moment - 1) / n)
                if moment <= n + 1:
                    tail_probability = (moment - 1) / n
                else:
                    tail_probability = Fraction(1)
                self.assertEqual(tail_probability, bound,
                                 msg=(n, moment, bound))

    def test_second_moment_cantelli_tail_budget(self):
        for conductors in ((), (2,), (2, 4), (2, 3, 6), (1, 1)):
            period, _ = periodic_pattern_counts(conductors)
            values = [pattern_lcm(divisibility_pattern(m, conductors),
                                  conductors)
                      for m in range(1, period + 1)]
            mean = Fraction(sum(values), period)
            second = Fraction(sum(q * q for q in values), period)
            variance = second - mean * mean
            self.assertEqual(conductor_lcm_first_moment(conductors), mean)
            self.assertEqual(conductor_lcm_second_moment(conductors), second)
            self.assertGreaterEqual(variance, 0)
            for threshold in (Fraction(1), Fraction(3, 2), Fraction(2),
                              Fraction(3), Fraction(4), Fraction(6)):
                actual = Fraction(sum(q > threshold for q in values), period)
                bound = conductor_lcm_second_moment_tail_bound(
                    conductors, threshold)
                affine = conductor_lcm_affine_tail_bound(
                    conductors, threshold)
                self.assertLessEqual(actual, bound)
                self.assertLessEqual(bound, affine)

        self.assertEqual(conductor_lcm_second_moment((2, 4)), Fraction(11, 2))
        self.assertEqual(conductor_lcm_second_moment_tail_bound((2, 4), 2),
                         Fraction(1, 2))
        self.assertEqual(conductor_lcm_second_moment_tail_bound((2, 4), 3),
                         Fraction(3, 11))
        self.assertEqual(conductor_lcm_second_moment_tail_bound((), 1), 0)
        for invalid in (Fraction(1, 2), True, float("nan"), float("inf")):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    conductor_lcm_second_moment_tail_bound((2, 4), invalid)

    def test_support_restricted_moment_lp_bound(self):
        conductors = (2, 3)
        period, counts = periodic_pattern_counts(conductors)
        actual_tail = Fraction(sum(
            pattern_lcm(pattern, conductors) > 2
            for pattern, count in counts.items() for _ in range(count)),
            period)
        lp_bound = conductor_lcm_support_moment_tail_bound(conductors, 2)
        affine = conductor_lcm_affine_tail_bound(conductors, 2)
        cantelli = conductor_lcm_second_moment_tail_bound(conductors, 2)
        self.assertEqual(conductor_lcm_first_moment(conductors),
                         Fraction(5, 2))
        self.assertEqual(conductor_lcm_second_moment(conductors),
                         Fraction(55, 6))
        self.assertEqual(actual_tail, Fraction(1, 3))
        self.assertEqual(lp_bound, Fraction(8, 15))
        self.assertLess(lp_bound, affine)
        self.assertLess(lp_bound, cantelli)
        self.assertGreaterEqual(actual_tail, 0)
        self.assertLessEqual(actual_tail, lp_bound)

        # Degenerate one-point support and threshold above all support values.
        self.assertEqual(conductor_lcm_support_moment_tail_bound((), 1), 0)
        self.assertEqual(conductor_lcm_support_moment_tail_bound((2, 4), 4),
                         0)
        for invalid in (Fraction(1, 2), True, float("nan"), float("inf")):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    conductor_lcm_support_moment_tail_bound((2, 3), invalid)

    def test_support_moment_lp_bounds_small_period_oracles(self):
        conductor_lists = [()]
        conductor_lists.extend(product(range(1, 6), repeat=1))
        conductor_lists.extend(product(range(1, 6), repeat=2))
        conductor_lists.extend(product(range(1, 5), repeat=3))
        for conductors in conductor_lists:
            period, _ = periodic_pattern_counts(conductors)
            q_values = [pattern_lcm(divisibility_pattern(m, conductors),
                                    conductors)
                        for m in range(1, period + 1)]
            exact_mean = Fraction(sum(q_values), period)
            exact_second = Fraction(sum(q * q for q in q_values), period)
            lp_bounds = []
            affine_bounds = []
            cantelli_bounds = []
            for threshold in (Fraction(1), Fraction(3, 2), Fraction(2),
                              Fraction(3), Fraction(6)):
                exact_tail = Fraction(sum(q > threshold for q in q_values),
                                      period)
                self.assertEqual(conductor_lcm_first_moment(conductors),
                                 exact_mean, msg=(conductors, "M1"))
                self.assertEqual(conductor_lcm_second_moment(conductors),
                                 exact_second, msg=(conductors, "M2"))
                lp_bound = conductor_lcm_support_moment_tail_bound(
                    conductors, threshold)
                interpolation_bound = _independent_support_lp_oracle(
                    set(q_values), exact_mean, exact_second, threshold)
                moment_bound = conductor_lcm_second_moment_tail_bound(
                    conductors, threshold)
                affine_bound = conductor_lcm_affine_tail_bound(
                    conductors, threshold)
                lp_bounds.append(lp_bound)
                affine_bounds.append(affine_bound)
                cantelli_bounds.append(moment_bound)
                self.assertEqual(lp_bound, interpolation_bound,
                    msg=(conductors, threshold, lp_bound,
                         interpolation_bound))
                self.assertLessEqual(exact_tail, lp_bound,
                    msg=(conductors, threshold, exact_tail, lp_bound))
                self.assertLessEqual(lp_bound, moment_bound,
                    msg=(conductors, threshold, lp_bound, moment_bound))
            for bounds in (lp_bounds, affine_bounds, cantelli_bounds):
                self.assertTrue(all(left >= right
                                    for left, right in zip(bounds, bounds[1:])),
                                msg=(conductors, bounds))

    def test_periodic_tail_density_bound_does_not_transfer_to_arbitrary_block(self):
        conductors = (2, 3)
        threshold = 2
        periodic_lp = conductor_lcm_support_moment_tail_bound(
            conductors, threshold)
        self.assertEqual(periodic_lp, Fraction(8, 15))
        singleton_q = pattern_lcm(divisibility_pattern(6, conductors),
                                  conductors)
        self.assertEqual(singleton_q, 6)
        singleton_tail_count = int(singleton_q > threshold)
        self.assertEqual(singleton_tail_count, 1)
        self.assertGreater(singleton_tail_count,
                           periodic_lp * 1)  # Not a block-density bound.
        full_count, full_density, _ = consolidated_high_lcm_interval_bound(
            1, 6, conductors, threshold)
        self.assertEqual((full_count, full_density),
                         (2, Fraction(1, 3)))
        full_lower, full_upper, bracket_density, l1 = \
            consolidated_high_lcm_interval_bracket(
                1, 6, conductors, threshold)
        self.assertEqual((full_lower, full_upper, bracket_density, l1),
                         (2, 2, Fraction(1, 3), 1))
        lp_only_full_upper = (6 * periodic_lp).numerator // (
            6 * periodic_lp).denominator
        self.assertEqual(6 * periodic_lp, Fraction(16, 5))
        self.assertEqual(lp_only_full_upper, 3)
        self.assertGreater(lp_only_full_upper, full_upper)
        # With the one-term signed bracket, the two upper candidates are
        # floor(Nx) and ceil(Nx+1)-1.  The exact density gives 2; LP and
        # affine plug-ins give 3 and 4, respectively.
        def ceil_fraction(x):
            return -((-x.numerator) // x.denominator)

        def one_term_upper_candidates(x):
            return (6 * x.numerator // x.denominator,
                    ceil_fraction(6 * x + 1) - 1)

        self.assertEqual(one_term_upper_candidates(Fraction(1, 3)), (2, 2))
        self.assertEqual(one_term_upper_candidates(periodic_lp), (3, 4))
        self.assertEqual(one_term_upper_candidates(Fraction(3, 4)), (4, 5))

    def test_consolidated_high_lcm_interval_bound(self):
        conductors = (2, 3)
        count, density, l1 = consolidated_high_lcm_interval_bound(
            1, 30, conductors, 1)
        actual = sum(
            pattern_lcm(divisibility_pattern(m, conductors), conductors) > 1
            for m in range(1, 31)
        )
        self.assertEqual((count, density, l1),
                         (20, Fraction(2, 3), 3))
        self.assertEqual(actual, 20)
        old_count, _, old_error, _ = high_lcm_pattern_budget(
            1, 30, conductors, 1)
        self.assertEqual(old_count, actual)
        self.assertEqual(old_error, 5)
        self.assertLess(l1, old_error)

        # Cancellation removes redundant mode terms completely for (2,4).
        count, density, l1 = consolidated_high_lcm_interval_bound(
            1, 100, (2, 4), 1)
        self.assertEqual((count, density, l1), (50, Fraction(1, 2), 1))
        self.assertEqual(consolidated_high_lcm_interval_bound(
            1, 100, (2, 3), 6), (0, Fraction(0), 0))

        for conductors in ((2, 3), (2, 4), (2, 3, 5), (4, 6, 9),
                           (1, 2, 6), (6, 6, 10)):
            for threshold in (0, 1, 2, 3, 5, 10, 20):
                for lower in range(1, 8):
                    upper = lower + 8
                    bound, _, _ = consolidated_high_lcm_interval_bound(
                        lower, upper, conductors, threshold)
                    lower_bound, upper_bound, _, _ = \
                        consolidated_high_lcm_interval_bracket(
                            lower, upper, conductors, threshold)
                    exact = sum(
                        pattern_lcm(divisibility_pattern(m, conductors),
                                    conductors) > threshold
                        for m in range(lower, upper + 1)
                    )
                    self.assertLessEqual(exact, bound,
                        msg=(conductors, threshold, lower, upper,
                             exact, bound))
                    self.assertLessEqual(lower_bound, exact,
                        msg=(conductors, threshold, lower, upper,
                             lower_bound, exact))
                    self.assertLessEqual(exact, upper_bound,
                        msg=(conductors, threshold, lower, upper,
                             exact, upper_bound))
                    self.assertEqual(bound, upper_bound)
                    _, density, old_error, _ = high_lcm_pattern_budget(
                        lower, upper, conductors, threshold)
                    old_real = (upper - lower + 1) * density + old_error
                    old_high_only = ((old_real.numerator +
                                      old_real.denominator - 1) //
                                     old_real.denominator) - 1
                    self.assertLessEqual(bound,
                        min(upper - lower + 1, max(0, old_high_only)))
                    if threshold > 0:
                        dual = high_lcm_dual_error_bound(
                            lower, upper, conductors, threshold)
                        self.assertLessEqual(bound, dual,
                            msg=(conductors, threshold, lower, upper,
                                 bound, dual))

        # Explicit singleton and exact-threshold endpoint cases.  A mode
        # whose LCM equals Q must be excluded because the event is q_A > Q.
        for conductors in ((2,), (2, 4), (2, 3), (1, 1), ()):
            for target in range(1, 13):
                for threshold in (0, 1, 2, 3, 4, 6, 12):
                    bound, _, _ = consolidated_high_lcm_interval_bound(
                        target, target, conductors, threshold)
                    lower_bound, upper_bound, _, _ = \
                        consolidated_high_lcm_interval_bracket(
                            target, target, conductors, threshold)
                    q_value = pattern_lcm(
                        divisibility_pattern(target, conductors),
                        conductors)
                    actual = int(q_value > threshold)
                    self.assertLessEqual(actual, bound,
                        msg=(conductors, target, threshold, actual, bound))
                    self.assertLessEqual(lower_bound, actual)
                    self.assertLessEqual(actual, upper_bound)
                    self.assertEqual(bound, upper_bound)
                    if q_value == threshold:
                        # Exact threshold is excluded by the strict condition.
                        self.assertEqual(actual, 0)
                    support_max = max(
                        pattern_lcm(tuple(i for i in range(len(conductors))
                                          if mask & (1 << i)), conductors)
                        for mask in range(1 << len(conductors)))
                    if threshold >= support_max:
                        self.assertEqual(bound, 0)

    def test_lcm_moment_and_tail_bound_exhaustive_small_conductor_lists(self):
        # Exhaust all ordered conductor lists of lengths 0..3 with entries
        # 1..6.  The complete-period oracle is independent of the density sum.
        conductor_lists = [()]
        for length in range(1, 4):
            conductor_lists.extend(product(range(1, 7), repeat=length))
        for conductors in conductor_lists:
            period = pattern_period(conductors)
            q_values = [pattern_lcm(divisibility_pattern(m, conductors),
                                    conductors)
                        for m in range(1, period + 1)]
            exact_moment = Fraction(sum(q_values), period)
            self.assertEqual(conductor_lcm_first_moment(conductors),
                             exact_moment, msg=conductors)
            thresholds = (Fraction(1), Fraction(3, 2), Fraction(2),
                          Fraction(3), Fraction(4), Fraction(period))
            for threshold in thresholds:
                actual = Fraction(sum(q > threshold for q in q_values),
                                  period)
                bound = conductor_lcm_affine_tail_bound(
                    conductors, threshold)
                self.assertLessEqual(actual, bound,
                                     msg=(conductors, threshold, actual, bound))

    def test_high_lcm_aggregate_budgets(self):
        conductors = (2, 3, 5)
        count, density, error, reciprocal = high_lcm_pattern_budget(
            1, 180, conductors, 5)
        self.assertGreater(count, 0)
        self.assertLessEqual(density, reciprocal)
        self.assertLessEqual(error, 3 ** len(conductors))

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
