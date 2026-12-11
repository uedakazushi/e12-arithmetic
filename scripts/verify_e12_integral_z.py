#!/usr/bin/env python3
"""Exact low-weight Z lattices in the 21-coefficient E12 invariant ring.

2026-12-12 / v0.18. No finite-generation assertion is made by this script.
Requires SymPy. Run: python scripts/verify_e12_integral_z.py

The rational invariant ring is polynomial in weights
(4,10,12,16,18,22,24,28,30,36,42). The code checks integral
polynomial representatives, group invariance via c4/c6 translation,
and saturation certificates for every weight <=20. Higher coefficient
variables have weights >=21 and cannot enter these components.

A saturation certificate consists of a unimodular coefficient minor for
all but the last basis vector, zero last-vector coefficients on that
minor, and content one of the last vector. Thus every rational linear
combination with integral coefficients has integral basis coordinates.
"""

import json
from functools import reduce
from math import gcd

import sympy as sp


NAMES = "u v h q s u0 v1 h2 q3 s5 v0 h1 q2 s4".split()
XS = sp.symbols(" ".join(NAMES))
u, v, h, q, s, u0, v1, h2, q3, s5, v0, h1, q2, s4 = XS
WEIGHTS = (1, 2, 3, 4, 6, 7, 8, 9, 10, 12, 14, 15, 16, 18)
x, r = sp.symbols("x r")


def poly(expr):
    return sp.Poly(sp.expand(expr), *XS, domain=sp.QQ)


def integral_poly(expr, weight):
    result = poly(expr)
    assert all(c.q == 1 for c in result.coeffs()), weight
    assert all(sum(a * b for a, b in zip(m, WEIGHTS)) == weight
               for m, c in result.terms()), weight
    return result


def content(f):
    return reduce(gcd, [abs(int(c)) for c in f.coeffs()], 0)


B = u**2 + 4*v
C = u*h + 2*q
H = h**2 + 4*s
B1 = 2*u*u0 + 4*v1
C1 = u*h2 + u0*h + 2*q3
H1 = 2*h*h2 + 4*s5
B0 = u0**2 + 4*v0
C2 = u*h1 + u0*h2 + 2*q2
H2 = h2**2 + 2*h*h1 + 4*s4

U = B**2 - 24*C                    # [x^4] c4
V = 2*B*B1 - 24*C1                 # [x^3] c4
W = B1**2 + 2*B*B0 - 24*C2        # [x^2] c4
D = -B**3 + 36*B*C - 216*H         # [x^6] c6
E = -3*B**2*B1 + 36*(B*C1+B1*C) - 216*H1  # [x^5] c6
T = (-3*B**2*B0 - 3*B*B1**2
     + 36*(B*C2+B1*C1+B0*C) - 216*H2)      # [x^4] c6

# Independent coefficient extraction from the generalized equation.
A1 = u*x + u0
A2 = v*x**2 + v1*x + v0
A3 = h*x**3 + h2*x**2 + h1*x
A4 = q*x**4 + q3*x**3 + q2*x**2
A6 = x**7 + s*x**6 + s5*x**5 + s4*x**4
b2 = A1**2 + 4*A2
b4 = A1*A3 + 2*A4
b6 = A3**2 + 4*A6
c4 = sp.Poly(sp.expand(b2**2 - 24*b4), x)
c6 = sp.Poly(sp.expand(-b2**3 + 36*b2*b4 - 216*b6), x)
for degree, value in ((4, U), (3, V), (2, W)):
    assert sp.expand(c4.nth(degree) - value) == 0
for degree, value in ((7, -864), (6, D), (5, E), (4, T)):
    assert sp.expand(c6.nth(degree) - value) == 0

b8_top = u**2*s + 4*v*s - u*h*q + v*h**2 - q**2
delta = -B**2*b8_top - 8*C**3 - 27*H**2 + 9*B*C*H
assert sp.expand(U**3 - D**2 - 1728*delta) == 0
assert content(poly(E)) == 6
assert content(poly(V)) == 4

I10 = U*D + 1512*V
K12 = (D**2 + 2016*E - U**3)/1728
K16 = (6048*W + 3*D*V - 2*U*E)/1728
K18 = (6048**2*T + 30240*D*E + 10*D**3 - 10*U**2*I10)/3456
K20 = (I10**2 - U**5 - 1728*U**2*K12 - 1741824*U*K16)/48771072

named = {
    "U4": integral_poly(U, 4),
    "I10": integral_poly(I10, 10),
    "K12": integral_poly(K12, 12),
    "K16": integral_poly(K16, 16),
    "K18": integral_poly(K18, 18),
    "K20": integral_poly(K20, 20),
}
assert all(content(f) == 1 for f in named.values())
assert sp.expand(K12 - 7*E/6 + delta) == 0
assert sp.expand(K20 - (3*V**2 - 8*U*W)/64) == 0

# Denominator-free certificates, checked against the original rational
# definitions after expansion in independent Weierstrass coefficients.
b = u*u0 + 2*v1
Z0 = u**2*s + 4*v*s - u*h*q + v*h**2 - q**2
Z1 = (u**2*s5 + 2*u*u0*s + 4*v*s5 + 4*v1*s
      - u*h*q3 - (u*h2+u0*h)*q + 2*v*h*h2 + v1*h**2 - 2*q*q3)
assert sp.expand(4*Z0 - B*H + C**2) == 0
assert sp.expand(4*Z1 - B*H1 - B1*H + 2*C*C1) == 0
K16_integral = (7*(2*b**2+B*B0-12*C2) + B*Z1 - 8*b*Z0
                + 9*H*C1 - 6*C*H1)
J18 = (b*(B**5-48*B**3*C+360*B*C**2+324*B**2*H-3888*C*H)
       + 6*C1*(-B**4+30*B**2*C+288*C**2-324*B*H) - 54*D*H1)
K18_integral = 10584*T + 35*J18 - 5*D*delta
J20 = u*u0*v1 + v1**2 - u**2*v0 - v*u0**2 - 4*v*v0
K20_integral = (B**2*J20 - 9*B*b*C1 + 27*C1**2 + 3*U*C2
                + 12*C*b**2 + 6*B*C*B0)
assert sp.expand(K16 - K16_integral) == 0
assert sp.expand(K18 - K18_integral) == 0
assert sp.expand(K20 - K20_integral) == 0

# Translation invariance is checked with independent abstract coefficients.
aU, aV, aW, aD, aE, aT = sp.symbols("aU aV aW aD aE aT")
translation = {
    aU: aU,
    aV: aV + 4*aU*r,
    aW: aW + 3*aV*r + 6*aU*r**2,
    aD: aD - 6048*r,
    aE: aE + 6*aD*r - 18144*r**2,
    aT: aT + 5*aE*r + 15*aD*r**2 - 30240*r**3,
}
aI = aU*aD + 1512*aV
aK12 = (aD**2 + 2016*aE - aU**3)/1728
aK16 = (6048*aW + 3*aD*aV - 2*aU*aE)/1728
aK18 = (6048**2*aT + 30240*aD*aE + 10*aD**3 - 10*aU**2*aI)/3456
aK20 = (aI**2 - aU**5 - 1728*aU**2*aK12
        - 1741824*aU*aK16)/48771072
for value in (aU, aI, aK12, aK16, aK18, aK20):
    assert sp.expand(value.xreplace(translation) - value) == 0

# Integral divisibility and torsion-freeness also preserve invariance under
# the fiber-coordinate subgroup: every displayed rational expression is
# formed from c4/c6 coefficients, and S_Z tensor Z[G] is torsion-free.

basis = {
    0: ([sp.Integer(1)], [], ["1"]),
    4: ([U], [], ["U4"]),
    8: ([U**2], [], ["U4^2"]),
    10: ([I10], [], ["I10"]),
    12: ([U**3, K12], [u**12], ["U4^3", "K12"]),
    14: ([U*I10], [], ["U4 I10"]),
    16: ([U**4, U*K12, K16], [u**16, u**10*s],
         ["U4^4", "U4 K12", "K16"]),
    18: ([U**2*I10, K18], [u**18], ["U4^2 I10", "K18"]),
    20: ([U**5, U**2*K12, U*K16, K20],
         [u**20, u**14*s, u**8*s5],
         ["U4^5", "U4^2 K12", "U4 K16", "K20"]),
}

# Rational dimensions from the already proved rational slice.
rational_weights = (4, 10, 12, 16, 18, 22, 24, 28, 30, 36, 42)
dimensions = [1] + [0]*20
for w in rational_weights:
    for m in range(w, 21):
        dimensions[m] += dimensions[m-w]

certificates = {}
for weight in range(21):
    expressions, pivots, labels = basis.get(weight, ([], [], []))
    assert len(expressions) == dimensions[weight]
    if not expressions:
        continue
    fs = [integral_poly(f, weight) for f in expressions]
    assert len(pivots) == len(fs)-1
    matrix = sp.Matrix([[f.coeff_monomial(m) for f in fs[:-1]]
                        for m in pivots])
    determinant = int(matrix.det()) if pivots else 1
    assert abs(determinant) == 1
    assert all(fs[-1].coeff_monomial(m) == 0 for m in pivots)
    assert content(fs[-1]) == 1
    certificates[weight] = {
        "basis": labels,
        "pivot_monomials": [str(m) for m in pivots],
        "pivot_determinant": determinant,
        "last_vector_content": 1,
    }

# In weight 12 the naive coefficient algebra Z[coeff(c4,c6,D_W)]
# is exactly Z{U^3,E,delta}. Translation adds
# (6*b+7*c)*(D*r-3024*r^2) to a*U^3+b*E+c*delta.
# Hence its G-invariants are Z{U^3,7E-6delta}=Z{U^3,6K12}.
assert sp.expand(6*K12 - 7*E + 6*delta) == 0
assert sp.Rational(7, 6).q != 1
assert gcd(6, 7) == 1
assert named["K18"].coeff_monomial(u**12*s) == -5
assert named["K18"].coeff_monomial(u**4*v0) == -127008
assert gcd(5, 127008) == 1

# All products of positive weights summing to20, using the already checked
# complete lattices. The product sublattice has Smith form(1,1,1,m20).
m20 = 2**12 * 3**5 * 7**2
assert m20 == 48771072
assert sp.expand(I10**2 - U**5 - 1728*U**2*K12
                 - 1741824*U*K16 - m20*K20) == 0
decomposable_matrix = sp.Matrix([
    [1, 0, 0, 1], [0, 1, 0, 1728],
    [0, 0, 1, 1741824], [0, 0, 0, m20]])
from sympy.matrices.normalforms import smith_normal_form
assert smith_normal_form(decomposable_matrix, domain=sp.ZZ) == sp.diag(1, 1, 1, m20)

# Small exact integer witnesses for the generic Gauss-valuation argument
# in the paper. These examples do not establish its generic lower bound.
def p_valuation(number, prime):
    number = abs(int(number))
    assert number
    value = 0
    while number % prime == 0:
        value += 1
        number //= prime
    return value


determinant_samples = []
for prime, aa, expected in (
        (2, (x, 0, 1, 0, x**7), 12),
        (3, (0, x**2, 0, 1, x**7), 6)):
    a1, a2, a3, a4, a6 = aa
    bb2, bb4, bb6 = a1**2+4*a2, a1*a3+2*a4, a3**2+4*a6
    cc4 = sp.expand(bb2**2 - 24*bb4)
    cc6 = sp.expand(-bb2**3 + 36*bb2*bb4 - 216*bb6)
    dw = sp.Poly(sp.expand((cc4**3 - cc6**2)/1728), x, domain=sp.ZZ)
    res = int(sp.resultant(cc4, cc6, x))
    disc = int(sp.discriminant(dw.as_expr(), x))
    assert p_valuation(res, prime) == expected
    assert p_valuation(disc, prime) == 0
    f_short, g_short = -cc4/48, -cc6/864
    delta_short = sp.expand(4*f_short**3 + 27*g_short**2)
    delta504 = sp.discriminant(delta_short, x)/sp.resultant(f_short, g_short, x)**3
    assert -3*delta504 == sp.Rational(2**40*3**58*disc, res**3)
    determinant_samples.append({
        'prime': prime, 'resultant': res,
        'resultant_valuation': expected, 'discriminant_valuation': 0,
        's252_valuation': (40-3*expected)//2 if prime == 2 else (58-3*expected)//2})

# The eleven integral centered coordinates: test the binomial identities
# with independent c4/c6 coefficients, before substituting Weierstrass data.
N = sp.Integer(6048)
c4_symbols = sp.symbols('C0:5')
c6_symbols = sp.symbols('D0:7')
c4_generic = sum(c4_symbols[i]*x**i for i in range(5))
c6_generic = -864*x**7 + sum(c6_symbols[j]*x**j for j in range(7))
shifted4 = sp.Poly(c4_generic.subs(x, x+r), x)
shifted6 = sp.Poly(c6_generic.subs(x, x+r), x)
generic_translation = {c4_symbols[i]: shifted4.nth(i) for i in range(5)}
generic_translation.update({c6_symbols[j]: shifted6.nth(j) for j in range(7)})
assert sp.expand(generic_translation[c6_symbols[6]] - c6_symbols[6] + N*r) == 0
seed_P = [sp.expand(sum(sp.binomial(k, i)*N**(4-k)*c4_symbols[k]
                       *c6_symbols[6]**(k-i) for k in range(i, 5)))
          for i in range(5)]
d_all = c6_symbols + (sp.Integer(-864),)
seed_Q = [sp.expand(sum(sp.binomial(k, j)*N**(7-k)*d_all[k]
                       *c6_symbols[6]**(k-j) for k in range(j, 8)))
          for j in range(6)]
for value in seed_P + seed_Q:
    assert sp.expand(value.xreplace(generic_translation) - value) == 0

print(json.dumps({
    "status": "PASS",
    "max_weight": 20,
    "rational_weights": rational_weights,
    "lattice_bases": certificates,
    "primitive_polynomial_terms": {name: len(f.terms()) for name, f in named.items()},
    "naive_c4_c6_coefficient_invariants_weight12_index": 1728,
    "naive_c4_c6_discriminant_coefficient_invariants_weight12_index": 6,
    "weight20_relation_K20_coefficient": 48771072,
    "weight20_relation_K20_coefficient_factorization": {"2": 12, "3": 5, "7": 2},
    "weight20_indecomposables": {"free_rank": 0, "smith_torsion": [m20]},
    "denominator_free_identities": "PASS",
    "determinant_integer_samples": determinant_samples,
    "integral_centered_seed_count": len(seed_P) + len(seed_Q),
    "centered_seed_translation_identities": "PASS",
    "asserts_finite_generation": False,
    "asserts_integral_modular_form_comparison_at_2_3": False,
}, indent=2))
