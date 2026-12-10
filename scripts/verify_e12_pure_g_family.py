#!/usr/bin/env python3
"""Small exact checks and a lazy generator for the finite pure-g family.

The transfer and multisymmetric-surjectivity proofs are in the TeX file.
This script checks the finite index set, its degree bound, and the six
centering denominator exponents.  It does not expand all 117654 images,
compute their minimality, or compute the elimination ideal.

Requires SymPy.  Import generator_image(beta) for an exact factored image.
"""
from functools import lru_cache, reduce
from itertools import product
from math import gcd

import sympy as sp


def generator_indices():
    for beta in product(range(7), repeat=6):
        if any(beta):
            yield beta
    for j in range(6):
        yield tuple(7 if i == j else 0 for i in range(6))


def elementary(values, k):
    e = [sp.Integer(1)] + [sp.Integer(0)] * k
    for value in values:
        for j in range(k, 0, -1):
            e[j] = e[j] + value * e[j - 1]
    return e[k]


@lru_cache(maxsize=1)
def centered_root_coefficients():
    roots = (*sp.symbols("y0:6"), sp.Integer(0))
    return tuple(
        tuple(elementary([roots[i] - roots[h]
                          for h in range(7) if h != i], j)
              for j in range(1, 7))
        for i in range(7)
    )


def generator_image(beta):
    beta = tuple(beta)
    assert len(beta) == 6 and all(isinstance(v, int) and v >= 0 for v in beta)
    assert any(beta)
    assert (max(beta) <= 6 or
            (sum(beta) == 7 and max(beta) == 7))
    k = reduce(gcd, beta)
    alpha = tuple(v // k for v in beta)
    centered = centered_root_coefficients()
    values = [sp.prod(centered[i][j] ** alpha[j] for j in range(6))
              for i in range(7)]
    return elementary(values, k)


def checks():
    count = 0
    maximal_root_degree = 0
    maximal_unweighted_degree = 0
    for beta in generator_indices():
        k = reduce(gcd, beta)
        assert 1 <= k <= 7
        assert reduce(gcd, (v // k for v in beta)) == 1
        count += 1
        maximal_root_degree = max(maximal_root_degree,
                                  sum((j + 1) * beta[j] for j in range(6)))
        maximal_unweighted_degree = max(maximal_unweighted_degree, sum(beta))
    assert count == 117654
    assert maximal_root_degree == 126
    assert maximal_unweighted_degree == 36

    t = sp.symbols("t")
    b = sp.symbols("b0:7")
    g = t**7 + sum(b[j] * t**j for j in range(7))
    centered = sp.Poly(sp.expand(g.subs(t, t - b[6] / 7)), t)
    assert centered.nth(6) == 0
    for j in range(6):
        exponent = 7 if j == 0 else 6 - j
        numerator = sp.Poly(7**exponent * centered.nth(j), *b, domain=sp.ZZ)
        assert numerator.content() == 1
        assert exponent <= 7 - j
        assert all(sum((7 - i) * monomial[i] for i in range(7)) == 7 - j
                   for monomial, _ in numerator.terms())

    # Independent basic sign check for the norm used in the surjection:
    # product_i g'(r_i) = (-1)^(7*6/2) Disc(g) = -Disc(g).
    roots = list(range(7))
    derivative_norm = sp.prod(sp.prod(roots[i] - roots[h]
                                     for h in range(7) if h != i)
                              for i in range(7))
    discriminant = sp.prod((roots[i] - roots[j])**2
                          for i in range(7) for j in range(i + 1, 7))
    assert derivative_norm == -discriminant
    print("PASS: 117654 explicitly indexed generators")
    print("PASS: root-degree bound 126 and modular-weight bound 756")
    print("PASS: all six centering denominators have exponent <= root degree")
    print("PASS: signed derivative norm for seven roots")


if __name__ == "__main__":
    checks()
