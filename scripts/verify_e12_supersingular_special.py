#!/usr/bin/env python3
"""Finite checks of the linear sections of supersingular local equations.

Use rational Witt frames. A coordinate hyperplane with nonzero normal
restricts Q to odd rank (anisotropic normal) or adds a radical direction
(isotropic normal). Two independent normals can leave split even rank.
Check the claimed redundancy of the next equation by exact row reduction.
"""
from itertools import product
from math import prod


def gram(p, w, e):
    # w hyperbolic pairs, then an anisotropic summand of dimension e.
    g = [(i, i ^ 1, 1) for i in range(2*w)]
    if e:
        g.append((2*w, 2*w, 2))
    if e == 2:
        squares = {x*x % p for x in range(p)}
        d = next(j for j in range(1, p) if j not in squares)
        g.append((2*w+1, 2*w+1, -2*d))
    return g


def exponents(n, degree):
    if n == 1:
        yield (degree,)
    else:
        for a in range(degree+1):
            for tail in exponents(n-1, degree-a):
                yield (a,) + tail


def check_next(p, w, e):
    # Is B(X,F^(w+e) X) in the ideal of the preceding w+e equations?
    n, g = 2*w+e, gram(p, w, e)
    pivots = {}
    for j in range(w+e+1):
        for m in exponents(n, p**(w+e) - p**j):
            row = {}
            for a, b, coeff in g:
                t = list(m)
                t[a] += 1
                t[b] += p**j
                t = tuple(t)
                row[t] = (row.get(t, 0)+coeff) % p
            while row:
                i = max(row)
                if i not in pivots:
                    assert j < w+e, "the next equation is independent"
                    u = pow(row[i], -1, p)
                    pivots[i] = {t: u*c % p for t, c in row.items()}
                    break
                u = row[i]
                for t, c in pivots[i].items():
                    v = (row.get(t, 0)-u*c) % p
                    if v:
                        row[t] = v
                    else:
                        row.pop(t, None)
    return len(pivots)


def count_components(p, w, e):
    # Count maximal rational totally isotropic spaces for w <= 2.
    n, g = 2*w+e, gram(p, w, e)

    def pair(x, y):
        return sum(c*x[i]*y[j] for i, j, c in g) % p

    points = []
    for i in range(n):
        for tail in product(range(p), repeat=n-i-1):
            x = (0,)*i + (1,) + tail
            if pair(x, x) == 0:
                points.append(x)
    pairs = sum(pair(x, y) == 0 for x in points for y in points if x != y)
    if w == 0:
        assert not points
        return 1
    if w == 1:
        assert not pairs
        return len(points)
    assert w == 2 and pairs % (p*(p+1)) == 0
    return pairs//(p*(p+1))


if __name__ == "__main__":
    # p=7, sigma=5 and p=3,5, sigma=3, plus rank-four cases.
    for p, w, e in [(7, 0, 1), (3, 1, 1), (3, 0, 2), (3, 2, 0),
                    (3, 2, 1), (3, 1, 2), (5, 2, 1), (5, 1, 2)]:
        count = count_components(p, w, e)
        length = prod(1+p**j for j in range(e))
        degree = prod(1+p**j for j in range(w+e))
        assert count*length == degree
        print(f"p={p} w={w} e={e} components={count} length={length} degree={degree}")
        if w+e <= 2:
            rank = check_next(p, w, e)
            print(f"  next equation redundant in degree {p**(w+e)+1}, rank={rank}")

    # At the generic point of a component the quotient W^perp/W is an
    # anisotropic plane. Use coordinates over F_p for
    #   A = F_p[x,y]/(x^2-d*y^2, x^(p+1)-d*y^(p+1)).
    # As d is nonsquare, x^(p+1)=-d*y^(p+1) after the first relation.
    # A has basis x^a y^j for a in {0,1}, 0<=j<=p.
    for p in (3, 5, 7):
        d = next(i for i in range(1, p) if pow(i, (p-1)//2, p) != 1)
        assert (pow(d, (p+1)//2, p)+d) % p == 0
        lines = [(1, j) for j in range(p)] + [(0, 1)]
        for h in range(3):
            choices = [()] if h == 0 else [(v,) for v in lines]
            if h == 2:
                choices = [(v, w) for v in lines for w in lines if v != w]
            for normals in choices:
                pivots = {}
                for a, b in normals:
                    for i, j in product(range(2), range(p+1)):
                        # Multiply a*x + b*y by each basis monomial.
                        row = [0]*(2*(p+1))
                        if j < p:
                            row[2*(j+1)+i] = b
                        if j+2*i <= p:
                            row[2*(j+2*i)+1-i] = a*(d if i else 1)
                        for col, coeff in enumerate(row):
                            if coeff % p == 0:
                                continue
                            if col not in pivots:
                                pivots[col] = [t*pow(coeff,-1,p) % p for t in row]
                                break
                            row[:] = [(x-coeff*y) % p for x,y in zip(row,pivots[col])]
                assert len(pivots) == 2*(p+1) - [2*(p+1), 2, 1][h]
            print(f"p={p} rank={h} transverse lengths checked on {len(choices)} choices")
