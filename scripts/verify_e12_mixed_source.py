#!/usr/bin/env python3
"""Exact checks for the mixed trace source and its finite box construction.

The complete trace source and its characteristic-seven kernel are not expanded.
``trace_box`` constructs any requested box trace symbolically from six root
differences and five quartic coefficients.  The proof of completeness is the
relative trace argument and the characteristic-seven leading monomials.
"""

from functools import lru_cache
from math import prod

import sympy as sp


ROOTS = sp.symbols("r0:6") + (sp.Integer(0),)
U = sp.symbols("u0:5")
PURE_POWERS = (2, 2, 2, 3, 6, 7)


def elementary(values, k):
    e = [sp.Integer(1)] + [sp.Integer(0)] * k
    for value in values:
        for j in range(k, 0, -1):
            e[j] += value * e[j - 1]
    return e[k]


@lru_cache(None)
def centered_column(i, j):
    """Zero-based column j: c_1,...,c_6,d_0,...,d_4."""
    if j < 6:
        return elementary([ROOTS[i] - ROOTS[h] for h in range(7) if h != i], j + 1)
    ell = j - 6
    return sum(sp.binomial(k, ell) * U[k] * ROOTS[i] ** (k - ell)
               for k in range(ell, 5))


def trace_box(e, eps2=0, eps3=0, m0=0, m1=0, powers=PURE_POWERS):
    if len(e) != 6 or any(type(a) is not int or not 0 <= a < p
                          for a, p in zip(e, powers)):
        raise ValueError("pure-g exponents are outside the box")
    if eps2 not in (0, 1) or eps3 not in (0, 1) or m0 not in range(7) or m1 not in range(7):
        raise ValueError("quartic exponents are outside the box")
    return sum(sp.prod(centered_column(i, j) ** a for j, a in enumerate(e) if a)
               * centered_column(i, 9) ** eps3 * centered_column(i, 8) ** eps2
               * centered_column(i, 7) ** m1 * centered_column(i, 6) ** m0
               for i in range(7))


def bounds(powers):
    pure_root_top = sum(j * (p - 1) for j, p in enumerate(powers, 1))
    box_count = prod(powers) * 2 ** 2 * 7 ** 2
    ordinary = pure_root_top + 2 + 3 + 6 * 4 + 6 * 5
    return dict(box_count=box_count, source_count=box_count + 21,
                root_top=pure_root_top + 1 + 2 + 6 * 3 + 6 * 4,
                weight_top=6 * pure_root_top + 10 + 16 + 6 * 22 + 6 * 28,
                ordinary_top=ordinary,
                dube_base=(ordinary ** 2 + 1) // 2 + ordinary)


def main():
    assert bounds(PURE_POWERS) == dict(box_count=197568, source_count=197589,
                                      root_top=120, weight_top=776,
                                      ordinary_top=134, dube_base=9112)
    zero = (0,) * 6
    assert trace_box(zero) == 7
    assert sp.expand(trace_box((1, 0, 0, 0, 0, 0))) == 0

    k20 = 3 * U[3] ** 2 - 8 * U[4] * U[2]
    i32 = 12 * U[0] * U[4] - 3 * U[1] * U[3] + U[2] ** 2
    for i in range(7):
        shift = [centered_column(i, j + 6) for j in range(5)]
        assert sp.expand(k20.xreplace(dict(zip(U, shift))) - k20) == 0
        assert sp.expand(i32.xreplace(dict(zip(U, shift))) - i32) == 0

    n1 = sp.prod(sum(k * U[k] * r ** (k - 1) for k in range(1, 5)) for r in ROOTS)
    p = sp.prod(sum(U[k] * r ** k for k in range(5)) for r in ROOTS)
    assert k20.subs(U[4], 0) == 3 * U[3] ** 2
    assert i32.subs({U[4]: 0, U[3]: 0}) == U[2] ** 2
    assert n1.subs({U[4]: 0, U[3]: 0, U[2]: 0}) == U[1] ** 7
    assert p.subs({U[4]: 0, U[3]: 0, U[2]: 0, U[1]: 0}) == U[0] ** 7

    print("PASS: box/source counts and the three degree bounds", bounds(PURE_POWERS))
    print("PASS: trace identities, exact K20/I32 invariance and five triangular parameters")
    print("The global characteristic-seven kernel and the huge bounded matrix were not computed.")


if __name__ == "__main__":
    main()
