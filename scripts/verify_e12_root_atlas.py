#!/usr/bin/env python3
"""Exact coordinate certificates for the degree-seven one-root atlas.

Python 3 + SymPy.  The finite-flat and trace arguments are proved in the
manuscript; this script checks the polynomial coordinate isomorphism,
root-change groupoid, and the rank-seven companion-matrix trace.
"""
from math import comb
import sympy as sp

x, r, s = sp.symbols('x r s')
a = sp.symbols('a0:5')
b = sp.symbols('b0:7')
f = sum(a[i]*x**i for i in range(5))
g = x**7 + sum(b[i]*x**i for i in range(7))
fr = sp.Poly(f.subs(x, x+r), x)
gr = sp.Poly(g.subs(x, x+r), x)
u = sp.symbols('u0:5')
v = sp.symbols('v1:7')
F = sum(u[i]*x**i for i in range(5))
H = x**7 + sum(v[i-1]*x**i for i in range(1,7))
forward = {u[i]: fr.nth(i) for i in range(5)}
forward.update({v[i-1]: gr.nth(i) for i in range(1,7)})
assert sp.expand(F.subs(x, x-r).xreplace(forward)-f) == 0
assert sp.expand(H.subs(x, x-r).xreplace(forward)-g+g.subs(x,r)) == 0

back_a = sp.Poly(F.subs(x, x-r), x)
back_b = sp.Poly(H.subs(x, x-r), x)
backward = {a[i]:back_a.nth(i) for i in range(5)}
backward.update({b[i]:back_b.nth(i) for i in range(7)})
assert sp.expand(g.subs(x,r).xreplace(backward)) == 0
for z, expr in forward.items():
    assert sp.expand(expr.xreplace(backward)-z) == 0
print('PASS: S[r]/(g(r)) is B[r,u0,...,u4,v1,...,v6], with inverse formulas.')

translated_f = sp.Poly(F.subs(x,x+s),x)
translated_h = sp.Poly(H.subs(x,x+s),x)
change = {u[i]:translated_f.nth(i) for i in range(5)}
change.update({v[i-1]:translated_h.nth(i) for i in range(1,7)})
assert sp.expand(H.xreplace(change)-H.subs(x,x+s)+H.subs(x,s)) == 0
assert sp.expand(F.xreplace(change)-F.subs(x,x+s)) == 0

# A second root change composes by addition modulo the two root equations.
t = sp.symbols('t')
change_t = {z:expr.subs(s,t) for z,expr in change.items()}
for z in (*u,*v):
    assert sp.expand(change_t[z].xreplace(change)-change[z].subs(s,s+t)) == 0
print('PASS: the root-change groupoid has arrow equation H(s)=0 and additive composition.')

# Multiplication by s on B[v1,...,v6][s]/(H(s)).
M = sp.zeros(7)
for j in range(6):
    M[j+1,j] = 1
for i in range(1,7):
    M[i,6] = -v[i-1]
assert sp.expand(M.charpoly(x).as_expr()-H) == 0
assert sp.trace(sp.eye(7)) == 7
assert sp.trace(M) == -v[5]
assert sp.expand(sp.trace(M**2)-(v[5]**2-2*v[4])) == 0
print('PASS: the finite-free algebra has rank 7, trace(1)=7, and the expected root traces.')
print('All exact root-atlas certificates passed.')
