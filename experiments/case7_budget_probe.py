#!/usr/bin/env python3
"""Finite arithmetic probe for the Case 7 budget at theta = 0.281.

Inputs are the printed constants of Pintz, Part II, Section 9:
  Lambda_1 = 2.421, E_1 = 15.6,
  A(w) = exp(-0.04 w) - exp(-Lambda_1 w),
  B(w) <= E_1 exp(-(w - 8/3) Lambda_1).

The probe only evaluates the resulting sufficient condition
  C(w) < (1 - A(w)^2) / (2 A(w) + B(w)).
It does NOT certify E_1, the printed per-class constants, the Case 7 zero
set, or any analytic input.  In particular, it does not prove or disprove the
strong Goldbach conjecture.
"""

from decimal import Decimal, getcontext


getcontext().prec = 50

LAMBDA1 = Decimal("2.421")
E1 = Decimal("15.6")
THETA = Decimal("0.281")
W0 = Decimal(25) / Decimal(7)
PRINTED_C7 = Decimal("0.0715")
PRINTED_B0 = Decimal("1.74516")


def A(w: Decimal) -> Decimal:
    """The Case 7 a-sum envelope."""
    return (-Decimal("0.04") * w).exp() - (-LAMBDA1 * w).exp()


def B_bound(w: Decimal) -> Decimal:
    """The sum bound obtained from Corollary 1 with E_1."""
    return E1 * (-(w - Decimal(8) / Decimal(3)) * LAMBDA1).exp()


def C_threshold(w: Decimal) -> Decimal:
    """Largest C for which A^2 + C(2A + B) < 1."""
    a = A(w)
    b = B_bound(w)
    return (Decimal(1) - a * a) / (Decimal(2) * a + b)


def S(a: Decimal, b: Decimal, c: Decimal) -> Decimal:
    return a * a + c * (Decimal(2) * a + b)


def main() -> None:
    w = Decimal(1) / THETA
    a = A(w)
    b = B_bound(w)
    c_thr = C_threshold(w)

    print("Case 7 budget probe (printed constants treated as exact decimals)")
    print(f"theta              = {THETA}")
    print(f"w = 1/theta        = {w}")
    print(f"A(w)               = {a}")
    print(f"B_bound(w)         = {b}")
    print(f"C threshold        = {c_thr}")
    print(f"C threshold (9 dp) = {c_thr:.9f}")
    print(f"printed C7         = {PRINTED_C7}")
    print(f"C7 - threshold     = {PRINTED_C7 - c_thr}")

    print("\nDiagnostic frozen values at w = 1/0.281:")
    print(f"S(B=1.74516, C=.0715) = {S(a, PRINTED_B0, PRINTED_C7)}")
    print(f"S(B_bound,   C=.0715) = {S(a, b, PRINTED_C7)}")

    b_for_c7 = (Decimal(1) - a * a) / PRINTED_C7 - Decimal(2) * a
    print(f"B needed if C=.0715   = {b_for_c7}")
    print(f"with C=.0715, printed B=1.74516 is too large by "
          f"{PRINTED_B0 - b_for_c7}")

    print("\nPrinted per-class/case constants (Lemma 6 and (9.28)):")
    printed = {
        "c_1* (Lemma 6)": Decimal("0.0722"),
        "c_2* (Lemma 6)": Decimal("0.0751"),
        "c_3* (Lemma 6)": Decimal("0.0826"),
        "c_4* (Lemma 6)": Decimal("0.715"),
        "C_7 (9.28)": Decimal("0.0715"),
    }
    for name, value in printed.items():
        print(f"{name:18s} = {value}   below threshold? {value < c_thr}")

    # Any transfer from the w0=25/7 value to w<w0 needs an upper bound on
    # lambda.  H is not specified numerically in Part II.  Even H=Lambda_1
    # (the smallest possible effective height in Case 7) gives a factor > 1.
    factor_lambda1 = (w / W0) * ((W0 - w) * LAMBDA1).exp()
    print("\nTransfer factor from w0=25/7 to w=1/0.281, using H=lambda:")
    print(f"factor for H=Lambda_1 = {factor_lambda1}")
    print(f"implied C at .281 if C(w0)=.0715: "
          f"{PRINTED_C7 * factor_lambda1}")
    print(f"C(w0) needed for transfer to beat threshold: "
          f"{c_thr / factor_lambda1}")

    print("\nAt w0=25/7, for comparison:")
    print(f"A(w0)     = {A(W0)}")
    print(f"B(w0)     = {B_bound(W0)}")
    print(f"threshold = {C_threshold(W0)}")
    print(f"S with printed rounded A=.86671, B=1.74516, C=.0715: "
          f"{S(Decimal('0.86671'), PRINTED_B0, PRINTED_C7)}")

    print("\nNo statement about the actual C(1/0.281) is implied.")


if __name__ == "__main__":
    main()
