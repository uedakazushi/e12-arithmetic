#!/usr/bin/env python3
"""Exact certificates for E12 integral slices and special-fiber normalization.

Requires SymPy. This checks algebraic identities, not an identification with
an integral automorphic-form ring. The proofs of normalization, finiteness,
Frobenius lifting, conductor and saturation termination are in the manuscript.
"""
from functools import reduce
from math import gcd
import sympy as sp

x, s, u = sp.symbols('x s u')
aa = sp.symbols('a0:5')
bb = sp.symbols('b0:7')
a, b, c, d, E = aa[4], aa[3], bb[6], bb[5], bb[4]
variables = aa + bb
weights = tuple(28-6*i for i in range(5)) + tuple(42-6*j for j in range(7))
f = sum(aa[i]*x**i for i in range(5))
g = x**7 + sum(bb[j]*x**j for j in range(7))
ft, gt = sp.Poly(f.subs(x, x+s), x), sp.Poly(g.subs(x, x+s), x)
translation = dict(zip(aa, (ft.nth(i) for i in range(5))))
translation.update(zip(bb, (gt.nth(j) for j in range(7))))

def translated(q):
    return sp.expand(q.subs(translation, simultaneous=True))

def invariant(q):
    assert sp.expand(translated(q)-q) == 0

def weight(q, expected):
    assert {sum(e*w for e,w in zip(m,weights))
            for m,coeff in sp.Poly(q,*variables).terms()} == {expected}

J = 7*d-3*c**2
I = 49*E-35*c*d+10*c**3
U = -42*E+31*c*d-9*c**3
for q,w in ((J,12),(I,18)):
    invariant(q)
    weight(q,w)
assert sp.expand(translated(U)-U-s*J) == 0
assert sp.expand(7*U-c*J+6*I) == 0
weight(U,18)
assert sp.diff(U,E) == -42
assert sp.diff(U,d) == 31*c
print('PASS: integral ordinary slice U18/J12, identity 7U18=cJ12-6I18, and smooth-chart derivatives.')

# Polynomial coordinates on the open a4 != 0.
v = b/(4*a)
assert sp.cancel(v.subs(translation, simultaneous=True)-v-s) == 0
fhat = sp.Poly(sp.expand(f.subs(x,x-v)),x)
ghat = sp.Poly(sp.expand(g.subs(x,x-v)),x)
assert sp.cancel(fhat.nth(3)) == 0
assert sp.expand(fhat.as_expr().subs(x,x+v)-f) == 0
assert sp.expand(ghat.as_expr().subs(x,x+v)-g) == 0
assert sp.cancel(ghat.nth(6)+(7*b-4*a*c)/(4*a)) == 0
assert sp.cancel(fhat.nth(2)+(3*b**2-8*a*aa[2])/(8*a)) == 0
print('PASS: a4-chart coordinates, inverse substitutions, and low-weight identifications.')

# Eleven integral polynomial coordinates generating after 7 is inverted.
F = [sp.expand(7**(4-i)*sp.Poly(f.subs(x,x-c/7),x).nth(i))
     for i in range(5)]
G = [sp.expand(7**(7-j)*sp.Poly(g.subs(x,x-c/7),x).nth(j))
     for j in range(6)]
for j in range(1,6):
    assert all(int(coeff)%7 == 0 for coeff in sp.Poly(G[j],*variables).coeffs())
    G[j] = sp.expand(G[j]/7)
for i,q in enumerate(F):
    invariant(q)
    weight(q,28-6*i)
    assert reduce(gcd,(abs(int(t)) for t in sp.Poly(q,*variables).coeffs()),0) == 1
for j,q in enumerate(G):
    invariant(q)
    weight(q,42-6*j)
    assert reduce(gcd,(abs(int(t)) for t in sp.Poly(q,*variables).coeffs()),0) == 1
assert F[4] == a
assert sp.expand(F[3]-(7*b-4*a*c)) == 0
assert sp.expand(G[5]-J) == 0
assert sp.expand(G[4]-I) == 0
H16 = 7*aa[2]-3*b*c+2*a*d
assert sp.expand(F[2]-7*H16+2*a*J) == 0
print('PASS: eleven primitive integral depressed coordinates and first saturation step H16.')

# Trace formula with d1=0. There are 6! permutations for each choice of origin.
dr = (sp.Integer(0),) + sp.symbols('d2:8')
e2 = lambda vv: sum(vv[i]*vv[j] for i in range(7) for j in range(i+1,7))
cr = -sum(dr)
dd = e2(dr)
trace = 720*sum(e2(tuple(z-origin for z in dr)) for origin in dr)
assert sp.expand(trace+3600*(7*dd-3*cr**2)) == 0
assert (-3600)%7 == 5
assert 3*(-3600)%7 == 1
assert 6*720%7 == 1
print('PASS: S7-trace e2 = -3600 J12 and Sylow-7 transfer multiplier.')

# The missing invariant and the non-vertex obstruction.
assert sp.Poly(J+3*c**2,*variables, modulus=7).is_zero
assert sp.Poly(I-3*c**3,*variables, modulus=7).is_zero
assert sp.Poly(6*I-c*J,*variables, modulus=7).is_zero
assert sp.resultant(u,g,x) == u**7
assert translated(c)-c == 7*s
assert [variables[i] for i,w in enumerate(weights) if w == 6] == [c]
assert all(w >= 4 for w in weights)
print('PASS: c^2,c^3 lift, c does not; resultant specialization is u^7.')
print('All exact identity checks passed. The all-N and structural conclusions use the written proofs.')
