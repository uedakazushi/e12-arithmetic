#!/usr/bin/env python3
"""Exact arithmetic certificate for the degree-42 E12 reflexive simplex.

Python standard library only; no floating point, triangulation library, or
external data. The mathematical input is the simplex of P(1,6,14,21).

Reference for MPCS and lcm(lambda): Ganatra--Hanlon--Hicks--Pomerleano--
Sheridan, arXiv:2312.01949v3, Definitions 1.7 and 1.10, Theorem C.

Sign convention: h is the ordinary convex homogeneous support function
max(ell_sigma), with h(p)=lambda_p>0. Thus psi=-h=min(-ell_sigma)
is the concave homogeneous function with psi(p)=-lambda_p. This is the
toric upper-convex convention used for psi in the cited paper: the smallest
upper-convex function majorizing the data -lambda. Negating the support
functions preserves every cone of linearity. The program verifies the
support inequalities in both equivalent signs.

This certifies a chamber with lcm(lambda)=6. It does not assert that 2 and 3
are unavoidable bad characteristics, nor a full integral-family HMS theorem.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def det(rows):
    return dot(rows[0], cross(rows[1], rows[2]))


def solve(rows, values):
    denominator = det(rows)
    assert denominator != 0
    return tuple(
        F(det(tuple(tuple(values[r] if c == col else rows[r][c]
                          for c in range(3)) for r in range(3))), denominator)
        for col in range(3)
    )


def matvec(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


A = (-6, -14, -21)
B, C, D = (1, 0, 0), (0, 1, 0), (0, 0, 1)
vertices = (A, B, C, D)
dual_vertices = ((-1, -1, -1), (6, -1, -1),
                 (-1, 2, -1), (-1, -1, 1))
self_duality = ((6, -1, -1), (-1, 2, -1), (-1, -1, 1))
assert det(self_duality) == 1
assert tuple(matvec(self_duality, v) for v in vertices) == dual_vertices
assert all(dot(w, v) >= -1 for w in dual_vertices for v in vertices)
assert all(sum(dot(w, v) == -1 for v in vertices) == 3
           for w in dual_vertices)

lattice_points = tuple(
    p for p in product(range(-6, 2), range(-14, 2), range(-21, 2))
    if all(dot(w, p) >= -1 for w in dual_vertices)
)
interior = tuple(p for p in lattice_points
                 if all(dot(w, p) > -1 for w in dual_vertices))
assert interior == ((0, 0, 0),)
P = tuple(p for p in lattice_points
          if sum(dot(w, p) == -1 for w in dual_vertices) >= 2)
facet_interior = tuple(p for p in lattice_points
                      if sum(dot(w, p) == -1 for w in dual_vertices) == 1)
assert (len(lattice_points), len(P), len(facet_interior)) == (24, 13, 10)

# Heights at the four vertices are 1. The three nonprimitive edges have
# lengths 7, 3, 2. All other edges are primitive.
heights = {v: F(1) for v in vertices}
edge_data = ((B, 7, F(1, 10)),
             (C, 3, F(1, 1000)),
             (D, 2, F(1, 1000000)))
for end, denominator, scale in edge_data:
    for i in range(1, denominator):
        t = F(i, denominator)
        p = tuple(F(a) + t * (b - a) for a, b in zip(A, end))
        assert all(x.denominator == 1 for x in p)
        p = tuple(int(x) for x in p)
        heights[p] = 1 - scale * t * (1 - t)
assert set(heights) == set(P)
assert min(heights.values()) > 0

# Enumerate supporting linear functions directly. Each accepted triangle
# lies in one old facet; strict inequalities at all other rays ensure that
# its cone is a maximal domain of linearity of the support function.
triangles = []
support_functions = []
margins = []
for triangle in combinations(P, 3):
    if det(triangle) == 0:
        continue
    old_facets = [w for w in dual_vertices
                  if all(dot(w, p) == -1 for p in triangle)]
    if not old_facets:
        continue
    ell = solve(triangle, [heights[p] for p in triangle])
    residuals = [heights[p] - dot(ell, p) for p in P if p not in triangle]
    if min(residuals) <= 0:
        continue
    assert all(-dot(ell, p) > -heights[p] for p in P if p not in triangle)
    triangles.append(triangle)
    support_functions.append(ell)
    margins.extend(residuals)

assert len(triangles) == 22
assert set(p for t in triangles for p in t) == set(P)
volumes = [abs(det(t)) for t in triangles]
assert Counter(volumes) == {1: 8, 2: 8, 3: 6}
assert sum(volumes) == 42
for w in dual_vertices:
    old_triangle = tuple(v for v in vertices if dot(w, v) == -1)
    new_triangles = [t for t in triangles if all(dot(w, p) == -1 for p in t)]
    assert sum(abs(det(t)) for t in new_triangles) == abs(det(old_triangle))

# MPCS only requires smoothness on the boundary of old maximal cones.
# New cones within an old maximal-cone interior need not be smooth.
# For each old edge, verify every subdivided two-dimensional cone is
# saturated (gcd of its 2x2 minors equals 1).
for v, w in combinations(vertices, 2):
    length = gcd(*sub(w, v))
    chain = [tuple(v[j] + i * (w[j] - v[j]) // length for j in range(3))
             for i in range(length + 1)]
    assert all(p in P for p in chain)
    for p, q in zip(chain, chain[1:]):
        assert gcd(*cross(p, q)) == 1
        assert any(p in t and q in t for t in triangles)
assert all(gcd(*p) == 1 for p in P)

print("Self-duality matrix determinant: 1")
print("Reflexive simplex: 24 lattice points; unique interior point (0,0,0)")
print("Boundary nonfacet points P: 13; facet-interior points: 10")
print("Toric parameter quotient rank: 13 - 3 = 10")
print("Positive rational heights: verified")
print("Regular maximal cones: 22; total normalized volume: 42")
print("Normalized volume distribution:", dict(sorted(Counter(volumes).items())))
print("Minimum strict support margin:", min(margins))
print("Support sign: h=max(ell); psi=-h=min(-ell), psi(p)=-lambda_p")
print("MPCS boundary smoothness: verified by primitive minors")
print("lcm(lambda):", lcm(*volumes))
print("Theorem C characteristic criterion in this chamber: char(k) != 2, 3")
