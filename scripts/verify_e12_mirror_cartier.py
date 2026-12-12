#!/usr/bin/env python3
"""Exact checks of the Cartier congruence and each mirror factor.

Standard library only.  Block checks enumerate monomials after r_p=t,
r_q=t*z_q in the chosen block. No numerical or modular exponentiation.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import comb, factorial as fac, prod


def check_cartier():
    # F=1-t(x^{-1}+2+3x)+t^2(2x^{-1}-x) in [-1,1].
    # A[n][v] = [t^n x^v] (1/F), B[n][v] = [t^n x^v] omega.
    A, B, bound = [{0: 1}], [{0: 1}], 55
    for n in range(1, bound + 1):
        c = defaultdict(int)
        for j, row in enumerate(((-1, -2, -3), (2, 0, -1)), 1):
            if n >= j:
                for v, a in A[n-j].items():
                    for k, b in enumerate(row, -1):
                        c[v+k] -= a*b
        A.append(c)
        d = c.copy()
        for j in range(1, n+1):
            for v, a in B[n-j].items():
                d[v] -= A[j].get(0, 0)*a
        assert not d[0]
        B.append(d)
    for p in (2, 3, 5, 7, 11, 13):
        for n in range(bound+1):
            for v in range(1, n//p + 1):
                q = 1
                while v % (p*q) == 0:
                    q *= p
                for w in (v, -v):
                    rhs = 0 if n % p else B[n//p].get(w, 0)
                    assert (B[n].get(p*w, 0)-rhs) % (p*q) == 0
    print("Cartier congruences through degree", bound)


def sub(u, v):
    return tuple(i-j for i, j in zip(u, v))


def block_test(name, blocks, bound):
    # Blocks are lists of exponent vectors.
    V = sum(blocks, [])
    groups, offset = [], 0
    for block in blocks:
        groups.append(range(offset, offset + len(block)))
        offset += len(block)
    H = [Q()]
    for n in range(1, bound+1):
        H.append(H[-1] + Q(1, n))
    r = len(V)
    zero = (0,)*r
    counts = [0, 0, 0]
    negative_naive = []
    for p in range(r):
        g = next(g for g in groups if p in g)
        tau, numerator = {}, {}
        columns = [tuple(x-y for x, y in zip(v, V[p])) if j in g and j != p
                   else v for j, v in enumerate(V)]
        for degree in range(bound+1):
            for word in combinations_with_replacement(range(r), degree):
                if any(sum(axis[j] for j in word) for axis in zip(*columns)):
                    continue
                u = [word.count(j) for j in range(r)]
                y = tuple(u)
                n = u[p]
                u[p] -= sum(u[q] for q in g if q != p)
                s = n-u[p]
                c = Q(prod(fac(sum(u[q] for q in a)) for a in groups),
                      prod(fac(u[q]) for q in range(r) if q != p))
                if u[p] >= 0:
                    tau[y] = c/fac(u[p])
                    numerator[y] = tau[y]*(H[n]-H[u[p]])
                else:
                    counts[0] += 1
                    numerator[y] = c*(-1)**(-u[p]-1)*fac(-u[p]-1)
                # Independently expand h^n log(h) by multiplying finite sums.
                direct = sum(Q((-1)**(j+1)*comb(n, s-j), j) for j in range(1, s+1))
                assert numerator[y] == c*direct*fac(s)/fac(n)
        # All exponents in the computed support monoid up to degree bound
        # were included, including those with zero logarithm coefficient.
        L, E = {zero: Q()}, {zero: Q(1)}
        naive, EN = L.copy(), E.copy()
        for y in sorted(numerator, key=sum):
            if y == zero:
                continue
            L[y] = numerator[y] - sum(a*L.get(sub(y, z), 0)
                                      for z, a in tau.items() if z != zero)
            E[y] = sum(sum(z)*a*E.get(sub(y, z), 0) for z, a in L.items())/sum(y)
            assert E[y].denominator == 1, (name, p, y, E[y])
            if y in tau:
                naive[y] = numerator[y] - sum(a*naive.get(sub(y, z), 0)
                                              for z, a in tau.items() if z != zero)
                EN[y] = sum(sum(z)*a*EN.get(sub(y, z), 0)
                            for z, a in naive.items())/sum(y)
                assert EN[y].denominator == 1
                if naive[y] < 0:
                    negative_naive.append((p, y, naive[y]))
            counts[1] += L[y].denominator != 1
            counts[2] += E[y] != 0
    # In the first three examples linear forms from the signed coordinate
    # basis have support 1 and meet just one positive block. This is the
    # disjoint-cones condition used in the nef-partition proof.
    if name != "counterexample":
        assert not negative_naive
    if name == "counterexample":
        # r1*r2*r3*r4*r5^2 in coordinates adapted to p=e4 (zero-based index 5)
        assert (5, (1, 1, 1, 1, 2, 2, 0), -2) in negative_naive
        print("negative log coefficient", -2)
    print(name, "components", r, "degree", bound, "negative/fractional-log/nonzero", *counts)


if __name__ == "__main__":
    check_cartier()
    # Fano: all Minkowski sums below lie in [-1,1]^d with 0 in the interior,
    # except E12 (reflexive) and the last (see analytic inequalities).
    block_test("duplicates", [[(1,), (1,), (-1,), (-1,)]], 18)
    block_test("two blocks", [[(1, 0), (1, 1), (0, 1)],
                              [(-1, -1), (-1, 0), (0, -1)]], 12)
    block_test("three blocks", [[(1, 0), (1, 1), (0, 1)],
                                [(-1, 0)], [(0, -1)]], 14)
    block_test("E12", [[(j-1, -1, -1) for j in range(8)]
                       + [(-1, j-1, -1) for j in range(1, 4)]
                       + [(-1, -1, j-1) for j in range(1, 3)]], 8)
    block_test("counterexample", [[(1, 0, 0, 0), (0, 1, 0, 0)],
                                  [(0, 0, 1, 0), (1, 1, -1, 0)],
                                  [(-1, -1, 0, 0), (0, 0, 0, 1), (0, 0, 0, -1)]], 14)
