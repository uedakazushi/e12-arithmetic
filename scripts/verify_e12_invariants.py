#!/usr/bin/env python3
"""Exact checks for translation invariants of a quartic and monic septic.

Base ring for the arithmetic assertions: B = Z[1/6].
This verifies polynomial identities and rational kernels, NOT a comparison
with a canonical integral automorphic-form ring.

Proof of the exact order 49 assertion (independent of this computation):
For R = B[coefficients(F), coefficients(G)]^Ga with x -> x+t,
R_2=R_6=0, R_4=B*a, R_8=B*a^2, R_10=B*J10,
R_12=B*J12 + B*a^3, and
R_16=B*H16 + B*a*J12 + B*a^4.
The first statements follow by expanding the few monomials of these weights.
At weight 16 write u*e+v*b*c+w*a*d+z*a*c^2 (plus a^4).
Invariance is equivalent to 3*u+7*v=0 and 4*v+6*w+14*z=0.
Over B its solutions are precisely B*H16 + B*a*J12.
Thus the weight-20 decomposables are spanned by
a^5, a^2*J12, a*H16, J10^2. Their b^2 coefficients belong to 49*B.
The b^2 coefficient of K20 is 3, a unit of B. Therefore n*K20 can be
decomposable only if n is in 49*B. The displayed 49*K20 identity proves
the converse: its class in (R_+ / R_+^2)_20 has annihilator exactly 49*B.

The kernel computations below are over Q and do not claim to compute the
full integral invariant lattice. The preceding elementary coefficient
argument is what proves the arithmetic assertion.
"""

from functools import reduce
from math import gcd
import sympy as s

x, t = s.symbols("x t")
a, b, e, f1, f0, c, d, g4, g3, g2, g1, g0 = s.symbols(
    "a b e f1 f0 c d g4 g3 g2 g1 g0")
variables = (a, c, b, d, e, g4, f1, g3, f0, g2, g1, g0)
weights = (4, 6, 10, 12, 16, 18, 22, 24, 28, 30, 36, 42)
F = a*x**4 + b*x**3 + e*x**2 + f1*x + f0
G = x**7 + c*x**6 + d*x**5 + g4*x**4 + g3*x**3 + g2*x**2 + g1*x + g0
Ft, Gt = s.Poly(F.subs(x, x+t), x), s.Poly(G.subs(x, x+t), x)
translation = dict(zip((a, b, e, f1, f0),
                       (Ft.nth(i) for i in range(4, -1, -1))))
translation.update(zip((c, d, g4, g3, g2, g1, g0),
                       (Gt.nth(i) for i in range(6, -1, -1))))
derivatives = {v: s.diff(translation[v], t).subs(t, 0) for v in variables}

J10 = 7*b - 4*a*c
J12 = 7*d - 3*c**2
H16 = 7*e - 3*b*c + 2*a*d
K20 = 3*b**2 - 8*a*e
J20 = 7*b**2 - 8*a*b*c + a**2*c**2 + 3*a**2*d
invariants = {"A": (a, 4), "J10": (J10, 10), "J12": (J12, 12),
              "H16": (H16, 16), "K20": (K20, 20), "J20": (J20, 20)}
for name, (polynomial, weight) in invariants.items():
    assert s.expand(polynomial.subs(translation, simultaneous=True)-polynomial) == 0
    assert {sum(i*w for i, w in zip(monomial, weights))
            for monomial, _ in s.Poly(polynomial, *variables).terms()} == {weight}

assert s.expand(7*J20 - J10**2 - 3*a**2*J12) == 0
assert s.expand(7*K20 - 3*J20 + 8*a*H16 - a**2*J12) == 0
assert s.expand(49*K20 - 3*J10**2 + 56*a*H16 - 16*a**2*J12) == 0
print("PASS: six translation invariants, their weights, and three integral identities.")


def monomials_of_weight(weight, index=0):
    if weight < 0:
        return []
    if index == len(variables):
        return [s.Integer(1)] if weight == 0 else []
    return [variables[index]**power * monomial
            for power in range(weight // weights[index] + 1)
            for monomial in monomials_of_weight(weight-power*weights[index], index+1)]


def primitive_polynomial(vector, monomials):
    scale = s.ilcm(*(int(q.q) for q in vector)) if len(vector) > 1 else vector[0].q
    coefficients = [int(q*scale) for q in vector]
    content = reduce(gcd, coefficients, 0)
    return s.expand(sum(q//content*m for q, m in zip(coefficients, monomials)))


def rational_kernel(weight):
    monomials = monomials_of_weight(weight)
    target = monomials_of_weight(weight-6)
    columns = [s.expand(sum(s.diff(m, v)*derivatives[v] for v in variables))
               for m in monomials]
    matrix = s.zeros(len(target), len(monomials))
    for j, polynomial in enumerate(columns):
        terms = s.Poly(polynomial, *variables)
        for i, monomial in enumerate(target):
            matrix[i, j] = terms.coeff_monomial(monomial)
    kernel = [primitive_polynomial(vector, monomials) for vector in matrix.nullspace()]
    print(f"weight {weight:2}: {len(monomials)} monomials; dim_Q invariants={len(kernel)}")
    print("  monomials:", monomials)
    print("  rational kernel basis (primitive integer representatives):", kernel)
    return len(kernel)


expected = {2: 0, 4: 1, 6: 0, 8: 1, 10: 1, 12: 2, 14: 1, 16: 3, 20: 4}
for weight, dimension in expected.items():
    assert rational_kernel(weight) == dimension

decomposables = (a**5, a**2*J12, a*H16, J10**2)
assert [s.Poly(q, *variables).coeff_monomial(b**2) for q in decomposables] == [0, 0, 0, 49]
assert s.Poly(K20, *variables).coeff_monomial(b**2) == 3
print("PASS: coefficient data for the exact order-49 proof documented above.")
