#!/usr/bin/env python3
"""Finite checks for Moore products, conormal rank and the jet certificate.

These are exact linear-algebra checks, not computations of a Fukaya category.
All polynomials are represented by exponent tuples over F_p. No packages.
"""
from itertools import permutations, product
from math import comb


def moore_product(p, d):
    """Check the projective product as a polynomial, not on F_p points."""
    one = (0,)*d
    result = {one: 1}
    for i in range(d):
        for suffix in product(range(p), repeat=d-i-1):
            row = (0,)*i + (1,) + suffix
            out = {}
            for m, a in result.items():
                for j, b in enumerate(row):
                    if b:
                        n = m[:j]+(m[j]+1,)+m[j+1:]
                        out[n] = (out.get(n, 0) + a*b) % p
            result = {k: a for k, a in out.items() if a}
    identity = tuple(p**j for j in range(d))
    scale = result[identity]
    assert scale
    det = {}
    for perm in permutations(range(d)):
        inv = sum(perm[i] > perm[j] for i in range(d) for j in range(i+1, d))
        det[tuple(p**j for j in perm)] = (-1)**inv * scale % p
    assert result == det


def conormal_rank(p, s):
    # u_i = X^i in F_p(X), i=0,...,2s-1. A nonzero minor after
    # specialization in F_p[X] certifies that this rank is attained.
    d = min(6, 2*s)
    det = {}
    for perm in permutations(range(d)):
        inv = sum(perm[i] > perm[j] for i in range(d) for j in range(i+1, d))
        deg = sum(i*p**perm[i] for i in range(d))
        det[deg] = (det.get(deg, 0) + (-1)**inv) % p
    assert any(det.values())
    b = max(0, 6-2*s)
    r = 6-s
    assert b <= r-1
    for a in range(b, r):
        assert 12-(2*r-a) == 2*s+a >= 6
    return d


def length(p, s, q):
    # Cumulative Hilbert series of the homogeneous model.
    n = 11-s
    data = [comb(n+i, i) for i in range(q+1)]
    for j in range(7-s):
        deg = p**j+1
        for i in range(q, deg-1, -1):
            data[i] -= data[i-deg]
    return data[q]


def direct_transverse_length(p, q):
    # At s=5 a monomial basis is 1,x,...,x^(p+1),y,...,y^p,
    # times all monomials in the four free variables.
    degs = [0]+list(range(1, p+2))+list(range(1, p+1))
    return sum(comb(4+q-i, 4) for i in degs if i <= q)


if __name__ == "__main__":
    for p in (3, 5, 7):
        for d in range(1, 5 if p == 3 else 4):
            moore_product(p, d)
        ranks = [conormal_rank(p, s) for s in range(1, 6)]
        assert ranks == [2, 4, 6, 6, 6]
        for q in range(2*p+3):
            assert length(p, 5, q) == direct_transverse_length(p, q)
        print("p=%d conormal=%s q=8 lengths=%s" %
              (p, ranks, [length(p, s, 8) for s in range(1, 6)]))
