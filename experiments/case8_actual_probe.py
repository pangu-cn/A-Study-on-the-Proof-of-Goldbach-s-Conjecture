"""Text-layer identity probe for the reconstructed Heath--Brown k=2 function.

The probe checks the reconstructed g*g/Laplace model against the formulas
printed in Heath--Brown Lemma 7.1 and Lemma 7.5, using the Table 5 scale
lambda=.96 and the k=2 root.  It also reproduces the two exact-Fraction
residual enclosures used in the Case 8 audit.  All sign and identity claims
are conditional on the text layer, on treating .96 as exact, and on the
fixed auxiliary eta=1/10000; they are not a certification of Table 5's actual
rounding, quantifiers, or q/T transfer.

Run with:
    python -B experiments/case8_actual_probe.py
"""

from fractions import Fraction

try:
    from experiments.case8_rational_interval_probe import (
        cos_theta,
        cos_twice_theta,
        decimal_outward,
        sin_theta,
        sin_twice_theta,
        square,
        theta_root_certificate,
        weighted_transform,
    )
except ModuleNotFoundError:
    from case8_rational_interval_probe import (
        cos_theta,
        cos_twice_theta,
        decimal_outward,
        sin_theta,
        sin_twice_theta,
        square,
        theta_root_certificate,
        weighted_transform,
    )


def build_parameters(scale):
    """Reconstruct the k=2 function parameters for a rational scale."""
    theta, lower_sign, upper_sign, derivative = theta_root_certificate()
    sn = sin_theta(theta)
    c = cos_theta(theta)
    tan = sn / c
    zeta = scale * tan
    length = 2 * theta / zeta
    A = scale / square(c)
    c0 = -2 * c * sn / zeta
    cc = -c * sn / zeta
    cs = (1 + 2 * square(c)) / (2 * zeta)
    f0 = square(A) * ((square(c) + Fraction(1, 2)) * length + c0 + cc)
    return {
        "scale": scale,
        "theta": theta,
        "lower_sign": lower_sign,
        "upper_sign": upper_sign,
        "derivative": derivative,
        "sn": sn,
        "c": c,
        "tan": tan,
        "zeta": zeta,
        "length": length,
        "A": A,
        "c0": c0,
        "cc": cc,
        "cs": cs,
        "s2": sin_twice_theta(theta),
        "c2": cos_twice_theta(theta),
        "f0": f0,
    }


def F_at(y, p):
    return weighted_transform(
        y, p["theta"], p["scale"], p["zeta"], p["length"], p["A"], p["c"],
        p["c0"], p["cc"], p["cs"], p["s2"], p["c2"],
    )


def intervals_overlap(left, right):
    return max(left.lo, right.lo) <= min(left.hi, right.hi)


def main():
    scale = Fraction(24, 25)
    x = Fraction(3, 100)
    y = Fraction(433, 100)
    eta = Fraction(1, 10000)

    p = build_parameters(scale)
    f0 = p["f0"]
    F0 = F_at(Fraction(0), p)
    F_neg_scale = F_at(scale, p)
    F_y = F_at(y, p)
    F_y_minus_x = F_at(y - x, p)

    # Printed Lemma 7.1 identities, with the intervals kept separate.
    printed_f0 = p["A"] * (
        p["theta"] * p["tan"] + 3 * p["theta"] * p["c"] / p["sn"] - 3)
    printed_F0 = 2 * (1 + square(p["tan"])) * square(
        1 - p["theta"] * p["c"] / p["sn"])
    printed_Fneg = (
        2 * square(p["tan"]) + 3 - 3 * p["theta"] * p["tan"]
        - 3 * p["theta"] * p["c"] / p["sn"])

    # Lemma 7.5 at k=2: F(-scale) - 2F(0) = -scale^{-1} f(0) cos^2(theta).
    lemma75_lhs = F_neg_scale - 2 * F0
    lemma75_rhs = -f0 * square(p["c"]) / scale

    H = (F_y - F_y_minus_x - F0
         + (Fraction(11, 24) + eta) * f0)
    R = (2 * (F_y - F_y_minus_x) - F0
         + (Fraction(1, 4) + eta) * f0)

    checks = {
        "theta_lower_endpoint_positive": p["lower_sign"].lo > 0,
        "theta_upper_endpoint_negative": p["upper_sign"].hi < 0,
        "theta_derivative_negative": p["derivative"].hi < 0,
        "f0_positive": f0.lo > 0,
        "f0_matches_lemma71": intervals_overlap(f0, printed_f0),
        "F0_matches_lemma71": intervals_overlap(F0, printed_F0),
        "F_neg_scale_matches_lemma71": intervals_overlap(
            F_neg_scale, printed_Fneg),
        "lemma75_k2_identity": intervals_overlap(lemma75_lhs, lemma75_rhs),
        "H_strictly_negative": H.hi < 0,
        "R_strictly_negative": R.hi < 0,
    }

    print("Conditional text-layer identity probe; scale .96 is exact input")
    print(f"theta in [{float(p['theta'].lo):.12g}, {float(p['theta'].hi):.12g}]")
    print(f"f(0) enclosure: [{decimal_outward(f0.lo)}, "
          f"{decimal_outward(f0.hi, upper=True)}]")
    print(f"F(0) enclosure: [{decimal_outward(F0.lo)}, "
          f"{decimal_outward(F0.hi, upper=True)}]")
    print(f"F(-.96) enclosure: [{decimal_outward(F_neg_scale.lo)}, "
          f"{decimal_outward(F_neg_scale.hi, upper=True)}]")
    print(f"H(.03,4.33,1e-4) enclosure: [{decimal_outward(H.lo)}, "
          f"{decimal_outward(H.hi, upper=True)}]")
    print(f"R(.03,4.33,1e-4) enclosure: [{decimal_outward(R.lo)}, "
          f"{decimal_outward(R.hi, upper=True)}]")
    for name, result in checks.items():
        print(f"{name}: {result}")
    if not all(checks.values()):
        raise SystemExit("at least one text-layer identity/sign check failed")


if __name__ == "__main__":
    main()
