#!/usr/bin/env python3
"""Exact finite inputs to the E12 continuation and cone arguments.

The filtered comparison, the sign of the quartic coefficient and the
universal statements are not inferred from a test on examples.
"""
from collections import Counter
from itertools import combinations, permutations
from math import gcd

from sympy import Poly, expand, symbols

from verify_e12_triangulation import (
    P, det, dot, dual_vertices, solve, sub, vertices,
)
from verify_e12_novikov import closed, height, label


# In the central minimal model d = sum(J)+42m, n = |J|+2m.
Q = (1, 6, 14, 21)
subsets = [s for k in range(5) for s in combinations(Q, k)]


def hom(d, n):
    return [(s, (d-sum(s))//42) for s in subsets
            if (d-sum(s)) % 42 == 0 and n == len(s)+2*((d-sum(s))//42)]


assert hom(42, 2) == [((), 1)] and hom(42, 4) == [(Q, 0)]
assert hom(0, 2) == [(Q, -1)] and not hom(0, 1)
assert all(hom(i, 1) == [((i,), 0)] for i in Q)
collapsed = Counter()
exceptions = []
for word in permutations(Q):
    vertices_on_path = [43]
    for i in word:
        vertices_on_path.append(vertices_on_path[-1]-i)
    assert vertices_on_path[-1] == 1 and min(vertices_on_path) == 1
    for j in range(3):
        left, right = word[j:j+2]
        assert not hom(left+right, 1)  # F^2
        pair = tuple(sorted((left, right)))
        assert hom(left+right, 2) == [(pair, 0)]
        key = (word[:j], pair, word[j+2:])
        collapsed[key] += 1 if left < right else -1
    for j in (0, 1):
        segment = word[j:j+3]
        d = sum(segment)
        assert not hom(d, 2)  # mu^3
        if hom(d, 1):
            assert hom(d, 1) == [((21,), 0)] and word[-1 if j == 0 else 0] == 21
            exceptions.append((word, j))  # both outer factors use z
assert len(collapsed) == 36 and not any(collapsed.values())
assert len(exceptions) == 12
print("PASS: 24 quartic paths, 36 cancelled pairs, 12 exterior-square terms")

# Weierstrass invariants and the elliptic involution on the w=1 chart.
x, y, z, E, D, H, C = symbols("x y z E D H C")
a1, a2, a3, a4, a6 = -x, -E, H, D, C
b2, b4, b6 = a1**2+4*a2, a1*a3+2*a4, a3**2+4*a6
c4 = expand(b2**2-24*b4)
c6 = expand(-b2**3+36*b2*b4-216*b6)
assert c4 == x**4-8*E*x**2+24*H*x+16*E**2-48*D
assert Poly(c6, C).coeff_monomial(C) == -864
f = z**2+a1*y*z+a3*z-y**3-a2*y**2-a4*y-a6
inv = -z-a1*y-a3
assert expand(f.subs(z, inv)-f) == 0
assert expand(inv.subs(z, inv)-z) == 0
assert expand(f.diff(z).subs(z, inv)+f.diff(z)) == 0
assert Poly(inv-z, x, y, z, H, modulus=2).coeff_monomial(x*y) == 1
print("PASS: c4, c6, integral involution and its nontrivial reduction modulo 2")

# All old edge intervals, without choosing any triangulation of a facet.
intervals = []
for v, w in combinations(vertices, 2):
    n = gcd(*sub(w, v))
    chain = [tuple(v[j]+i*(w[j]-v[j])//n for j in range(3)) for i in range(n+1)]
    intervals.extend(zip(chain, chain[1:]))
assert len(intervals) == 15


def cells(h):
    """Find vertices of Q_h and all their active inequalities."""
    data = {}
    for t in combinations(P, 3):
        if not det(t):
            continue
        point = solve(t, [h[label[v]] for v in t])
        gaps = {v: h[label[v]]-dot(point, v) for v in P}
        if min(gaps.values()) >= 0:
            cell = frozenset(v for v, gap in gaps.items() if gap == 0)
            assert any(all(dot(v, r) == -1 for v in cell) for r in dual_vertices)
            data[cell] = point
    for pair in intervals:
        endpoints = [point for c, point in data.items() if set(pair) <= c]
        assert len(endpoints) == 2
        mid = tuple((a+b)/2 for a, b in zip(*endpoints))
        for v in P:
            gap = h[label[v]]-dot(mid, v)
            assert gap == 0 if v in pair else gap > 0
    return {frozenset(label[v] for v in cell) for cell in data}


def trial(step):
    h = {k: 10*(v-int(k == "e"))+step*int(k == "e") for k, v in height.items()}
    assert min(h[label[p]] for p in P) > 0
    assert 2*sum(closed(h)) == 43440+2*step
    return cells(h)


minus, middle, plus = (trial(i) for i in (-1, 0, 1))
assert (len(minus), len(middle), len(plus)) == (22, 20, 22)
quads = {c for c in middle if len(c) != 3}
assert quads == {frozenset(("b", "e", "g2", "g3")), frozenset(("a", "d", "e", "h"))}
assert minus & plus == middle - quads
for quad in quads:
    for fan in (minus, plus):
        assert sum(c <= quad for c in fan) == 2
print("PASS: 15 adjacent pairs, 22/20/22 cones, two quadrilaterals, orders 43438/43440/43442")
