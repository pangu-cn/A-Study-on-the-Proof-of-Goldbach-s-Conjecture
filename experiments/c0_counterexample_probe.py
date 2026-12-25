#!/usr/bin/env python3
"""Finite arithmetic model for the literal C0 = eta^3 threshold in Pintz II.

The model uses the real quadratic character modulo 3 and an abstract
exceptional zero at 1 - delta.  The zero's existence is assumed, not proved.
All numerical checks are exact Decimal arithmetic on the stated rational
inputs; this is not an analytic verification and does not prove Goldbach.
"""

from decimal import Decimal, getcontext


getcontext().prec = 60

EPS = Decimal("0.1")
THETA = Decimal("0.3")
K_EPS = 2
ETA = EPS / Decimal(K_EPS) ** 2
C0_LITERAL = ETA ** 3
C0_CORRECTED = ETA ** -3
DELTA = EPS / Decimal(1000)
LOG_X = Decimal(100) / EPS
X_MINUS_DELTA = (-DELTA * LOG_X).exp()
Q = Decimal(3)
W_M = 2 * X_MINUS_DELTA + X_MINUS_DELTA ** 2
S0_LITERAL = Decimal(0)
S0_CORRECTED = (
    2 * Q ** (-DELTA / THETA) + Q ** (-2 * DELTA / THETA)
)


def values():
    """Return the finite model's quantities for tests and reproducible output."""
    return {
        "eps": EPS,
        "theta": THETA,
        "K_eps": K_EPS,
        "eta": ETA,
        "C0_literal": C0_LITERAL,
        "C0_corrected": C0_CORRECTED,
        "C3_literal": C0_LITERAL ** (K_EPS - 1),
        "C3_corrected": C0_CORRECTED ** (K_EPS - 1),
        "delta": DELTA,
        "X_minus_delta": X_MINUS_DELTA,
        "W_m": W_M,
        "S0_literal": S0_LITERAL,
        "S0_corrected": S0_CORRECTED,
        "target": Decimal(1) - 2 * EPS,
    }


def main():
    data = values()
    print("Literal C0 counterexample model (abstract zero at 1-delta)")
    for key in (
        "eps", "theta", "K_eps", "eta", "C0_literal", "C0_corrected",
        "C3_literal", "C3_corrected", "delta", "X_minus_delta",
        "W_m", "S0_literal", "S0_corrected", "target",
    ):
        print(f"{key:14s} = {data[key]}")
    print(f"W_m > 1-2eps?                 {data['W_m'] > data['target']}")
    print(f"C0_literal < 1?               {data['C0_literal'] < 1}")
    print(f"S0_literal == 0?              {data['S0_literal'] == 0}")
    print(f"S0_corrected >= W_m?          "
          f"{data['S0_corrected'] >= data['W_m']}")


if __name__ == "__main__":
    main()
