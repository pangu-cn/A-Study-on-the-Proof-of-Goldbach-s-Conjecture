"""Conditional Fraction interval enclosure for the Case 8 endpoint residual.

This script certifies a sign only for the *reconstructed* g*g/Laplace model
and exact rational inputs a=24/25, x=3/100, y=433/100, eta=1/10000.  It does
not certify that Heath--Brown's printed Table 5 value 4.33 is a lower bound,
does not certify the source's row quantifier or q/T transfer, and is not a
proof of Case 8 or Goldbach.  The underlying formulas are transcribed from a
local text extraction whose OCR/layout damage has not been visually resolved.

All arithmetic in the enclosure is exact Fraction arithmetic.  Trigonometric
and exponential evaluations use Taylor polynomials with explicit rational
remainder bounds; theta is enclosed by rational endpoints with opposite signs
and a derivative interval of fixed sign.  Run with:
    python -B experiments/case8_rational_interval_probe.py
"""

from dataclasses import dataclass
from fractions import Fraction


def F(value):
    return value if isinstance(value, Fraction) else Fraction(value)


@dataclass(frozen=True)
class Interval:
    lo: Fraction
    hi: Fraction

    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError("reversed interval")

    def __add__(self, other):
        other = as_interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-as_interval(other))

    def __rsub__(self, other):
        return as_interval(other) - self

    def __mul__(self, other):
        other = as_interval(other)
        values = (self.lo * other.lo, self.lo * other.hi,
                  self.hi * other.lo, self.hi * other.hi)
        return Interval(min(values), max(values))

    __rmul__ = __mul__

    def reciprocal(self):
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError("interval divisor contains zero")
        values = (1 / self.lo, 1 / self.hi)
        return Interval(min(values), max(values))

    def __truediv__(self, other):
        return self * as_interval(other).reciprocal()

    def __rtruediv__(self, other):
        return as_interval(other) / self


def as_interval(value):
    if isinstance(value, Interval):
        return value
    value = F(value)
    return Interval(value, value)


def square(x):
    if x.lo >= 0:
        return Interval(x.lo * x.lo, x.hi * x.hi)
    if x.hi <= 0:
        return Interval(x.hi * x.hi, x.lo * x.lo)
    return Interval(Fraction(0), max(x.lo * x.lo, x.hi * x.hi))


def trig_point(x, cosine, degree=40):
    """Enclose sin/cos(x), for rational 0 <= x <= 3, by Taylor + Lagrange."""
    if x < 0 or x > 3:
        raise ValueError("trig argument outside certified range [0,3]")
    total = Fraction(0)
    if cosine:
        # cos through degree 40; the degree-41 Lagrange remainder is bounded
        # by x^41/41! because every derivative of cosine is at most 1.
        for k in range(degree // 2 + 1):
            power = 2 * k
            term = x ** power / _factorial(power)
            total += term if k % 2 == 0 else -term
    else:
        # sin through degree 39; use the same degree-41 remainder bound.
        for k in range((degree - 1) // 2 + 1):
            power = 2 * k + 1
            term = x ** power / _factorial(power)
            total += term if k % 2 == 0 else -term
    remainder = x ** 41 / _factorial(41)
    return Interval(total - remainder, total + remainder)


def _factorial(n):
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


def sin_theta(theta):
    # theta is in [0.9,1.1] subset [0,pi/2], where sin is increasing.
    return Interval(trig_point(theta.lo, False).lo,
                    trig_point(theta.hi, False).hi)


def cos_theta(theta):
    # theta is in [0.9,1.1] subset [0,pi/2], where cos is decreasing.
    return Interval(trig_point(theta.hi, True).lo,
                    trig_point(theta.lo, True).hi)


def sin_twice_theta(theta):
    # 2theta lies in (11/7, 3) subset (pi/2, pi), so sin decreases.
    angle = 2 * theta
    return Interval(trig_point(angle.hi, False).lo,
                    trig_point(angle.lo, False).hi)


def cos_twice_theta(theta):
    # 2theta lies in (0,pi), so cos decreases.
    angle = 2 * theta
    return Interval(trig_point(angle.hi, True).lo,
                    trig_point(angle.lo, True).hi)


def exp_point(x, terms=80):
    """Enclose exp(x) for rational 0 <= x <= 6 with a positive tail bound."""
    if x < 0 or x > 6:
        raise ValueError("exponential argument outside certified range [0,6]")
    term = Fraction(1)
    total = term
    for k in range(1, terms + 1):
        term *= x / k
        total += term
    next_term = term * x / (terms + 1)
    ratio_bound = x / (terms + 2)
    if ratio_bound >= 1:
        raise ArithmeticError("Taylor tail ratio is not contractive")
    tail = next_term / (1 - ratio_bound)
    return Interval(total, total + tail)


def exp_interval(x):
    # exp is increasing; the endpoints use exact Taylor enclosures.
    return Interval(exp_point(x.lo).lo, exp_point(x.hi).hi)


def theta_root_certificate():
    lo = Fraction(9873757058, 10**10)
    hi = Fraction(9873757059, 10**10)

    def equation_at(point):
        theta = as_interval(point)
        sn = trig_point(point, False)
        cs = trig_point(point, True)
        return square(sn) - 2 + 2 * point * cs / sn

    lower_sign = equation_at(lo)
    upper_sign = equation_at(hi)
    if not (lower_sign.lo > 0 and upper_sign.hi < 0):
        raise ArithmeticError("theta endpoint signs were not certified")

    theta = Interval(lo, hi)
    sn = sin_theta(theta)
    cs = cos_theta(theta)
    derivative = 2 * sn * cs + 2 * cs / sn - 2 * theta / square(sn)
    if derivative.hi >= 0:
        raise ArithmeticError("theta root derivative sign was not certified")
    return theta, lower_sign, upper_sign, derivative


def p_real(r, length, exp_rL):
    if r == 0:
        return length
    return (exp_rL - 1) / r


def q_real(r, length, exp_rL):
    if r == 0:
        return square(length) / 2
    return (exp_rL - 1 - r * length) / (r * r)


def p_complex_real_imag(r, zeta, e_rL, c2, s2):
    # P(r+i*zeta)=(exp((r+i*zeta)L)-1)/(r+i*zeta), with zeta*L=2theta.
    nr = e_rL * c2 - 1
    ni = e_rL * s2
    den = r * r + square(zeta)
    return ((nr * r + ni * zeta) / den,
            (ni * r - nr * zeta) / den)


def q_complex_real_imag(r, zeta, length, e_rL, c2, s2, twice_theta):
    # Q(z)=(exp(zL)-1-zL)/z^2; all operations are rational intervals.
    nr = e_rL * c2 - 1 - r * length
    ni = e_rL * s2 - twice_theta
    real_den = r * r - square(zeta)
    imag_den = 2 * r * zeta
    den = square(r * r + square(zeta))
    return ((nr * real_den + ni * imag_den) / den,
            (ni * real_den - nr * imag_den) / den)


def weighted_transform(r, theta, a, zeta, length, A, c, c0, cc, cs, s2, c2):
    e_rL = exp_interval(r * length)
    p0 = p_real(r, length, e_rL)
    q0 = q_real(r, length, e_rL)
    pc_re, pc_im = p_complex_real_imag(r, zeta, e_rL, c2, s2)
    qc_re, _qc_im = q_complex_real_imag(
        r, zeta, length, e_rL, c2, s2, 2 * theta)
    bracket = (square(c) * q0 + Fraction(1, 2) * qc_re
               + c0 * p0 + cc * pc_re + cs * pc_im)
    return square(A) * bracket


def residual_interval(*, include_secondary=False):
    """Enclose H; optionally also R=2D-F(0)+(1/4+eta)f(0).

    R is the reconstructed Lemma 6.3 residual for the same test function.
    Its sign does not depend on adopting Table 2's optimized function/values.
    """
    theta, lower_sign, upper_sign, derivative = theta_root_certificate()
    a = Fraction(24, 25)
    x = Fraction(3, 100)
    y = Fraction(433, 100)
    eta = Fraction(1, 10000)

    sn = sin_theta(theta)
    c = cos_theta(theta)
    tan = sn / c
    zeta = a * tan
    length = 2 * theta / zeta
    A = a / square(c)
    c0 = -2 * c * sn / zeta
    cc = -c * sn / zeta
    cs = (1 + 2 * square(c)) / (2 * zeta)

    s2 = sin_twice_theta(theta)
    c2 = cos_twice_theta(theta)
    j_y = weighted_transform(y, theta, a, zeta, length, A,
                             c, c0, cc, cs, s2, c2)
    j_y_minus_x = weighted_transform(y - x, theta, a, zeta, length, A,
                                     c, c0, cc, cs, s2, c2)
    j_0 = weighted_transform(Fraction(0), theta, a, zeta, length, A,
                             c, c0, cc, cs, s2, c2)
    f0 = square(A) * ((square(c) + Fraction(1, 2)) * length + c0 + cc)
    h = j_y - j_y_minus_x - j_0 + (Fraction(11, 24) + eta) * f0
    if include_secondary:
        secondary = (2 * (j_y - j_y_minus_x) - j_0
                     + (Fraction(1, 4) + eta) * f0)
        return theta, lower_sign, upper_sign, derivative, f0, h, secondary
    return theta, lower_sign, upper_sign, derivative, f0, h


def decimal_outward(value, digits=18, upper=False):
    scale = 10**digits
    scaled = value * scale
    integer = (-((-scaled.numerator) // scaled.denominator)
               if upper else scaled.numerator // scaled.denominator)
    sign = "-" if integer < 0 else ""
    whole, fractional = divmod(abs(integer), scale)
    return f"{sign}{whole}.{fractional:0{digits}d}"


def main():
    theta, lower_sign, upper_sign, derivative, f0, h, secondary = (
        residual_interval(include_secondary=True)
    )
    print("Conditional on the reconstructed source formula and exact rational inputs")
    print(f"theta in [{float(theta.lo):.12g}, {float(theta.hi):.12g}]")
    print(f"theta equation endpoint signs: lower > 0 ({float(lower_sign.lo):.3g}), "
          f"upper < 0 ({float(upper_sign.hi):.3g})")
    print(f"theta derivative interval upper bound: {float(derivative.hi):.12g} < 0")
    print(f"f(0) enclosure: [{float(f0.lo):.16g}, {float(f0.hi):.16g}]")
    print(f"H enclosure: [{decimal_outward(h.lo)}, {decimal_outward(h.hi, upper=True)}]")
    print(f"Lemma 6.3 R enclosure: [{decimal_outward(secondary.lo)}, "
          f"{decimal_outward(secondary.hi, upper=True)}]")
    print(f"strict negative upper endpoint: {h.hi < 0}")
    if h.hi >= 0 or secondary.hi >= 0:
        raise SystemExit("no negative sign certificate was obtained")


if __name__ == "__main__":
    main()
