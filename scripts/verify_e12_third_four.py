#!/usr/bin/env python3
"""Order-four fixed family: mixed derivatives and weighted ADE bounds."""

from fractions import Fraction
from functools import cache
from math import lcm

import sympy as sp


def mixed():
    coeffs = sp.symbols("t1 t3 t5 b0 b2 b4")
    mon = ((1, 0), (3, 0), (5, 0), (0, 1), (2, 1), (4, 1))
    W = dict(zip(mon, coeffs, strict=True))

    def d(i, j):
        return 6 * i + 14 * j

    @cache
    def L(i, j):
        assert 0 <= d(i, j) <= 38
        if j >= 2:
            # L(P_y x^i y^(j-2)) = 0 for j=2
            assert j == 2
            return -sum(c * L(i + u, 0) for (u, v), c in W.items() if v) / 3
        assert i < 6
        r = sum((42 - d(u, v)) * c * K(i + u, j + v) for (u, v), c in W.items())
        return sp.expand(r / (d(i, j) - 43))

    @cache
    def K(i, j):
        assert 0 <= d(i, j) <= 76
        if i >= 6:
            z = (i - 6) * L(i - 7, j) if i > 6 else 0
            return (
                -(z + sum(u * c * K(i + u - 7, j + v) for (u, v), c in W.items() if u))
                / 7
            )
        if j >= 2:
            z = (j - 2) * L(i, j - 3) if j > 2 else 0
            return -(z + sum(c * K(i + u, j - 2) for (u, v), c in W.items() if v)) / 3
        return sp.Integer((i, j) == (5, 1))

    D = sp.Poly(sum((42 - d(u, v)) * c * L(u, v) for (u, v), c in W.items()), *coeffs)
    weights = [42 - d(*m) for m in mon]
    for exps, _ in D.terms():
        assert sum(i * k for i, k in zip(exps, weights, strict=True)) == 40
    assert D.coeff_monomial(coeffs[0] * coeffs[5]) == -144 * (
        sp.Rational(1, 37) + sp.Rational(1, 5)
    )
    print("D40", D.as_expr())


def local_weights():
    r = Fraction
    weights = [(r(1, 2), r(1, 2), r(1, n + 1)) for n in range(1, 13)]
    weights.extend((r(1, 2), r(n - 2, 2 * (n - 1)), r(1, n - 1)) for n in range(4, 13))
    weights.extend((r(1, 2), r(1, 3), a) for a in (r(1, 4), r(2, 9), r(1, 5)))
    for w in weights:
        assert 1 < sum(w) < 2
        assert lcm(*(x.denominator for x in w)) <= 30
    assert 30 * (127 + 43) < 42 * 127
    print("ADE", len(weights), max(lcm(*(x.denominator for x in w)) for w in weights))


def centre(p):
    assert p % 84 == 43
    n = p - 1
    i, j, k, z = 6, (p - 43) // 4, (p + 13) // 4, n // 2
    assert 1 + i + j + k + z == 7 * i + 4 * j == j + 3 * k == 2 * z == n
    print("nonminimal", p, i, j, k, z)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    mixed()
    local_weights()
    for p in (127, 211, 379):
        centre(p)
    # On the coarse b2 chart in p=421 the codimension-three locus needs
    # at least four generators. Verify the linear term and indecomposables.
    from math import factorial, prod
    from itertools import combinations
    counts = (210, 1, 24, 53, 132)
    assert sum(counts) == 420 and 1 + 24*2 + 53*7 == 24 + 132*3 == 420
    assert factorial(420) // prod(factorial(i) for i in counts) % 421 == 225
    assert [(421**i-1)//4 % 4 for i in range(1, 4)] == [1, 2, 3]
    weights = {'u': 1, 'U': 1, 'v': 3, 'V': 3}
    for m in ('uv', 'uV', 'uuuu', 'uUUU'):
        assert sum(weights[k] for k in m) % 4 == 0
        assert all(sum(weights[k] for k in a) % 4 for j in range(1, len(m))
                   for a in combinations(m, j))
    print("p=421: linear coefficient 225, four indecomposable monomials")
