"""Integer exterior algebra test of flat lift and prescribed edges, u=1.

Keep parity, work with constant coefficients and four commuting derivations
acting trivially. Noncommuting chain lifts have nonzero curvature.
"""

from itertools import product
from random import Random

from sympy import SparseMatrix, eye, kronecker_product

directions = 4
size = 1 << directions
rank = 5
one = eye(size * rank).as_mutable()
parities = (0, 0, 1, 0, 1)
rng = Random(812)


def tensor(left, right):
    return SparseMatrix(kronecker_product(left, right))


def unit(i, j):
    return SparseMatrix(rank, rank, {(i, j): 1})


def exterior(i):
    entries = {}
    for x in range(size):
        if x & (1 << i):
            continue
        sign = (-1) ** ((x & ((1 << i)-1)).bit_count())
        entries[x | (1 << i), x] = sign
    return SparseMatrix(size, size, entries)


def degree01(m):
    return SparseMatrix(size * rank, size * rank,
                        {(i, j): v for (i, j), v in m.todok().items()
                         if (i//rank).bit_count() - (j//rank).bit_count() <= 1})


signs = SparseMatrix(size, size, {(i, i): (-1) ** i.bit_count() for i in range(size)})
d = tensor(signs, unit(1, 2) + unit(3, 4))
h = d.T
e = tensor(eye(size), unit(0, 0))
a, b = d*h, h*d
assert a+b+e == one


def model():
    coeff = []
    for i in range(directions):
        m = SparseMatrix(rank, rank,
                         {(r, c): rng.randint(-3, 3)
                          for r, c in product(range(rank), repeat=2)
                          if parities[r] != parities[c]})
        coeff.append(tensor(exterior(i)*signs, m))
    primitive = sum(coeff, 0*d)
    t = primitive*d - d*primitive
    assert t*t != 0*d and d*t+t*d == 0*d
    s = e*t*e + a*t*a + b*t*b
    q = t-s
    ell = h*q-e*q*h
    g = one+ell
    inv = sum(((-ell)**j for j in range(directions+1)), 0*d)
    assert g*inv == one
    flat = inv*(d+s-h*s*s)*g
    hh = inv*h*g
    assert degree01(flat) == d+t
    assert flat*flat == 0*d
    assert flat*hh + hh*flat == one-inv*e*g
    return primitive, flat, hh, inv, g


models = [model() for _ in range(3)]


def edge(i, j):
    mi, di, hi, _, gi = models[i]
    mj, dj, hj, ij, gj = models[j]
    v = one-mi+mj
    f = ij*e*gi
    z = hj*v + ij*e*gj*v*hi
    u = f+dj*z+z*di
    assert degree01(u) == v
    assert dj*u == u*di
    assert (i != j or u == one)
    return u, f, z


edges = {(i, j): edge(i, j) for i, j in product(range(3), repeat=2)}
for i, j, k in product(range(3), repeat=3):
    v, _, x = edges[i, j]
    w, f, y = edges[j, k]
    u, _, z = edges[i, k]
    triangle = f*x + y*v - z
    assert models[k][1]*triangle+triangle*models[i][1] == w*v-u
    assert i != j and j != k or triangle == 0*d
print("four directions, 3 flat lifts, 9 edges, 27 triangles verified")
