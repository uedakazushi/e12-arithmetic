#!/usr/bin/env python3
"""Checks on the homogeneous supersingular local models, over prime fields.

Use r-1 hyperbolic pairs followed by x^2 - d*y^2 with d nonsquare.
Check Hilbert functions by row reduction of the actual defining equations.
Independently count maximal rational isotropic spaces in dimensions 2,4,6.
No external packages. These are checks of the models, not their K3 origin.
"""
from itertools import product


def nonsquare(p):
    squares = {i*i % p for i in range(p)}
    return next(i for i in range(2, p) if i not in squares)


def equations(p, r):
    """Sparse equations B(X,F^j X), including twice Q at j=0."""
    n = 2*r
    gram = [(i, i ^ 1, 1) for i in range(n-2)]
    gram += [(n-2, n-2, 2), (n-1, n-1, -2*nonsquare(p))]
    for j in range(r+1):
        polynomial = {}
        for a, b, c in gram:
            exp = [0]*n
            exp[a] += 1
            exp[b] += p**j
            key = tuple(exp)
            polynomial[key] = (polynomial.get(key, 0) + c) % p
        yield 1+p**j, polynomial


def monomials(n, degree):
    if n == 1:
        yield (degree,)
    else:
        for a in range(degree+1):
            for tail in monomials(n-1, degree-a):
                yield (a,) + tail


def hilbert(p, r, degree):
    """Subtract the rank of degree-matched monomial multiples."""
    n = 2*r
    columns = {e: i for i, e in enumerate(monomials(n, degree))}
    pivots = {}
    for d, f in equations(p, r):
        if d > degree:
            continue
        for m in monomials(n, degree-d):
            row = {columns[tuple(a+b for a, b in zip(e, m))]: c
                   for e, c in f.items()}
            while row:
                i = max(row)
                if i not in pivots:
                    u = pow(row[i], -1, p)
                    pivots[i] = {j: u*c % p for j, c in row.items()}
                    break
                u = row[i]
                for j, c in pivots[i].items():
                    t = (row.get(j, 0) - u*c) % p
                    if t:
                        row[j] = t
                    else:
                        row.pop(j, None)
    return len(columns) - len(pivots)


def expected_hilbert(p, r, last):
    # Series of the predicted complete intersection in 2r variables.
    a = [1] + [0]*last
    for _ in range(2*r):
        for i in range(1, last+1):
            a[i] += a[i-1]
    for j in range(r+1):
        d = 1+p**j
        for i in range(last, d-1, -1):
            a[i] -= a[i-d]
    return a


def planes(p, r):
    """Count projective isotropic points and projective lines through each."""
    n = 2*r
    d = nonsquare(p)

    def pair(x, y):
        return (sum(x[i]*y[i ^ 1] for i in range(n-2))
                + 2*x[-2]*y[-2] - 2*d*x[-1]*y[-1]) % p

    points = []
    for i in range(n):
        for suffix in product(range(p), repeat=n-1-i):
            x = (0,)*i + (1,) + suffix
            if pair(x, x) == 0:
                points.append(x)
    if r == 1:
        assert not points
        return 0, 1  # The unique zero space.
    counts = [0]*len(points)
    for i, x in enumerate(points):
        for j in range(i):
            if pair(x, points[j]) == 0:
                counts[i] += 1
                counts[j] += 1
    if r == 2:
        assert counts == [0]*len(points)
        return len(points), len(points)
    assert r == 3 and set(counts) == {p*(p*p+1)}
    # Each line contains (p+1)*p ordered pairs of distinct points.
    return len(points), sum(counts)//(p*(p+1))


if __name__ == "__main__":
    for p, r in [(7, 1), (3, 2), (3, 3), (5, 3)]:
        points, components = planes(p, r)
        degree = 2
        for j in range(1, r+1):
            degree *= 1+p**j
        assert degree == 2*(p+1)*components
        print(f"p={p}, r={r}: points={points}, components={components}, degree={degree}")
        if r <= 2:
            last = sum(p**j for j in range(r+1)) + 2
            h = [hilbert(p, r, i) for i in range(last+1)]
            assert h == expected_hilbert(p, r, last)
            if r == 1:
                assert sum(h) == degree and h[-1] == 0
            else:
                assert h[-2:] == [degree, degree]
            print("  Hilbert function:", h)
