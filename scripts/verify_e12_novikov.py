#!/usr/bin/env python3
"""Finite checks for the integral E12 Novikov ray (standard library only).

Run alongside verify_e12_triangulation.py.  The checks concern the B-side
Newton data and logarithmic degrees, not generation or Fukaya theory.
"""
from fractions import Fraction as F
from itertools import combinations, product

from verify_e12_triangulation import (
    P, det, dot, matvec, self_duality, solve, triangles,
)


def exponent(p):
    """Exponents of x,y,z in the w=1 chart."""
    return tuple(1 + v for v in matvec(self_duality, p))


names = {(0, 0, 2): "a", (0, 3, 0): "b", (7, 0, 0): "c",
         (0, 1, 0): "d", (0, 2, 0): "e", (0, 0, 1): "h",
         (1, 1, 1): "xyz"}
names.update({(j, 0, 0): f"g{j}" for j in range(7)})
height = dict(a=11, b=7, c=11, g0=8, g1=2, g2=1, g3=1, g4=2,
              g5=4, g6=7, d=6, e=6, h=9, xyz=0)
origin = (0, 0, 0)
label = {p: names[exponent(p)] for p in (*P, origin)}
assert len(label) == len(names) and set(label.values()) == set(height)
assert label[origin] == "xyz" and all(height[label[p]] > 0 for p in P)

# The old triangulation covers the polytope. Strict margins for every old
# maximal simplex show that the new integral heights give that same chamber.
gaps = []
kernels = {2: set(), 3: set()}
dependent = {2: set(), 3: set()}
for triangle in triangles:
    ell = solve(triangle, [height[label[p]] for p in triangle])
    gaps.extend(height[label[p]] - dot(ell, p) for p in P if p not in triangle)
    simplex = (*triangle, origin)
    columns = [(1, *exponent(p)) for p in simplex]
    assert abs(det(triangle)) in (1, 2, 3)
    for prime in kernels:
        relations = []
        for c in product(range(prime), repeat=4):
            if any(c) and all(dot(c, row) % prime == 0 for row in zip(*columns)):
                relations.append(frozenset(label[p] for p, n in zip(simplex, c) if n))
        # Nullity at most one, so extension of the residue field gives
        # no additional supports. Every term attaining the minimum has
        # nonzero reduction after division by a minimum term.
        assert len(relations) == (prime - 1 if det(triangle) % prime == 0 else 0)
        if relations:
            assert len(set(relations)) == 1
            support = relations[0]
            kernels[prime].add(tuple(sorted(support)))
            for size in range(1, 5):
                for face in combinations(simplex, size):
                    subset = tuple(sorted(label[p] for p in face))
                    if support.issubset(subset):
                        dependent[prime].add(subset)
assert min(gaps) == F(1, 3)
assert kernels[2] == {("a", "g2"), ("a", "g4"), ("a", "g6"), ("a", "e")}
assert kernels[3] == {("b", "g3"), ("b", "g6"), ("b", "g1", "g2"),
                      ("b", "g4", "g5")}
print("Integral ray: same 22 simplices, minimum strict support margin", min(gaps))
for p in kernels:
    print(f"Characteristic {p}: {len(dependent[p])} dependent faces,",
          "possible exact minimum supports", sorted(kernels[p]))

# Check the argument using old facets, including their primitive normals.
normals = ((-1, 0, 0), (0, -1, 0), (0, 0, -1), (6, 14, 21))
for triangle in triangles:
    assert sum(all(dot(n, matvec(self_duality, p)) == 1 for p in triangle)
               for n in normals) == 1
assert all(dot(n, matvec(self_duality, p)) <= 1 for p in P for n in normals)
for supports in kernels.values():
    for support in supports:
        assert sum(all(dot(n, matvec(self_duality, p)) == 1
                       for p in P if label[p] in support) for n in normals) == 1

# Columns of the ten-parameter chart. Increasing N adds positive height.
N = 20000
tail = [f"g{j}" for j in range(7)] + ["d", "e", "h"]
columns = [height]
for change in [{"g0": -170, "g1": -143}] + [{k: 1} for k in tail[2:]]:
    col = {k: N * v + change.get(k, 0) for k, v in height.items()}
    assert all(col[label[p]] > 0 for p in P)
    for triangle in triangles:
        ell = solve(triangle, [col[label[p]] for p in triangle])
        assert all(col[label[p]] > dot(ell, p) for p in P if p not in triangle)
    columns.append(col)


def closed(col):
    a, b, c = (col[k] for k in "abc")
    shift = 3*a + 2*b + c
    kappa = 21*a + 14*b + 6*c
    return [kappa - j*shift + col[f"g{j}"] for j in range(7)] + [
        14*a+9*b+4*c+col["d"], 7*a+4*b+2*c+col["e"], 10*a+7*b+3*c+col["h"]]


v = closed(height)
assert v == [403, 339, 280, 222, 165, 109, 54, 267, 133, 201]
reduced = [[u - N*w for u, w in zip(closed(col), v)] for col in columns[1:]]
assert reduced[0] == [-170, -143] + [0]*8
assert reduced[1:] == [[int(i == j) for i in range(10)] for j in range(2, 10)]
assert v[0]*reduced[0][1] - v[1]*reduced[0][0] == 1
print("Ten logarithmic directions, determinant +1; N >= 20000 in the MPCS cone")
