#!/usr/bin/env python3
"""Exact integral lattice identities for the primitive E12 Fourier cusp.

This verifies polynomial identities over Z, including the absence of a
denominator at 2.  It does not prove the integral q-expansion principle,
normality of Shimura models, or the period comparison; those are proved in
the manuscript using the cited primary sources.

Run: python scripts/verify_e12_fourier_cusp.py
Dependency: SymPy 1.14.0 (Python 3).
"""

import json

import sympy as sp


def borcherds_input(limit=4):
    """Return c(-1),...,c(limit) for the normalized elliptic E4^2/Delta.

    This uses the defining integer series and Euler product, independently
    of a printed initial expansion in the cited literature.
    """
    cutoff = limit + 1

    def multiply(a, b):
        return [sum(a[j] * b[n - j] for j in range(n + 1))
                for n in range(cutoff + 1)]

    e4 = [1] + [240 * sum(d ** 3 for d in sp.divisors(n))
                for n in range(1, cutoff + 1)]
    inverse_product = [1] + [0] * cutoff
    for n in range(1, cutoff + 1):
        factor = [0] * (cutoff + 1)
        for j in range(cutoff // n + 1):
            factor[n * j] = int(sp.binomial(23 + j, 23))
        inverse_product = multiply(inverse_product, factor)
    return multiply(multiply(e4, e4), inverse_product)


def require_zero(matrix, name):
    bad = [(i, sp.expand(entry)) for i, entry in enumerate(matrix)
           if sp.expand(entry) != 0]
    if bad:
        raise AssertionError((name, bad[0]))


def main():
    # E8 has a chain of seven vertices and an eighth vertex at vertex 3.
    e8 = 2 * sp.eye(8)
    for i, j in [(i, i + 1) for i in range(6)] + [(2, 7)]:
        e8[i, j] = e8[j, i] = -1
    e8_minors = [int(e8[:i, :i].det()) for i in range(1, 9)]
    assert all(x > 0 for x in e8_minors)
    assert e8.det() == 1
    hyperbolic = sp.Matrix([[0, 1], [1, 0]])
    g0 = sp.diag(hyperbolic, -e8)
    gram = sp.diag(hyperbolic, g0)
    assert g0.det() == -1 and gram.det() == 1
    assert all(g0[i, i] % 2 == 0 for i in range(10))
    assert all(x.q == 1 for x in g0.inv())

    b = sp.Matrix(sp.symbols("b0:10"))
    c = sp.Matrix(sp.symbols("c0:10"))
    z = sp.Matrix(sp.symbols("z0:10"))

    def quadratic(v):
        return sp.expand((v.T * g0 * v)[0] / 2)

    assert sp.Poly(quadratic(b), *b).domain == sp.ZZ

    def translation(v):
        # Basis order: e, f, then a basis of L0 = U + E8(-1).
        result = sp.eye(12)
        result[0, 1] = -quadratic(v)
        result[0, 2:] = -v.T * g0
        result[2:, 1] = v
        return result

    def tube(v):
        return sp.Matrix([-quadratic(v), 1, *v])

    tb, tc = translation(b), translation(c)
    require_zero(tb.T * gram * tb - gram, "isometry")
    require_zero(tb * tc - translation(b + c), "addition law")
    require_zero(tb * translation(-b) - sp.eye(12), "inverse")
    require_zero(tb * tube(z) - tube(z + b), "tube translation")
    require_zero(tube(z).T * gram * tube(z), "isotropic tube")
    assert tube(z)[1] == 1  # (e, v(z)) = 1.
    assert tb.det() == 1
    for entry in tb:
        assert sp.Poly(entry, *b).domain == sp.ZZ

    a = sp.symbols("a", nonzero=True)
    levi = sp.diag(a, 1 / a, *([1] * 10))
    require_zero(levi.T * gram * levi - gram, "Levi isometry")
    require_zero(levi * tb * levi.inv() - translation(a * b),
                 "Levi conjugation")
    # HMP uses V = T(-1), ell = -e, ell* = f.  The primitive
    # pairing with the same tube vector is therefore still 1.
    hmp_ell = sp.Matrix([-1, 0] + [0] * 10)
    assert (hmp_ell.T * (-gram) * tube(z))[0] == 1

    coefficients = borcherds_input()
    assert coefficients[:4] == [1, 504, 73764, 2695040]
    assert coefficients[1] // 2 == 252

    print(json.dumps({
        "status": "PASS",
        "e8_leading_principal_minors": e8_minors,
        "determinant_L0": -1,
        "determinant_T": 1,
        "normalized_elliptic_E4_squared_over_Delta": {
            str(i - 1): c for i, c in enumerate(coefficients)
        },
        "Borcherds_weight_from_constant_term": 252,
        "identities_over_Z": [
            "even unimodular L0 and integral dual lattice",
            "Eichler isometry, determinant one, addition and inverse",
            "isotropic tube vector and primitive cusp pairing",
            "translation of the tube coordinate",
            "Levi conjugation and HMP quadratic-form sign",
        ],
        "asserts_q_expansion_principle": False,
        "asserts_geometric_period_comparison": False,
        "computes_orthogonal_modular_form_fourier_coefficients": False,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
