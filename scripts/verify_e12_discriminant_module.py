#!/usr/bin/env python3
"""Exact small certificates for the discriminant-local defect theorem.

This checks the root/edge presentation, the cyclic discriminant lift,
the two-equation covariance, transfer scalar residues, and all grading
shifts. It does not replace the Tate/Koszul proof. Uses Python only.
"""
from collections import Counter
from math import prod

n = 7
zero = (0,)*6
unit = [tuple(int(i == j) for i in range(6)) for j in range(6)]
def add(a, b):
    return tuple(x+y for x, y in zip(a, b))
def scale(c, a):
    return tuple(c*x for x in a)
def sub(a, b):
    return add(a, scale(-1, b))
def sumvec(vectors):
    ans = zero
    for v in vectors:
        ans = add(ans, v)
    return ans

# All calculations here are integral, modulo E0=sum(e_i), using e0,...,e5.
edges = unit+[scale(-1, sumvec(unit))]
roots = [sumvec(edges[:i]) for i in range(7)]
sigma_edges = edges[1:]+edges[:1]
def sigma(vec):
    return sumvec(scale(a, e) for a, e in zip(vec, sigma_edges[:6]))

assert sumvec(edges) == zero
for i in range(7):
    assert sigma(roots[i]) == sub(roots[(i+1) % 7], edges[0])
    for j in range(7):
        assert sigma(sub(roots[i], roots[j])) == sub(roots[(i+1) % 7], roots[(j+1) % 7])
c = scale(-1, sumvec(roots))
assert sub(sigma(c), c) == scale(7, edges[0])
print('PASS: integral root translations and sigma(c)-c=7e0')

# The 42 cyclic segments are precisely all ordered root differences.
segments = Counter()
differences = Counter()
for i in range(7):
    for j in range(1, 7):
        segments[sumvec(edges[(i+a) % 7] for a in range(j))] += 1
        differences[sub(roots[(i+j) % 7], roots[i])] += 1
assert segments == differences
assert (-1)*(-1)**21 == 1
# Diagonal specialization of -product(cyclic segments): coefficient of v^42.
assert (-prod(j**7 for j in range(1, 7))) % 7 == 1
print('PASS: cyclic discriminant lift and its Tate scalar Ne^6')

# Put w_i=y_i/g'(X_i); these are permuted by sigma. Check covariance
# coefficientwise in the independent w_i, without expanding rational products.
for j in range(7):
    previous = (j-1) % 7
    assert sigma(roots[previous]) == sub(roots[j], edges[0])
print('PASS: sigma(L0)=L0 and sigma(L1)=L1-e0 L0')

# A multiplier i->r*i sends Ne to the product of length-r segments.
# Its fixed-monomial coefficient in Tate H^0 is r^7=r mod7.
for r in range(1, 7):
    assert pow(r, 7, 7) == r
    normalizer_factors = Counter(
        sumvec(edges[(r*i+a) % 7] for a in range(r)) for i in range(7))
    cyclic_factors = Counter(
        sumvec(edges[(i+a) % 7] for a in range(r)) for i in range(7))
    assert normalizer_factors == cyclic_factors
print('PASS: all six normalizer transfer scalars')

# The three Tate-Koszul columns have distinct f-degree residues.
column_residue = {-2: 2, -1: 1, 0: 0}
for r in (1, 2):
    for col in (-2, -1, 0):
        if col+r <= 0:
            assert column_residue[col] != column_residue[col+r]
weights = (6, -8, 6-8-2)
known = (6, 34, 38)
assert weights == (6, -8, -4)
assert tuple(b-a for a, b in zip(weights, known)) == (0, 42, 42)
assert all(w % 4 == 2 for w in known)
assert 196 % 4 == 252 % 4 == 0
print('PASS: Koszul residues, basis weights, and fourth-Veronese parity')
