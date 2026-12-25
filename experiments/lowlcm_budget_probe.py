"""Exact finite low-LCM feasibility probe.

Scope: a fixed finite conductor list, one fixed positive integer multiplier
``C``, and one finite even target block.  Every count and density below is an
exact integer or ``Fraction``.  The conductor list and the numerical values
of ``C`` in the printed scenarios are *toy* inputs; no actual exceptional-zero
distribution is assumed.  The parameter point theta=.281, epsilon=.001 is the
candidate point recorded in the project notes, not a proved theorem.

Run:  python -B experiments/lowlcm_budget_probe.py
"""

from fractions import Fraction
from math import gcd, lcm
import argparse
import json


DEFAULT_THETA = (281, 1000)
DEFAULT_EPSILON = (1, 1000)


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _lcm_all(values):
    result = 1
    for value in values:
        result = lcm(result, value)
    return result


def _validate_positive_integers(values, name, allow_empty=False):
    values = tuple(values)
    if not values and not allow_empty:
        raise ValueError(f"{name} must be nonempty")
    if any(not _is_int(value) or value <= 0 for value in values):
        raise ValueError(f"{name} must be positive integers")
    return values


def target_block(X):
    """Return (lower_n, upper_n, target_count) for even m in [X/2, X].

    The substitution m = 2n is exact; integrality of X gives
    lower_n = (X+3)//4 and upper_n = X//2.  The target block includes m=2 for
    X=4; this is a convention of the finite probe, not a Goldbach statement.
    """
    if not _is_int(X) or X < 4:
        raise ValueError("X must be an integer at least 4")
    lower_n = (X + 3) // 4
    upper_n = X // 2
    if lower_n < 1 or lower_n > upper_n:
        raise ValueError("the requested block has no even target")
    return lower_n, upper_n, upper_n - lower_n + 1


def reduced_conductors(conductors, multiplier):
    """Return s_i = r_i / gcd(r_i, multiplier) for r_i | multiplier*m."""
    conductors = _validate_positive_integers(
        conductors, "conductors", allow_empty=True)
    if not _is_int(multiplier) or multiplier <= 0:
        raise ValueError("multiplier must be a positive integer")
    return tuple(r // gcd(r, multiplier) for r in conductors)


def pattern_lcm(pattern, conductors):
    """LCM of the original conductors selected by one index pattern."""
    conductors = _validate_positive_integers(
        conductors, "conductors", allow_empty=True)
    pattern = tuple(pattern)
    if any(not _is_int(i) or i < 0 or i >= len(conductors) for i in pattern):
        raise ValueError("pattern indices are out of range")
    return _lcm_all(conductors[i] for i in pattern)


def divisibility_pattern(m, conductors):
    """Index pattern {i : r_i | m} for a positive integer m."""
    conductors = _validate_positive_integers(
        conductors, "conductors", allow_empty=True)
    if not _is_int(m) or m <= 0:
        raise ValueError("m must be a positive integer")
    return tuple(i for i, r in enumerate(conductors) if m % r == 0)


def scaled_pattern(m, conductors, multiplier):
    """Index pattern {i : r_i | multiplier*m}."""
    if not _is_int(m) or m <= 0:
        raise ValueError("m must be a positive integer")
    return divisibility_pattern(multiplier * m, conductors)


def integer_nth_root(n, degree):
    """Exact floor of the real degree-th root of a nonnegative integer."""
    if not _is_int(n) or n < 0:
        raise ValueError("n must be a nonnegative integer")
    if not _is_int(degree) or degree <= 0:
        raise ValueError("degree must be a positive integer")
    if degree == 1 or n < 2:
        return n
    high = 1 << ((n.bit_length() + degree - 1) // degree)
    low = 0
    while low + 1 < high:
        middle = (low + high) // 2
        if pow(middle, degree) <= n:
            low = middle
        else:
            high = middle
    return low


def floor_rational_power(X, numerator, denominator):
    """Exact floor of X^(numerator/denominator), for integer X >= 1."""
    if not _is_int(X) or X < 1:
        raise ValueError("X must be a positive integer")
    if not _is_int(numerator) or numerator < 0:
        raise ValueError("numerator must be a nonnegative integer")
    if not _is_int(denominator) or denominator <= 0:
        raise ValueError("denominator must be a positive integer")
    divisor = gcd(numerator, denominator)
    numerator //= divisor
    denominator //= divisor
    if numerator == 0:
        return 1
    if denominator == 1:
        return pow(X, numerator)
    return integer_nth_root(pow(X, numerator), denominator)


def ceil_rational_power(X, numerator, denominator):
    """Exact ceiling of X^(numerator/denominator)."""
    divisor = gcd(numerator, denominator)
    numerator //= divisor
    denominator //= divisor
    floor = floor_rational_power(X, numerator, denominator)
    if numerator == 0:
        return 1
    return floor if pow(floor, denominator) == pow(X, numerator) else floor + 1


def le_rational_power(value, X, numerator, denominator):
    """Exact test value <= X^(numerator/denominator) for a positive value."""
    if not _is_int(value) or value < 1:
        raise ValueError("value must be a positive integer")
    divisor = gcd(numerator, denominator)
    numerator //= divisor
    denominator //= divisor
    return pow(value, denominator) <= pow(X, numerator)


def is_high_lcm(q, X, theta=DEFAULT_THETA):
    """Exact test q > X^theta, with theta = numerator/denominator."""
    if not _is_int(q) or q < 1:
        raise ValueError("q must be a positive integer")
    theta_num, theta_den = theta
    return pow(q, theta_den) > pow(X, theta_num)


def _lcm_table(conductors):
    """All subset LCMs, indexed by the bit mask of maximum size 2^K."""
    table = [1] * (1 << len(conductors))
    for mask in range(1, 1 << len(conductors)):
        least_bit = mask & -mask
        index = least_bit.bit_length() - 1
        table[mask] = lcm(table[mask ^ least_bit], conductors[index])
    return table


def pattern_density(conductors, pattern):
    """Exact periodic density of one divisibility pattern."""
    conductors = _validate_positive_integers(
        conductors, "conductors", allow_empty=True)
    pattern = frozenset(pattern)
    if any(not _is_int(i) or i < 0 or i >= len(conductors) for i in pattern):
        raise ValueError("pattern indices are out of range")
    complement = tuple(i for i in range(len(conductors)) if i not in pattern)
    density = Fraction(0)
    for mask in range(1 << len(complement)):
        selected = tuple(pattern) + tuple(
            complement[j] for j in range(len(complement))
            if mask & (1 << j)
        )
        modulus = pattern_lcm(selected, conductors)
        term = Fraction(1, modulus)
        density += -term if mask.bit_count() % 2 else term
    return density


def exact_pattern_count(lower, upper, conductors, pattern):
    """Exact count of integers in [lower, upper] with one pattern."""
    conductors = _validate_positive_integers(
        conductors, "conductors", allow_empty=True)
    if not _is_int(lower) or not _is_int(upper) or lower <= 0 or upper < lower:
        raise ValueError("require 1 <= lower <= upper")
    pattern = frozenset(pattern)
    if any(not _is_int(i) or i < 0 or i >= len(conductors) for i in pattern):
        raise ValueError("pattern indices are out of range")
    complement = tuple(i for i in range(len(conductors)) if i not in pattern)
    count = 0
    for mask in range(1 << len(complement)):
        selected = tuple(pattern) + tuple(
            complement[j] for j in range(len(complement))
            if mask & (1 << j)
        )
        modulus = pattern_lcm(selected, conductors)
        multiples = upper // modulus - (lower - 1) // modulus
        count += (-1 if mask.bit_count() % 2 else 1) * multiples
    return count


def floor_fraction(value):
    return value.numerator // value.denominator


def ceil_fraction(value):
    return -((-value.numerator) // value.denominator)


def _fraction_json(value):
    return f"{value.numerator}/{value.denominator}"


def _jsonable(value):
    if isinstance(value, Fraction):
        return _fraction_json(value)
    if isinstance(value, dict):
        return {key: _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    return value


def probe(X, conductors, multiplier, theta=DEFAULT_THETA,
          epsilon=DEFAULT_EPSILON):
    """Exact model for one finite block and one fixed conductor list.

    The high-LCM deletion criterion is q_A > X^theta with the *original*
    q_A = lcm(r_i : i in A).  Pattern counts use the reduced conductors
    t_i = r_i/gcd(r_i, 2*C) after m = 2n.
    """
    conductors = _validate_positive_integers(
        conductors, "conductors", allow_empty=True)
    if not _is_int(multiplier) or multiplier <= 0:
        raise ValueError("multiplier must be a positive integer")
    theta_num, theta_den = theta
    if (not _is_int(theta_num) or not _is_int(theta_den)
            or theta_num < 0 or theta_den <= 0
            or theta_num >= theta_den):
        raise ValueError("theta must lie in [0, 1) as a rational number")
    eps_num, eps_den = epsilon
    if (not _is_int(eps_num) or not _is_int(eps_den)
            or eps_num < 0 or eps_den <= 0):
        raise ValueError("epsilon must be a nonnegative rational number")

    lower_n, upper_n, target_count = target_block(X)
    k = len(conductors)
    reduced_m = reduced_conductors(conductors, multiplier)
    reduced_n = reduced_conductors(conductors, 2 * multiplier)
    original_lcms = _lcm_table(conductors)
    reduced_lcms = _lcm_table(reduced_n)
    period = original_lcms[(1 << k) - 1]
    reduced_period = reduced_lcms[(1 << k) - 1]
    floor_q = floor_rational_power(X, theta_num, theta_den)
    p_lower_floor = floor_rational_power(
        X, theta_num * eps_den + eps_num * theta_den,
        theta_den * eps_den)
    p_upper_exp = (
        theta_num * eps_den + 2 * eps_num * theta_den,
        theta_den * eps_den)
    p_upper_ceil = ceil_rational_power(X, *p_upper_exp)

    records = []
    for mask in range(1 << k):
        pattern = tuple(i for i in range(k) if mask & (1 << i))
        q = original_lcms[mask]
        high = is_high_lcm(q, X, theta)
        # Inclusion-exclusion over the complement, using precomputed LCMs.
        complement = ((1 << k) - 1) ^ mask
        density = Fraction(0)
        count = 0
        sub = complement
        while True:
            combined = mask | sub
            modulus = reduced_lcms[combined]
            sign = -1 if sub.bit_count() % 2 else 1
            density += sign * Fraction(1, modulus)
            count += sign * (upper_n // modulus - (lower_n - 1) // modulus)
            if sub == 0:
                break
            sub = (sub - 1) & complement
        error = 1 << (k - len(pattern))
        discrepancy = Fraction(count) - Fraction(target_count) * density
        records.append({
            "pattern": list(pattern),
            "pattern_size": len(pattern),
            "original_lcm": q,
            "reduced_lcm": reduced_lcms[mask],
            "high_lcm": high,
            "density": density,
            "exact_count": count,
            "mode_error": error,
            "discrepancy": discrepancy,
            "size_lower_strict": max(
                0, floor_fraction(
                    Fraction(target_count) * density - error) + 1),
            "size_upper_strict": min(
                target_count,
                ceil_fraction(
                    Fraction(target_count) * density + error) - 1),
        })

    high_records = [record for record in records if record["high_lcm"]]
    high_reachable = [
        record for record in high_records if record["density"] > 0]
    reachable = [record for record in records if record["density"] > 0]
    low_reachable = [
        record for record in reachable if not record["high_lcm"]]

    exact_high_count = sum(record["exact_count"] for record in high_records)
    delta_high = sum((record["density"] for record in high_records), Fraction())
    error_high = sum(record["mode_error"] for record in high_records)
    error_high_reachable = sum(
        record["mode_error"] for record in high_reachable)
    error_low_reachable = sum(
        record["mode_error"] for record in low_reachable)
    reciprocal_budget = sum(
        (Fraction(1, record["original_lcm"]) for record in high_records),
        Fraction())
    refined_error_high = sum((
        (record["mode_error"] - 1) * (1 - Fraction(1, period))
        + (1 - Fraction(1, record["original_lcm"]))
        for record in high_records), Fraction())
    refined_error_high_reachable = sum((
        (record["mode_error"] - 1) * (1 - Fraction(1, period))
        + (1 - Fraction(1, record["original_lcm"]))
        for record in high_reachable), Fraction())

    aggregate_budget = Fraction(target_count) * delta_high + error_high
    reachable_budget = (
        Fraction(target_count) * delta_high + error_high_reachable)
    if high_reachable and low_reachable:
        dual_reachable_budget = (
            Fraction(target_count) * delta_high + error_low_reachable)
    elif high_reachable:
        # Every reachable pattern is high, so the complement is exactly empty
        # and the dual strict inequality cannot be used (cf. section 11.22).
        dual_reachable_budget = Fraction(target_count)
    else:
        dual_reachable_budget = Fraction(0)
    if high_records:
        aggregate_integer_upper = min(
            target_count, ceil_fraction(aggregate_budget) - 1)
    else:
        aggregate_integer_upper = 0
    if high_reachable and low_reachable:
        reachable_integer_upper = min(
            target_count, ceil_fraction(reachable_budget) - 1)
        dual_integer_upper = min(
            target_count, ceil_fraction(dual_reachable_budget) - 1)
    elif high_reachable:
        reachable_integer_upper = min(
            target_count, ceil_fraction(reachable_budget) - 1)
        dual_integer_upper = target_count
    else:
        reachable_integer_upper = 0
        dual_integer_upper = 0

    # Per-class upper bounds derived only from q_A | C*m and integrality.
    # For m in [X/2, X], a class with d_A = q_A/gcd(q_A,C) satisfies
    # |M_A| <= X/(2*d_A) + 1 <= C*X/(2*q_A) + 1.
    per_class_q_bounds = [
        Fraction(multiplier * X, 2 * record["original_lcm"]) + 1
        for record in high_records]
    per_class_q_bounds_reachable = [
        Fraction(multiplier * X, 2 * record["original_lcm"]) + 1
        for record in high_reachable]
    per_class_floor_q_bound_reachable = (
        Fraction(len(high_reachable))
        * (Fraction(multiplier * X, 2 * floor_q) + 1)
        if floor_q > 0 else Fraction(0))
    # The same bound written with the reduced conductor t_A; the additional
    # +1 is the endpoint slack of a count in an integer interval of length N.
    per_class_t_bounds_reachable = [
        Fraction(target_count, record["reduced_lcm"]) + 1
        for record in high_reachable]

    # On the even block, r_i | C*m for every m iff r_i | 2*C.  These indices
    # are forced into every reachable pattern; their original LCM is a
    # lower bound for every q_{I_C(m)}.
    automatic_indices = [
        i for i, r in enumerate(conductors)
        if (2 * multiplier) % r == 0]
    automatic_lcm = (
        _lcm_all(conductors[i] for i in automatic_indices)
        if automatic_indices else 1)
    automatic_lcm_high = (
        bool(automatic_indices) and is_high_lcm(automatic_lcm, X, theta))

    retention = Fraction(target_count - exact_high_count, target_count)
    return {
        "X": X,
        "conductors": list(conductors),
        "multiplier_C": multiplier,
        "theta": f"{theta_num}/{theta_den}",
        "K": k,
        "target_interval_n": [lower_n, upper_n],
        "target_count": target_count,
        "reduced_conductors_for_m": list(reduced_m),
        "reduced_conductors_for_n": list(reduced_n),
        "reduced_distinct_count_for_m": len(set(reduced_m)),
        "reduced_distinct_count_for_n": len(set(reduced_n)),
        "reduced_ones_for_m": sum(r == 1 for r in reduced_m),
        "reduced_ones_for_n": sum(r == 1 for r in reduced_n),
        "original_period": period,
        "reduced_period_for_m": _lcm_all(reduced_m),
        "reduced_period_for_n": reduced_period,
        "pattern_count_total": 1 << k,
        "pattern_count_reachable": len(reachable),
        "high_pattern_count_all": len(high_records),
        "high_pattern_count_reachable": len(high_reachable),
        "exact_high_lcm_count": exact_high_count,
        "exact_high_lcm_fraction": Fraction(
            exact_high_count, target_count),
        "retention_fraction": retention,
        "high_density_delta": delta_high,
        "high_error_budget_E": error_high,
        "high_error_budget_E_reachable": error_high_reachable,
        "low_error_budget_E_reachable": error_low_reachable,
        "high_refined_error_budget_E_star": refined_error_high,
        "high_refined_error_budget_E_star_reachable":
            refined_error_high_reachable,
        "high_reciprocal_density_budget": reciprocal_budget,
        "high_reciprocal_uniform_budget": (
            Fraction(len(high_records), floor_q)
            if floor_q > 0 else Fraction(0)),
        "aggregate_budget_N_delta_plus_E": aggregate_budget,
        "aggregate_integer_upper_strict": aggregate_integer_upper,
        "reachable_only_budget": reachable_budget,
        "reachable_only_integer_upper_strict": reachable_integer_upper,
        "dual_reachable_budget": dual_reachable_budget,
        "dual_reachable_integer_upper_strict": dual_integer_upper,
        "aggregate_budget_is_nontrivial": aggregate_budget < target_count,
        "reachable_only_budget_is_nontrivial":
            reachable_budget < target_count,
        "aggregate_budget_below_one": aggregate_budget < 1,
        "reachable_only_budget_below_one": reachable_budget < 1,
        "per_class_q_bound_sum": sum(per_class_q_bounds, Fraction()),
        "per_class_q_bound_sum_reachable": sum(
            per_class_q_bounds_reachable, Fraction()),
        "per_class_floor_q_bound_sum_reachable":
            per_class_floor_q_bound_reachable,
        "per_class_reduced_t_bound_sum_reachable": sum(
            per_class_t_bounds_reachable, Fraction()),
        "P_window_lower_floor": p_lower_floor,
        "P_window_upper_ceil": p_upper_ceil,
        "all_conductors_within_P_upper": all(
            le_rational_power(r, X, *p_upper_exp) for r in conductors),
        "automatic_indices_for_even_block": automatic_indices,
        "automatic_lcm_for_even_block": automatic_lcm,
        "automatic_lcm_high_for_even_block": automatic_lcm_high,
        "high_lcm_set_empty_exact": exact_high_count == 0,
        "G_is_empty": exact_high_count == target_count,
        "high_records": high_records,
        "reachable_records": reachable,
    }


def _scenarios():
    """Toy conductor lists; each is a fixed finite list, not a zero model."""
    return [
        {
            "name": "mixed_C60_X1e6",
            "X": 10**6,
            "conductors": (2, 3, 5, 7, 11, 13),
            "multiplier": 60,
            "note": "C=60 makes the first three conductors automatic; q uses original conductors.",
        },
        {
            "name": "mixed_C60_X1e12",
            "X": 10**12,
            "conductors": (2, 3, 5, 7, 11, 13),
            "multiplier": 60,
            "note": "same list at a larger X; X^theta eventually exceeds the lcm.",
        },
        {
            "name": "large_conductors_C1_X1e12",
            "X": 10**12,
            "conductors": (2357, 2371, 2381, 2393, 2411, 2417),
            "multiplier": 1,
            "note": "toy conductors in (X^.281, X^.283]; every nonempty pattern is high-LCM.",
        },
        {
            "name": "dense_small_primes_C1_X1e6",
            "X": 10**6,
            "conductors": (2, 3, 5, 7, 11, 13, 17, 19, 23, 29),
            "multiplier": 1,
            "note": "dense small-prime toy list; shows high deletion need not be small at moderate X.",
        },
        {
            "name": "dense_small_primes_C1_X1e12",
            "X": 10**12,
            "conductors": (2, 3, 5, 7, 11, 13, 17, 19, 23, 29),
            "multiplier": 1,
            "note": "same dense list at a larger X; the numerical threshold moves.",
        },
        {
            "name": "budget_trivial_small_C6_X1e3",
            "X": 10**3,
            "conductors": (2, 3, 5, 7, 11, 13),
            "multiplier": 6,
            "note": (
                "small block where the all-pattern budget is trivial but the "
                "reachable-only refinement is below N."),
        },
        {
            "name": "empty_by_reduction_C210_X1e4",
            "X": 10**4,
            "conductors": (2, 3, 5, 7),
            "multiplier": 210,
            "note": "all conductors divide C; lcm=210 exceeds X^.281, forcing G_X empty.",
        },
        {
            "name": "empty_resolved_C210_X1e9",
            "X": 10**9,
            "conductors": (2, 3, 5, 7),
            "multiplier": 210,
            "note": "same list with X^.281 > 210, so the automatic part is low-LCM.",
        },
    ]


def run_scenarios(theta=DEFAULT_THETA, epsilon=DEFAULT_EPSILON):
    results = []
    for scenario in _scenarios():
        result = probe(
            scenario["X"], scenario["conductors"], scenario["multiplier"],
            theta=theta, epsilon=epsilon)
        result["name"] = scenario["name"]
        result["toy_note"] = scenario["note"]
        results.append(result)
    return {
        "status": "computed",
        "scope": (
            "finite exact integer/Fraction model; toy conductor lists; "
            "no actual zero distribution, analytic estimate, or Goldbach claim"),
        "parameter_point": {
            "theta": f"{theta[0]}/{theta[1]}",
            "epsilon": f"{epsilon[0]}/{epsilon[1]}",
            "theta_plus_epsilon": f"{(theta[0] * epsilon[1] + epsilon[0] * theta[1])}/{theta[1] * epsilon[1]}",
            "theta_plus_two_epsilon": f"{(theta[0] * epsilon[1] + 2 * epsilon[0] * theta[1])}/{theta[1] * epsilon[1]}",
        },
        "provenance": {
            "theta_epsilon": (
                "candidate pressure-test point in notes/阶段C-四次矩与异常集链.md "
                "§10.2; not a proved theorem"),
            "P_window": (
                "Part II (2.22): P in [X^(theta+epsilon), X^(theta+2*epsilon)]"),
            "C_eta": (
                "Part II (2.24)-(2.25): eta=epsilon/K(epsilon)^2, "
                "C(eta)=C_1(epsilon); no numerical value is given in the source"),
            "K_H": (
                "Part I (10.3): number of exceptional zeros <= C e^(3H), "
                "so K_H=1+C e^(3H) with an absolute C; H=H(eta_0) is not "
                "numerically fixed in the quoted source"),
        },
        "scenarios": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--theta-numerator", type=int, default=DEFAULT_THETA[0])
    parser.add_argument(
        "--theta-denominator", type=int, default=DEFAULT_THETA[1])
    parser.add_argument(
        "--epsilon-numerator", type=int, default=DEFAULT_EPSILON[0])
    parser.add_argument(
        "--epsilon-denominator", type=int, default=DEFAULT_EPSILON[1])
    parser.add_argument(
        "--include-records", action="store_true",
        help="also print every pattern record (large output)")
    args = parser.parse_args()
    result = run_scenarios(
        theta=(args.theta_numerator, args.theta_denominator),
        epsilon=(args.epsilon_numerator, args.epsilon_denominator))
    if not args.include_records:
        for scenario in result["scenarios"]:
            scenario.pop("high_records")
            scenario.pop("reachable_records")
    print(json.dumps(_jsonable(result), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
