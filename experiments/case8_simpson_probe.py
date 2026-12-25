"""NON-CERTIFIED Case 8 endpoint residual probe.

This exploratory script uses binary floating point and a Simpson rule.  It is
not an interval certificate and must not be used as a theorem input.  The test
function formula is reconstructed from local text extraction of Heath--Brown
(1992), Lemmas 7.1/7.5 and 8.5; OCR damage and the source's unanalysed rounding
errors remain relevant.  Run with: python -B experiments/case8_simpson_probe.py
"""

import math


def theta_equation(theta):
    return math.sin(theta) ** 2 - 2 * (1 - theta / math.tan(theta))


def solve_theta():
    """Bisect the nonzero k=2 solution on the stated bracket [0.5, 1.4]."""
    lo, hi = 0.5, 1.4
    f_lo = theta_equation(lo)
    f_hi = theta_equation(hi)
    if f_lo * f_hi >= 0:
        raise ArithmeticError("theta root is not bracketed")
    for _ in range(100):
        mid = (lo + hi) / 2
        f_mid = theta_equation(mid)
        if f_lo * f_mid <= 0:
            hi, f_hi = mid, f_mid
        else:
            lo, f_lo = mid, f_mid
    return (lo + hi) / 2


def endpoint_probe(n):
    """Return a floating-point Simpson approximation to H(.03,4.33,1e-4)."""
    if n <= 0 or n % 2:
        raise ValueError("Simpson subdivision count must be positive and even")

    a = 0.96  # Printed Table 5 scale, treated as a floating input here.
    x = 0.03
    y = 4.33
    eta = 0.0001
    theta = solve_theta()
    zeta = a * math.tan(theta)
    gamma = theta / zeta
    sec2 = 1 / math.cos(theta) ** 2

    def f(t):
        # Convolution formula reconstructed from g*g; this is not an
        # outward-rounded evaluation of the original paper's table algorithm.
        return a * sec2 * (
            a * sec2 * (gamma - t / 2) * math.cos(zeta * t)
            + a * (2 * gamma - t)
            + math.sin(2 * theta - zeta * t) / math.sin(2 * theta)
            - 2 * (1 + math.sin(theta - zeta * t) / math.sin(theta))
        )

    def laplace(z):
        right = 2 * gamma
        step = right / n
        total = f(0) + f(right) * math.exp(-z * right)
        for i in range(1, n):
            t = i * step
            total += (4 if i % 2 else 2) * f(t) * math.exp(-z * t)
        return total * step / 3

    h = laplace(-y) - laplace(x - y) - laplace(0) + (11 / 24 + eta) * f(0)
    return theta, gamma, f(0), h


def main():
    print("NON-CERTIFIED binary64 Simpson probe; do not use as theorem input")
    for n in (2000, 4000, 8000, 16000):
        theta, gamma, f0, residual = endpoint_probe(n)
        print(f"n={n} theta={theta:.16g} gamma={gamma:.16g} "
              f"f0={f0:.16g} H={residual:.16g}")


if __name__ == "__main__":
    main()
