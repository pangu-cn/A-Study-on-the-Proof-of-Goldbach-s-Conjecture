#!/usr/bin/env python3
"""Exact-input arithmetic probe for Zhao v1 (arXiv:2511.05631v1) Case 1.

The printed Case 1 (TeX lines 501-514) uses

    h(lambda) = exp(-2 lambda / delta) + 134 exp(-2 Lambda),
    Lambda    = max(3.08, log(1/lambda)),

with delta = 0.291.  It asserts h(exp(-3.08)) <= 0.951 and then writes
c1 = min{h(c0), 0.951}.  This script recomputes the finite Case 1
expressions from the printed rational constants.  The rational inputs are
kept as Fraction objects; exponentials are evaluated with Decimal at 80
digits (not binary64).  The script does not verify the analytic estimates
leading to Case 1 and does not prove Goldbach.
"""

from decimal import Decimal, getcontext, localcontext
from fractions import Fraction


PRECISION = 80

# Keep the caller's decimal precision; only the import-time computations and
# the public arithmetic helpers below use PRECISION digits.
_SAVED_PRECISION = getcontext().prec
getcontext().prec = PRECISION

# Printed rational data of v1, kept exactly as rationals.
DELTA_RATIONAL = Fraction(291, 1000)
CUTOFF_RATIONAL = Fraction(77, 25)        # 3.08
TAIL_COEFFICIENT = 134
TARGET_SAVING_2EPS = Fraction(1, 500)     # 2 * 10^-3
PRINTED_0951 = Fraction(951, 1000)
PRINTED_0998 = Fraction(499, 500)


def _decimal(value):
    """Convert a Fraction with denominator 2^a 5^b to an exact Decimal."""
    return Decimal(value.numerator) / Decimal(value.denominator)


DELTA = _decimal(DELTA_RATIONAL)
CUTOFF = _decimal(CUTOFF_RATIONAL)
TARGET_0998 = _decimal(PRINTED_0998)
PRINTED_0951_DECIMAL = _decimal(PRINTED_0951)

# exp(-3.08) and the two tail constants used in the printed Case 1.
LAMBDA_STAR = (-CUTOFF).exp()
B134 = Decimal(TAIL_COEFFICIENT) * (-2 * CUTOFF).exp()
B50 = Decimal(50) * (-2 * CUTOFF).exp()

# Line 336 of the TeX: B(x2,y2,z2,3.08) <= 49.7 and delta^-1 - k2 >= 2.06.
B497 = Decimal("49.7") * (-Decimal("2.06") * CUTOFF).exp()


def exp_term(lam):
    """The term exp(-2 lambda / delta) appearing in S_i^2 bounds."""
    return (-2 * lam / DELTA).exp()


def h_ge_star(lam):
    """Printed h(lambda) for lambda >= exp(-3.08) (Lambda = 3.08)."""
    with localcontext() as ctx:
        ctx.prec = PRECISION
        return exp_term(lam) + B134


def h_le_star(lam):
    """Printed h(lambda) for lambda <= exp(-3.08) (Lambda = log(1/lambda))."""
    with localcontext() as ctx:
        ctx.prec = PRECISION
        return exp_term(lam) + Decimal(TAIL_COEFFICIENT) * lam * lam


def h(lam):
    """The piecewise function printed in Case 1."""
    with localcontext() as ctx:
        ctx.prec = PRECISION
        if lam >= LAMBDA_STAR:
            return h_ge_star(lam)
        return h_le_star(lam)


def h_patch(lam, eps=Decimal("0.1")):
    """Case 1 bound after replacing sum_i T_i <= 0.675 by line 336.

    For Lambda >= 3.08, line 336 gives
        T(Lambda) <= (1 + eps) * 49.7 * exp(-2.06 Lambda).
    We keep the printed max_i T_i <= 50 exp(-2 Lambda) and use the above
    bound for sum_i T_i.  Thus
        h_patch(lam) = exp(-2 lam/delta)
                       + max_i T_i * (2 + sum_i T_i).
    This is a re-derivation from printed constants, not a new analytic input.
    """
    with localcontext() as ctx:
        ctx.prec = PRECISION
        if lam >= LAMBDA_STAR:
            tail_max = B50
            tail_sum = B497 * (Decimal(1) + eps)
        else:
            tail_max = Decimal(50) * lam * lam
            tail_sum = (
                Decimal("49.7") * lam ** Decimal("2.06") * (Decimal(1) + eps)
            )
        return exp_term(lam) + tail_max * (Decimal(2) + tail_sum)


def h_patch_both(lam, eps=Decimal("0.1")):
    """Sharper variant using line 336 for both max_i T_i and sum_i T_i."""
    with localcontext() as ctx:
        ctx.prec = PRECISION
        if lam >= LAMBDA_STAR:
            tail = B497 * (Decimal(1) + eps)
        else:
            tail = (
                Decimal("49.7") * lam ** Decimal("2.06") * (Decimal(1) + eps)
            )
        return exp_term(lam) + tail * (Decimal(2) + tail)


def bisect(f, lo, hi, iterations=300):
    """Return a bracketed root of f on [lo, hi] with opposite endpoint signs."""
    flo = f(lo)
    fhi = f(hi)
    if not ((flo < 0 < fhi) or (fhi < 0 < flo)):
        raise ValueError("root is not bracketed")
    for _ in range(iterations):
        mid = (lo + hi) / 2
        fmid = f(mid)
        if fmid == 0:
            return mid
        if (flo < 0) == (fmid < 0):
            lo, flo = mid, fmid
        else:
            hi, fhi = mid, fmid
    return (lo + hi) / 2


# Positive solutions of h(lambda) = 1.  The lower one is on the convex
# lambda <= exp(-3.08) branch; the upper one is on the decreasing branch.
ROOT_H1_LOWER = bisect(
    lambda x: h_le_star(x) - Decimal(1),
    Decimal("0.04"),
    Decimal("0.045"),
)
ROOT_H1_UPPER = -(DELTA / 2) * (Decimal(1) - B134).ln()

# Positive solutions of h(lambda) = 0.998 = 1 - 2*10^-3.
ROOT_H0998_SMALL = bisect(
    lambda x: h_le_star(x) - TARGET_0998,
    Decimal("0.0002"),
    Decimal("0.0004"),
)
ROOT_H0998_MIDDLE = bisect(
    lambda x: h_le_star(x) - TARGET_0998,
    Decimal("0.04"),
    Decimal("0.045"),
)
ROOT_H0998_UPPER = -(DELTA / 2) * (TARGET_0998 - B134).ln()

# Root of the repaired bound at eps = 0.1, h_patch(lambda) = 0.998.
ROOT_H0998_PATCH = bisect(
    lambda x: h_patch(x, Decimal("0.1")) - TARGET_0998,
    Decimal("0.0002"),
    Decimal("0.0004"),
)

getcontext().prec = _SAVED_PRECISION


def printed_c1(h_c0):
    """Literal printed formula c1 = min{h(c0), 0.951}."""
    with localcontext() as ctx:
        ctx.prec = PRECISION
        return min(h_c0, PRINTED_0951_DECIMAL)


def corrected_c1(h_c0):
    """Saving consistent with sum S_i^2 <= max{h(c0), 0.951}."""
    with localcontext() as ctx:
        ctx.prec = PRECISION
        return Decimal(1) - max(h_c0, PRINTED_0951_DECIMAL)


def values():
    """Return the finite quantities used by the audit and its tests."""
    with localcontext() as ctx:
        ctx.prec = PRECISION
        return {
            "delta": DELTA,
            "lambda_star": LAMBDA_STAR,
            "B134": B134,
            "h_star": h(LAMBDA_STAR),
            "h_star_minus_0951": h(LAMBDA_STAR) - PRINTED_0951_DECIMAL,
            "root_h1_lower": ROOT_H1_LOWER,
            "root_h1_upper": ROOT_H1_UPPER,
            "root_h0998_small": ROOT_H0998_SMALL,
            "root_h0998_middle": ROOT_H0998_MIDDLE,
            "root_h0998_upper": ROOT_H0998_UPPER,
            "threshold_patch": ROOT_H0998_PATCH,
            "h_patch_star_eps0": h_patch(LAMBDA_STAR, Decimal("0")),
            "h_patch_star_eps01": h_patch(LAMBDA_STAR, Decimal("0.1")),
            "h_patch_both_star_eps0": h_patch_both(LAMBDA_STAR, Decimal("0")),
            "h_patch_both_star_eps01": h_patch_both(LAMBDA_STAR, Decimal("0.1")),
            "c1_printed_at_0993": printed_c1(Decimal("0.993")),
            "c1_corrected_at_0993": corrected_c1(Decimal("0.993")),
            "A_needed_for_0951": (
                (PRINTED_0951_DECIMAL - B134).ln() / (-2 * LAMBDA_STAR)
            ),
        }


def main():
    data = values()
    print("Zhao v1 Case 1 arithmetic probe (arXiv:2511.05631v1)")
    print("All exponentials use Decimal precision 80; rational inputs are exact.")
    for key in (
        "delta",
        "lambda_star",
        "B134",
        "h_star",
        "h_star_minus_0951",
        "root_h1_lower",
        "root_h1_upper",
        "root_h0998_small",
        "root_h0998_middle",
        "root_h0998_upper",
        "threshold_patch",
        "h_patch_star_eps0",
        "h_patch_star_eps01",
        "h_patch_both_star_eps0",
        "h_patch_both_star_eps01",
        "A_needed_for_0951",
    ):
        print(f"{key:28s} = {data[key]}")
    print()
    print("h > 1 on the interval:")
    print(f"  ({data['root_h1_lower']}, {data['root_h1_upper']})")
    print("h > 1 - 2*10^-3 on:")
    print(
        "  (0, small root) union (middle root, upper root): "
        f"(0, {data['root_h0998_small']}) union "
        f"({data['root_h0998_middle']}, {data['root_h0998_upper']})"
    )
    print("h <= 1 - 2*10^-3 on:")
    print(
        "  [small root, middle root] union [upper root, 0.08]: "
        f"[{data['root_h0998_small']}, {data['root_h0998_middle']}] union "
        f"[{data['root_h0998_upper']}, 0.08]"
    )
    print()
    print("c1 notation at h(c0) = 0.993:")
    print(f"  printed min{{h,0.951}}      = {data['c1_printed_at_0993']}")
    print(f"  corrected 1-max{{h,0.951}}  = {data['c1_corrected_at_0993']}")
    print()
    print("Literal Case 1 threshold for c1 >= 2*10^-3:")
    print(f"  c0 >= {data['root_h0998_upper']}")
    print("Threshold if the printed 0.951 is kept and the c1 formula is fixed:")
    print(
        "  c0 in [small root, middle root] union [upper root, infinity), "
        "small root = "
        f"{data['root_h0998_small']}"
    )
    print("Threshold after the line-336 repair h_patch (eps = 0.1):")
    print(f"  c0 >= {data['threshold_patch']}")


if __name__ == "__main__":
    main()
