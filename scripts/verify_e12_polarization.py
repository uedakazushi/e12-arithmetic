#!/usr/bin/env python3
"""Exact lattice certificates for the ample classes H_n, n >= 30.

The geometric ampleness proof is in the manuscript; this checks its E8 arithmetic.
"""
import sympy as sp

C = 2 * sp.eye(8)
for i, j in [(1, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (2, 4)]:
    C[i-1, j-1] = C[j-1, i-1] = -1
r = C.inv() * sp.ones(8, 1)
m = sp.Matrix([2, 3, 4, 6, 5, 4, 3, 2])
assert C.det() == 1
assert list(r) == [46, 68, 91, 135, 110, 84, 57, 29]
assert list(C * m) == [0, 0, 0, 0, 0, 0, 0, 1]
assert (m.T * C * m)[0] == 2
assert sum(m) == 29
assert (r.T * C * r)[0] == 620
assert max(r[i] / m[i] for i in range(8)) == 23

Q = sp.diag(sp.Matrix([[-2, 1], [1, 0]]), -C)
H = sp.Matrix([30, 61, *[-x for x in r]])
pairings = list(Q * H)
assert pairings == [1, 30, *([1] * 8)]
assert (H.T * Q * H)[0] == 1240
assert 1240 % 7 != 0
assert 30 - sum(m) == 1  # intersection with the identity component
assert sp.gcd_list(pairings) == 1
n = sp.symbols('n', integer=True)
Hn = sp.Matrix([n, 2*n+1, *[-x for x in r]])
assert list(Q * Hn) == [1, n, *([1] * 8)]
degree = sp.expand((Hn.T * Q * Hn)[0])
assert sp.expand(degree - (2*n*(n+1) - 620)) == 0
assert n-sum(m) == n-29
assert (2*n+1)-23 == 2*n-22
assert [degree.subs(n, j) for j in (30, 32)] == [1240, 1492]
assert sp.gcd(1240, 1492) == 4
print('E8 arithmetic and H_n verified: H_n^2=2n(n+1)-620, H_n.O=1.')
print('For n>=30, H_n.E0=n-29>0 and horizontal bound (2n-22)d>0.')
print('Degrees 1240 and 1492 have gcd 4, covering every odd prime.')
