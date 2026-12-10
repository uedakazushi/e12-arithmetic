#!/usr/bin/env python3
"""Exact polynomial certificates for the v0.5 module arguments.

Checks the two explicit linear slices, the dual-number substitutions used
to identify the reduced wild image, and the three C7 cohomology witnesses.
The uniform exponent, group-cohomology freeness, and global image assertions
are proved in the accompanying TeX; this script verifies their algebraic
inputs, not those theorems by finite testing.  Dependency: SymPy.
"""
from itertools import combinations_with_replacement
from math import comb
import sympy as s

a = s.symbols('a0:5')
t = s.symbols('t')
translated = {
    a[i]: sum(comb(j, i)*a[j]*t**(j-i) for j in range(i, 5))
    for i in range(5)
}
K = 3*a[3]**2-8*a[4]*a[2]
y = a[3]*a[2]-6*a[4]*a[1]
assert s.expand((a[3]/4).subs(translated, simultaneous=True)-a[3]/4-a[4]*t) == 0
assert s.expand(K.subs(translated, simultaneous=True)-K) == 0
assert s.expand(y.subs(translated, simultaneous=True)-y-K*t) == 0
print('PASS: a4 and K20 linear slices over Z[1/6]')

x, u, v, eps = s.symbols('x u v eps')
def dual(expr):
    """Discard eps^2 and higher before reducing modulo seven."""
    expr = s.expand(expr)
    return expr.coeff(eps, 0)+eps*expr.coeff(eps, 1)

def zero_mod7(expr):
    # A harmless Laurent denominator in v occurs in the second substitution.
    poly = s.Poly(s.expand(v**4*dual(expr)), x, u, v, eps)
    return all(int(c) % 7 == 0 for c in poly.coeffs())

g = x**7-v**6*x
assert zero_mod7(g.subs(x, x+v)-g)
assert s.expand((u+eps*x).subs(x, x+v)-(u+eps*v+eps*x)) == 0
shift = v+eps/v**4  # beta=-v^6, hence v-eps*v^2/beta.
g2 = x**7-v**6*x+eps*x**2
expected = x**7+(-v**6+2*eps*v)*x+eps*x**2
assert zero_mod7(g2.subs(x, x+shift)-expected)
print('PASS: both dual-number translations in characteristic seven')

z = s.symbols('z0:5')
sigma = {z[i]: sum(comb(j, i)*z[j] for j in range(i, 5)) for i in range(5)}
def act(expr):
    return s.Poly(s.expand(s.sympify(expr).subs(sigma, simultaneous=True)), *z, modulus=7).as_expr()

def coeff(expr, monomial):
    return int(s.Poly(expr, *z, modulus=7).coeff_monomial(monomial)) % 7

def ell(n, expr):
    if n == 0:
        return coeff(expr, 1)
    if n == 1:
        return coeff(expr, z[0])
    return (-coeff(expr, z[2]**2)+3*coeff(expr, z[1]*z[3])
            +coeff(expr, z[0]*z[4])) % 7

q1 = sum(pow(i+1, -1, 7)*z[i] for i in range(5))
qs = (s.Integer(1), q1, z[4]*q1)
for n, q in enumerate(qs):
    basis = [s.prod(z[i] for i in indices)
             for indices in combinations_with_replacement(range(5), n)]
    assert all(ell(n, act(m)-m) == 0 for m in basis)
    assert ell(n, q) == 1
    norm = s.Integer(0)
    current = q
    for _ in range(7):
        norm += current
        current = act(current)
    assert s.Poly(norm, *z, modulus=7).is_zero

# The seven norm factors are permuted cyclically and are monic in z0.
for j in range(7):
    factor = sum(z[i]*j**i for i in range(5))
    next_factor = sum(z[i]*((j+1) % 7)**i for i in range(5))
    assert s.Poly(act(factor)-next_factor, *z, modulus=7).is_zero
    assert s.Poly(factor, z[0]).LC() == 1
print('PASS: q0,q1,q2 are C7 cocycles with nonboundary functionals')
print('PASS: resultant factors form a monic C7 norm in z0')
