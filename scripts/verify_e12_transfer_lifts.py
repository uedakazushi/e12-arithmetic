#!/usr/bin/env python3
"""Exact integral lifts of the degree-five/six transfer classes x104, x132.

Both are specified by a short differential completion against g(x)^2, not by
hundreds of stored monomials.  The checks establish coefficient integrality
over Z[1/6], polynomial invariance, bidegrees, the precise mod-seven evaluation,
and the two leading monomials used to reduce the mixed trace source.
Python 3 and SymPy suffice.  No global relation kernel is computed here.
"""

from functools import lru_cache
from math import prod

import sympy as sp


a = sp.symbols("a0:5")
b = sp.symbols("b0:7")
x = sp.Symbol("x")
A, B, C, D, E = reversed(a)


def differential(q):
    return sp.expand(sum((i + 1) * a[i + 1] * sp.diff(q, a[i])
                         for i in range(4)))


Q104 = (A*C*E**3 - sp.Rational(3, 8)*B**2*E**3
        + sp.Rational(5, 8)*A*D**2*E**2
        + sp.Rational(17, 8)*B*C*D*E**2
        + sp.Rational(151, 36)*C**3*E**2 + B*D**3*E
        - sp.Rational(79, 36)*C**2*D**2*E
        + sp.Rational(185, 96)*C*D**4)
Q132 = (A*C*E**4 - sp.Rational(3, 8)*B**2*E**4
        + sp.Rational(37, 8)*A*D**2*E**3
        + sp.Rational(25, 8)*B*C*D*E**3
        + sp.Rational(143, 36)*C**3*E**3
        - sp.Rational(19, 8)*B*D**3*E**2
        - sp.Rational(55, 12)*C**2*D**2*E**2
        + sp.Rational(15, 8)*C*D**4*E - sp.Rational(27, 128)*D**6)

SPECIAL104 = (A*C*E**3 - 2*A*D**2*E**2 - 3*B**2*E**3
              + 3*B*C*D*E**2 + B*D**3*E - 3*C**3*E**2
              - 2*C**2*D**2*E + 2*C*D**4)
SPECIAL132 = (A*C*E**4 + 2*A*D**2*E**3 - 3*B**2*E**4
              - 3*B*C*D*E**3 + 2*B*D**3*E**2
              + 3*C**3*E**3 + 3*C**2*D**2*E**2
              + C*D**4*E - 3*D**6)


@lru_cache(None)
def squared_septic_coefficients():
    g = x**7 + sum(b[i]*x**i for i in range(7))
    coefficients = sp.Poly(g**2, x)
    return tuple(coefficients.nth(14 - i) for i in range(15))


def complete(q):
    """Return 1716 Phi_14(q); requires differential(q)^15 = 0."""
    out = 0
    current = q
    for i, coefficient in enumerate(squared_septic_coefficients()):
        out += (-1)**i * current * coefficient / prod(range(15 - i, 15))
        current = differential(current)
    assert current == 0
    return sp.expand(1716*out)


@lru_cache(None)
def transfer_lifts():
    """Return the two exact B-integral polynomials, for other certificates."""
    return {"X104": complete(Q104), "X132": complete(Q132)}


def residue(coefficient):
    n, d = sp.Rational(coefficient).as_numer_denom()
    assert int(d) % 7
    return int(n) % 7 * pow(int(d) % 7, -1, 7) % 7


def reduction(q, variables):
    return {e: residue(c) for e, c in sp.Poly(q, *variables).terms()
            if residue(c)}


def is_b_integral(coefficient):
    denominator = int(sp.denom(coefficient))
    for prime in (2, 3):
        while denominator % prime == 0:
            denominator //= prime
    return denominator == 1


def main():
    variables = (*a, *b)
    assert 1716 % 7 == 1
    coefficients = squared_septic_coefficients()
    for i in range(1, 15):
        dg = sum((j + 1) * (b[j + 1] if j < 6 else 1)
                 * sp.diff(coefficients[i], b[j]) for j in range(7))
        assert sp.expand(dg - (15 - i)*coefficients[i - 1]) == 0

    results = {}
    for name, q, target, m, d, terms in (
            ("X104", Q104, SPECIAL104, 5, 14, 284),
            ("X132", Q132, SPECIAL132, 6, 18, 496)):
        lift = transfer_lifts()[name]
        polynomial = sp.Poly(lift, *variables)
        assert len(polynomial.terms()) == terms
        assert all(is_b_integral(c) for _, c in polynomial.terms())
        # The displayed 288 times each lift even has integer coefficients.
        assert all(sp.denom(288*c) == 1 for _, c in polynomial.terms())
        full_derivative = differential(lift) + sum(
            (i + 1) * (b[i + 1] if i < 6 else 1) * sp.diff(lift, b[i])
            for i in range(7))
        assert sp.expand(full_derivative) == 0
        for e, _ in polynomial.terms():
            assert sum(e[:5]) == m
            assert sum((4 - i)*e[i] for i in range(5)) + sum(
                (7 - i)*e[5 + i] for i in range(7)) == d
            assert sum(e[5:]) <= 2
        evaluated = lift.subs(dict.fromkeys(b, 0))
        assert reduction(evaluated, a) == reduction(target, a)
        results[name] = lift
        print(f"PASS {name}: {terms} terms, B-integral, invariant, "
              f"bidegree ({m},{4*m+6*d}), exact transfer evaluation.")

    # On the one-root chart b0=0, b_{7-j}=c_j.  All variables are ordered as
    # u4,u3,u2,u1,u0,c1,...,c6; smaller first differing exponent is larger.
    # The two polynomials have fixed positive weight, so this comparison is
    # the restriction of a genuine weighted monomial order.
    one_root_variables = tuple(reversed(a)) + tuple(reversed(b[1:]))
    for name, expected, unit in (
            ("X104", (0, 0, 1, 4, 0) + (0,)*6, 2),
            ("X132", (0, 0, 0, 6, 0) + (0,)*6, 4)):
        reduced = reduction(results[name].subs(b[0], 0), one_root_variables)
        leading = min(reduced)
        assert leading == expected and reduced[leading] == unit
        print(f"PASS {name}: full one-root leading monomial {leading}, unit {unit}.")

    print("The lift formula and coefficient recurrence prove invariance over B; "
          "no higher-f transfer presentation or global relation kernel is asserted.")
    return results


if __name__ == "__main__":
    main()
