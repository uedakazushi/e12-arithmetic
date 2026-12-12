#!/usr/bin/env python3
"""Fitting lengths of the Artin strata and their linear NL sections.

Compute dim F_p[x_1,...,x_m]/(sum x_i^2, x_i^p) by adding one square
at a time. A final independent sparse rank check uses all monomials.
"""
from functools import lru_cache
from itertools import product
from math import comb, prod


def rank(columns, p):
    pivots = {}
    for v in columns:
        while v:
            i = max(v)
            a = v[i]
            if i not in pivots:
                u = pow(a, -1, p)
                pivots[i] = {j: u*b % p for j, b in v.items()}
                break
            for j, b in pivots[i].items():
                c = (v.get(j, 0)-a*b) % p
                if c:
                    v[j] = c
                else:
                    v.pop(j, None)
    return len(pivots)


@lru_cache(None)
def pair(p, a, b):
    # Jordan blocks of multiplication by x+y mod (x^a,y^b).
    def columns(k):
        for i, j in product(range(a), range(b)):
            yield {(i+t, j+k-t): comb(k, t) % p for t in range(k+1)
                   if i+t < a and j+k-t < b}
    r = [rank(columns(k), p) for k in range(p)] + [0, 0]
    return [r[i-1] - 2*r[i] + r[i+1] for i in range(1, p+1)]


def lengths(p, n):
    blocks = [1] + [0]*(p-1)
    out = [1]
    # Squaring generator x acts by x^2, separately on even and odd powers.
    for m in range(1, n+1):
        new = [0]*p
        for i, count in enumerate(blocks, start=1):
            for j in [(p+1)//2, (p-1)//2]:
                for a, b in enumerate(pair(p, i, j)):
                    new[a] += count*b
        blocks = new
        assert sum(i*b for i, b in enumerate(blocks, 1)) == p**m
        out.append(sum(blocks))
    return out


def direct(p, m):
    def columns():
        for term in product(range(p), repeat=m):
            yield {term[:i]+(x+2,)+term[i+1:]: 1
                   for i, x in enumerate(term) if x+2 < p}
    return p**m-rank(columns(), p)


def gaussian(p, n, j):
    return prod(p**(n-i)-1 for i in range(j))//prod(p**(j-i)-1 for i in range(j))


def strata(p, delta, w, e):
    length = lengths(p, 2*w+e)
    for a in range(delta+w+1):
        branches = mult = 0
        for b in range(max(0, a-w), min(a, delta)+1):
            q = a-b
            count = (gaussian(p, delta, b)*p**(q*(delta-b))*gaussian(p, w, q)
                     * prod(1+p**(w+e-1-i) for i in range(q)))
            branches += count
            mult += count*p**(delta-b)*length[2*(w-q)+e]
        yield (branches, mult)


if __name__ == "__main__":
    for p in (3, 5, 7):
        ell = lengths(p, 10)
        assert ell[:3] == [1, 2, 2*p-1]
        assert ell[4] == p*(4*p*p-1)//3
        for m, value in enumerate(ell):
            if p**m <= 5000:
                assert value == direct(p, m)
        print(f"p={p} lengths={ell}")
    for p in (3, 5):
        print(f"p={p}, s=3, all:", list(strata(p, 0, 2, 2)))
        print(f"p={p}, s=3, isotropic normal:", list(strata(p, 1, 1, 2)))
    assert list(strata(7, 0, 0, 2)) == [(1, 13)]
