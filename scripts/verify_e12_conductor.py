#!/usr/bin/env python3
"""Exact finite certificates for the global conductor and Veronese corollaries.

The all-degree normalization theorem is proved in the manuscript by Hermite
reciprocity.  These checks verify the resulting finite algebra, its pairing,
and the residue arithmetic; they do not substitute for that theorem.
"""
from itertools import product
from math import gcd

import sympy as sp


def main():
    i, c, a, h = sp.symbols("i c a h")
    variables = (i, c, a, h)
    relations = [a*a, a*i, a*c, i*i, i*h, c*c, c*h, h*h,
                 i*c - 2*a*h]
    gb = sp.groebner(relations, *variables, modulus=7, order="lex")
    leading = [p.LM(order=gb.order).exponents for p in gb.polys]
    assert len(leading) == 9
    # All squares are leading monomials, so this enumerates every possible
    # standard monomial, without imposing an unproved degree cutoff.
    for j in range(4):
        assert tuple(2 if k == j else 0 for k in range(4)) in leading
    standard = [e for e in product(range(2), repeat=4)
                if not any(all(e[j] >= d[j] for j in range(4))
                           for d in leading)]
    assert len(standard) == 6
    assert [sum(sum(e) == d for e in standard) for d in range(3)] == [1, 4, 1]
    basis = [sp.Integer(1), a, i, c, h, a*h]

    def reduced(expression):
        return sp.Poly(gb.reduce(expression)[1], *variables, modulus=7)

    def socle_coefficient(expression):
        return int(reduced(expression).coeff_monomial(a*h)) % 7

    full_pairing = sp.Matrix([[socle_coefficient(x*y) for y in basis]
                             for x in basis])
    linear_pairing = sp.Matrix([[socle_coefficient(x*y) for y in [a, i, c, h]]
                               for x in [a, i, c, h]])
    assert int(linear_pairing.det()) % 7 == 4
    assert int(full_pairing.det()) % 7 != 0
    assert all(reduced(a*h*x).is_zero for x in [a, i, c, h])

    # The quotient module C/A has basis [c],[H],[aH].  The quotient A/f
    # acts faithfully by the identity and the two displayed nilpotent maps.
    action_a = sp.Matrix([[0, 0, 0], [0, 0, 0], [0, 1, 0]])
    action_i = sp.Matrix([[0, 0, 0], [0, 0, 0], [2, 0, 0]])
    assert action_a**2 == sp.zeros(3)
    assert action_i**2 == sp.zeros(3)
    assert action_a*action_i == sp.zeros(3)
    assert sp.Matrix.hstack(sp.eye(3).reshape(9, 1),
                            action_a.reshape(9, 1),
                            action_i.reshape(9, 1)).rank() == 3

    # gcd(d,196,252)=gcd(d,28), so these 28 residue classes prove the
    # arithmetic criterion for every positive Veronese index d.
    assert gcd(196, 252) == 28
    for residue in range(28):
        divisor = gcd(residue, 28)
        defect_survives = any(s % divisor == 0 for s in (6, 34, 38))
        normal = residue % 4 == 0 or residue % 7 == 0
        assert defect_survives != normal
    print("PASS: nine quadratic relations, six standard monomials, Hilbert (1,4,1).")
    print("PASS: perfect socle pairing and faithful rank-three conductor-quotient action.")
    print("PASS: all Veronese residue classes; normal iff 4 divides d or 7 divides d.")
    print("The global normalization and conductor identifications use the manuscript proof.")


if __name__ == "__main__":
    main()
