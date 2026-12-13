"""Finite arithmetic for eq:ams-pants-shift and the cap boundary term.

This checks gradings, not existence or orientation of Floer moduli spaces.
"""
from fractions import Fraction
from itertools import permutations, product

Q = (1, 6, 14, 21)
N = sum(Q)
basis = tuple(product(range(2), repeat=4))
one = (1,) * 4
zero = (0,) * 4


def add(v, w):
    return tuple(i + j for i, j in zip(v, w))


def shift(j, v, d):
    weight = sum(x * y for x, y in zip(Q, v))
    m, jp = divmod(j + weight, N)
    return jp, d + 2 * sum(v) - 2 * m, m


def arrow(j, v):
    return shift(j, v, -sum(v))


def check_cover():
    assert N == 42
    pairs = paths = 0
    for j in range(N):
        graded = set()
        by_endpoint = {}
        for v in basis:
            k, n, m = arrow(j, v)
            assert (k, n) not in graded
            graded.add((k, n))
            by_endpoint.setdefault(k, []).append(v)
            assert shift(j, add(v, one), -sum(v)-6) == (k, n, m+1)
            assert (n-sum(v)) % 2 == 0
            dual = tuple(1-x for x in v)
            i, nd, md = arrow(k, dual)
            assert i == j and n+nd == 2 and m+md == 1
            for w in basis:
                l, nw, mw = arrow(k, w)
                assert arrow(j, add(v, w)) == (l, n+nw, m+mw)
                pairs += 1
        assert len(by_endpoint) == 14
        assert by_endpoint[j] == [zero, one]
        assert by_endpoint[(j+21) % N] == [(0, 0, 0, 1), (1, 1, 1, 0)]
        assert all(len(items) == 1 for k, items in by_endpoint.items()
                   if k not in (j, (j+21) % N))
        # On all subpaths on distinct letters: F^2 and mu^3 lower
        # the total degree by 1, F^3 lowers it by 2.
        for v in basis:
            i, total, _ = arrow(j, v)
            if sum(v) in (2, 3):
                assert (i, total-1) not in graded
            if sum(v) == 3:
                assert ((i, total-2) in graded) == (v == (1, 1, 1, 0))
        for perm in permutations(range(4)):
            k, degree, wrap = j, 0, 0
            for p in perm:
                v = tuple(int(i == p) for i in range(4))
                k, n, m = arrow(k, v)
                degree += n
                wrap += m
            assert k == j and degree == 2 and wrap == 1
            # Degree 2-4 of mu^4 gives a degree-zero output.
            assert shift(j, one, -4-2) == (j, 0, 1)
            paths += 1
    print(f"{N} starts, {pairs} composable pairs, {paths} ordered paths: OK")


def check_cutoff():
    # On [0,1], chi=(1-s)^a decreases from one to zero;
    # H=-s^b.  Test -int chi H' = H(0)+int chi' H.
    from math import comb
    for a in range(1, 9):
        coeff = [(-1)**i * comb(a, i) for i in range(a+1)]
        for b in range(9):
            lhs = sum(Fraction(c*b, i+b) for i, c in enumerate(coeff) if i+b)
            integral = sum(Fraction(-i*c, i+b) for i, c in enumerate(coeff) if i)
            assert lhs == -int(b == 0) + integral
            assert integral > 0
            assert lhs != -int(b == 0) - integral
    print("negative end: 72 integration-by-parts tests OK")


if __name__ == "__main__":
    check_cover()
    check_cutoff()
