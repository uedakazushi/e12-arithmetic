#!/usr/bin/env python3
"""Exact coefficient and change-of-variable checks for Hasse invariants at 2, 3, 7.

This checks identities; the Cech and integral non-lifting proofs are in
papers/e12-arithmetic.tex. Uses SymPy; no floating point or finite sampling.
"""
import sympy as sp

w, x, y, z = sp.symbols('w x y z')
coeff = {}
A = {}
for i, top in [(1,1),(2,2),(3,3),(4,4),(6,6)]:
    for j in range(top+1):
        coeff[i,j] = sp.Symbol(f'u{i}_{j}')
    A[i] = sum(coeff[i,j]*x**j*w**(7*i-6*j) for j in range(top+1))
A[6] += x**7
assert len(coeff) == 21
F = z**2+A[1]*y*z+A[3]*z-y**3-A[2]*y**2-A[4]*y-A[6]
H2 = sp.Poly(F,w,x,y,z).coeff_monomial(w*x*y*z)
H3raw = sp.Poly(sp.expand(F**2),w,x,y,z).coeff_monomial(w**2*x**2*y**2*z**2)
u = coeff[1,1]
v = coeff[2,2]
assert sp.expand(H2-u) == 0
assert sp.expand(H3raw-(u**2-2*v)) == 0

r, s0, s1, q0, q1, q2 = sp.symbols('r s0 s1 q0 q1 q2')
rho = q0+q1*x+q2*x**2
sigma = s0+s1*x
A1 = A[1].subs(w,1)
A2 = A[2].subs(w,1)
A1t = A1.subs(x,x+r)
A2t = A2.subs(x,x+r)
A1new = sp.expand(A1t+2*sigma)
A2new = sp.expand(A2t+3*rho-A1t*sigma-sigma**2)
b2 = A1**2+4*A2
b2new = sp.expand(A1new**2+4*A2new)
assert sp.expand(b2new-(b2.subs(x,x+r)+12*rho)) == 0
assert sp.expand(A1new.coeff(x,1)-(u+2*s1)) == 0
assert sp.expand(b2new.coeff(x,2)-(u**2+4*v+12*q2)) == 0

# Exact raw reduction identities; no probabilistic evaluations.
assert sp.Poly(sp.expand(H3raw-(u**2+4*v)), *coeff.values()).is_zero is False
assert all(int(c)%3==0 for c in sp.Poly(sp.expand(H3raw-(u**2+4*v)), *coeff.values()).coeffs())
print('H2 = u1_1 (mod 2), H3 = u1_1^2 + u2_2 (mod 3).')
print('A1_new = A1(x+r) + 2 sigma; b2_new = b2(x+r) + 12 rho: exact identities verified.')

def coefficient_of_power(poly, power, target):
    """Multiply with exact exponent truncation, independent of the closed formula."""
    terms = sp.Poly(poly, w, x, y, z).terms()
    states = {(0, 0, 0, 0): sp.Integer(1)}
    for _ in range(power):
        nxt = {}
        for exponents, value in states.items():
            for monomial, coeff_value in terms:
                new_exp = tuple(a+b for a, b in zip(exponents, monomial))
                if all(a <= b for a, b in zip(new_exp, target)):
                    nxt[new_exp] = nxt.get(new_exp, 0) + value*coeff_value
        states = {m: sp.expand(value) for m, value in nxt.items()}
    return sp.expand(states.get(target, 0))

aa = sp.symbols('a0:5')
bb = sp.symbols('b0:7')
f = sum(aa[i]*x**i*w**(28-6*i) for i in range(5))
g = x**7 + sum(bb[j]*x**j*w**(42-6*j) for j in range(7))
Fplus = z**2 + y**3 + f*y + g
H7raw = coefficient_of_power(Fplus, 6, (6, 6, 6, 6))
assert sp.expand(H7raw-60*bb[6]) == 0
assert 60 % 7 == 4
print('H7 = 4 b6 (mod 7), sign convention F = z^2 + y^3 + f y + g.')

# A wild translation stabilizer away from the vertex of the affine cone.
t = sp.Symbol('t')
g_wild = x**7+x
delta_g = sp.Poly(g_wild.subs(x, x+t)-g_wild, x, t, modulus=7)
assert delta_g.as_expr() == t**7+t
assert sp.resultant(sp.Integer(1), g_wild, x) == 1
assert int(sp.discriminant(g_wild, x)) % 7 == 6
assert sp.Poly(sp.diff(g_wild, x), x, modulus=7).as_expr() == 1
print('Wild point f=1, g=x^7+x: translation, resultant, and discriminant checks passed.')
print('All checks passed; integral non-lifting and normalization use the written proofs.')
