#!/usr/bin/env python3
"""Exact small certificates for the B-primitive determinant radicand.

This checks specializations and cyclotomic algebra, not the Galois/period proof.
Requires SymPy.  No full 12-variable discriminant is expanded.
"""
import sympy as sp

t, a, u = sp.symbols("t a u")

# Standard discriminant convention, including its sign.
d_binomial = sp.discriminant(27 * t**14 + 4, t)
assert d_binomial == -(2**40) * (3**39) * (7**14)

# This single specialization proves that no common prime >=5 except 7
# can divide the universal discriminant/resultant quotient.
assert set(sp.factorint(abs(d_binomial))) == {2, 3, 7}

# Characteristic 7 test.  Here f=1, hence the resultant denominator is 1.
g = t**7 + t
d_seven = sp.discriminant(4 + 27 * g**2, t)
assert int(d_seven % 7) == 2
assert int((-3 * d_seven) % 7) == 1
# When the derivative drops from formal degree 13 to actual degree 7,
# the Sylvester resultant in the discriminant identity contributes 27^6.
mod7_resultant_value = -(27**5) * (54**14) * (4**7)
assert mod7_resultant_value == -(2**28) * (3**57)
assert (int(d_seven) - mod7_resultant_value) % 7 == 0

# The reduced wild-plane identity.  This computes its characteristic-7
# resultant formula symbolically, including the formal-degree correction.
beta, f_const = sp.symbols("beta f_const")
wild_numerator = -(27**5) * (54 * beta) ** 14 * (4 * f_const**3) ** 7
wild_quotient = sp.cancel(wild_numerator / f_const**21)
assert sp.expand(wild_quotient + 2**28 * 3**57 * beta**14) == 0
wild_mod7 = sp.Poly(wild_quotient, beta, modulus=7)
assert wild_mod7 == sp.Poly(2 * beta**14, beta, modulus=7)
disc_g_wild = sp.Poly(sp.discriminant(t**7 + beta * t, t), beta, modulus=7)
assert disc_g_wild == sp.Poly(-beta**7, beta, modulus=7)
assert sp.Poly(-3 * wild_mod7.as_expr() - disc_g_wild.as_expr() ** 2,
               beta, modulus=7).is_zero

# The f=a, g=t^7+1 test computes the exact limiting coefficient.
g0 = t**7 + 1
d_a = sp.discriminant(4 * a**3 + 27 * g0**2, t)
expected = -(2**28) * (3**39) * (7**14) * a**21 * (27 + 4 * a**3)**6
assert sp.expand(d_a - expected) == 0
q_a = sp.exquo(sp.Poly(d_a, a), sp.Poly(a**21, a)).as_expr()
q0 = q_a.subs(a, 0)
disc_g0 = sp.discriminant(g0, t)
assert disc_g0 == -(7**7)
assert q0 == -(2**28) * (3**57) * disc_g0**2
assert -3 * q0 == ((2**14) * (3**29) * disc_g0) ** 2

# A primitive 42nd eigenvalue fills the rank-12 complement.  Its 14th
# power is a primitive cube root, so the order-3 subgroup has no invariants.
phi42 = sp.Poly(sp.cyclotomic_poly(42, u), u)
assert phi42.degree() == 12
assert sp.rem(sp.Poly(u**28 + u**14 + 1, u), phi42).is_zero
assert sp.gcd(phi42, sp.Poly(u**14 - 1, u)).degree() == 0

print("PASS: discriminant signs and both primitivity tests")
print("PASS: Delta(0,g) specialization and exact -3 square normalization")
print("PASS: reduced wild-plane restriction -3 Delta = Disc(g)^2 mod 7")
print("PASS: degree Phi_42=12 and fixed-point-free mu_3 restriction")
