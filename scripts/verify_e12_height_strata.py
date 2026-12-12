#!/usr/bin/env python3
"""Height and tangent calculations on the smooth 21-coefficient E12 chart.

All arithmetic is exact. The coefficient of (wxyz)^k is computed by solving
for the multiplicities of the extra terms first, then those of x^7,y^3,z^2.
The height and differential criteria are proved in the manuscript.
"""
from functools import lru_cache
from math import gcd
from sympy import Poly, groebner, symbols
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import GF

x, y, z = symbols("x y z")
# Affine equation z^2-y^3-x^7+extra. Each pair gives (extra, leading digit).
# A vanishing final digit means all six tests vanish.
CASES = {
    2: [(x*y*z+z, 1), (x**3*z+x, 1), (y*z+y, 1), (x*z+x, 1),
        (x**3*y+z, 1), (z, 1)],
    3: [(x*y*z+z, 1), (x**4*y+y, 2), (y*z+x**5+z, 2), (x**2*y+x, 2),
        (x**3*y+y, 1), (y*z+z, 2), (y, 0)],
    5: [(x*y*z+z, 1), (x**3*z+z, 2), (x**3*y+z, 1), (y*z+x, 4),
        (x*z+y, 4), (y, 4), (z, 0)],
    7: [(x*y*z+z, 1), (x**4*y+z, 6), (x**2*z+y, 1), (x*y**2+y, 5),
        (z+x*y, 5), (x, 6)]
}


def weight(m):
    i, j, k = m
    return 42-6*i-14*j-21*k


PARAMS = [(i, j, k) for k in range(2) for j in range(3) for i in range(7)
          if weight((i, j, k)) > 0]
assert len(PARAMS) == 21


def solutions(total, weights):
    if total < 0:
        return
    if len(weights) == 1:
        n, r = divmod(total, weights[0])
        if not r:
            yield (n,)
        return
    a, b = weights[0], gcd(*weights[1:])
    g = gcd(a, b)
    if total % g:
        return
    step = b//g
    first = (total//g)*pow(a//g, -1, step) % step
    for n in range(first, total//a+1, step):
        for tail in solutions(total-n*a, weights[1:]):
            yield (n, *tail)


@lru_cache(None)
def factorials(p, q):
    # (valuation, prime-to-p part modulo q) for j!, not j! modulo q.
    values = [(0, 1)]
    v, a = 0, 1
    for j in range(1, q):
        while not j % p:
            j //= p
            v += 1
        a = a*j % q
        values.append((v, a))
    return values


def coefficient(p, s, extra, derivative=None):
    q = p**s
    k, table = q-1, factorials(p, q)
    # One distinguished occurrence for a derivative: k*(k-1)! = k!
    w = 0 if derivative is None else weight(derivative)
    targets = (k, k, k) if derivative is None else tuple(k-i for i in derivative)
    out = 0
    for counts in solutions(k-w, tuple(map(weight, extra))):
        residual = [t - sum(a*b for a, b in zip(row, counts))
                    for t, row in zip(targets, zip(*extra))]
        if any(r < 0 or r % d for r, d in zip(residual, (7, 3, 2))):
            continue
        a, b, c = (r//d for r, d in zip(residual, (7, 3, 2)))
        indices = (a, b, c, *counts)
        assert sum(indices) == k - int(derivative is not None)
        v = table[k][0] - sum(table[i][0] for i in indices)
        if v >= s:
            continue
        unit = (-1)**(k+a+b)*table[k][1]
        for i in indices:
            unit = unit*pow(table[i][1], -1, q) % q
        out += unit*p**v
    out %= q
    assert out % (q//p) == 0
    return out//(q//p)


def check():
    count = 0
    for p, cases in CASES.items():
        for h, (g, digit) in enumerate(cases, 1):
            poly = Poly(g, x, y, z)
            extra = poly.monoms()
            assert all(c == 1 for c in poly.coeffs()) and set(extra) <= set(PARAMS)
            f = z**2 - y**3 - x**7 + g
            jac = [f] + [f.diff(t) for t in (x, y, z)]
            assert list(groebner(jac, x, y, z, modulus=p)) == [1]
            values = [coefficient(p, s, extra) for s in range(1, min(h, 6)+1)]
            assert values[:-1] == [0]*(len(values)-1) and values[-1] == digit
            rows = [[coefficient(p, s, extra, u) for u in PARAMS] for s in range(1, h)]
            rank = DomainMatrix.from_list(rows, GF(p)).rank() if rows else 0
            print(f"p={p} g={g} h={h if digit else 'infinity'} digits={values} rank={rank}")
            if digit:
                assert rank == h-1
            else:
                sparse = [{u: v for u, v in zip(PARAMS, r) if v} for r in rows]
                expected = {
                    3: [{(2, 2, 0): 2}, {(1, 2, 0): 2}],
                    5: [{(4, 1, 0): 3}, {(3, 0, 0): 4, (3, 0, 1): 3}]
                }
                assert rank == 2 and sparse == expected[p] + [{}]*4
                print("active entries", sparse[:2])
            count += 1
    print(f"{count} smooth charts, heights and tangent ranks checked")


if __name__ == "__main__":
    check()
