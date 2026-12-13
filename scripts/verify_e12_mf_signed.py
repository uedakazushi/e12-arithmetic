#!/usr/bin/env python3
"""Unnormalised Cech obstructions and height jets for six marked MF pairs.

Uses only the standard library and the finite-field routines/data from
verify_e12_section_modules.py and verify_e12_mf_jets.py. This calculation
expands the integral of the relative differential, not the MF recursion.
"""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, prod

from verify_e12_mf_jets import LABELS, PAIRS
from verify_e12_section_modules import (
    add, cube, minus, mul, neg, plus, power, section, sub, times
)

# The corresponding variables are P3 P4 P5 Q1 Q2 Q3 Q4 R0 R1 R2.
GENS = [(3, 0), (4, 0), (5, 0), (1, 1), (2, 1),
        (3, 1), (4, 1), (0, 2), (1, 2), (2, 2)]
JETS = [idx for length in (1, 2, 3)
        for idx in combinations_with_replacement(range(10), length)]


def height(idx, j):
    """[idx] B_(3^j) / 3^(j-1), computed over Z before reducing."""
    n = 3**j - 1
    x = n - sum(GENS[i][0] for i in idx)
    y = n - sum(GENS[i][1] for i in idx)
    if x < 0 or y < 0 or x % 7:
        return 0
    h = n//2 - len(idx) - x//7  # remaining y and y^3 terms
    if h < 0 or (y-h) % 2 or y < h or y > 3*h:
        return 0
    b = (y-h)//2
    counts = [n//2, x//7, b, h-b] + [idx.count(i) for i in set(idx)]
    assert sum(counts) == n
    den = prod(factorial(m) for m in counts) * 3**(j-1)
    num = (-1)**(x//7 + b) * factorial(n)
    assert num % den == 0
    return (num//den) % 3


def laurent(poly, den):
    """Coefficient of x^-1 at infinity in poly(x) / den(x)."""
    p = poly[:]
    d = len(den) - 1
    inv = power(den[-1], -1)
    while len(p) > d:
        c = mul(p[-1], inv)
        if c:
            for i, v in enumerate(reversed(den)):
                p[-i-1] = sub(p[-i-1], mul(c, v))
        assert not p.pop()
    return mul(p[-1], inv) if len(p) == d else 0


def obstruction(A, B):
    """Ordered products in the cubic formula, then multiset permutations."""
    B3 = cube(B)
    B5 = times(B3, times(B, B))
    A2 = times(A, A)
    G = [[0]*i + ([1], A, A2)[j] for i, j in GENS]
    H = [[0]*i + ([], [1], minus(A))[j] for i, j in GENS]
    R = [[0]*i + ([1] if j == 2 else []) for i, j in GENS]

    def ordered(idx):
        if len(idx) == 1:
            return neg[laurent(G[idx[0]], B)]
        if len(idx) == 2:
            i, j = idx
            return sub(laurent(times(H[i], G[j]), B),
                       laurent(times(G[i], G[j]), B3))
        i, j, k = idx
        h = times(G[j], G[k])
        f = plus(times(H[i], times(H[j], G[k])), times(R[i], h), times(G[i], h))
        g = times(h, plus(H[i], minus(times(A, G[i]))))
        return add(neg[laurent(f, B)], add(laurent(g, B3), laurent(times(G[i], h), B5)))

    result = {}
    for idx in JETS:
        n = 0
        for ids in set(permutations(idx)):
            n = add(n, ordered(ids))
        result[idx] = n
    return result


def moore(cols):
    """Sparse det (Y_i^(3^j)), with j in cols."""
    return {tuple(3**j for j in js):
            pow(2, sum(a > b for a, b in combinations(js, 2)), 3)
            for js in permutations(cols)}


def verify_minors():
    # Every generalised Moore minor in the sigma=3 argument is a
    # positive-degree polynomial multiple of the standard minor.
    for a in range(1, 4):
        den = moore(range(a))
        lead = max(den)
        for cols in combinations(range(4), a):
            if cols == tuple(range(a)):
                continue
            num = moore(cols)
            while num:
                high = max(num)
                diff = tuple(x-y for x, y in zip(high, lead))
                assert min(diff) >= 0 and sum(diff) > 0
                c = num[high] * den[lead]  # inverse equals itself in F_3
                for mon, val in den.items():
                    key = tuple(x+y for x, y in zip(diff, mon))
                    num[key] = (num.get(key, 0) - c*val) % 3
                    if not num[key]:
                        del num[key]


def verify_singular_support():
    # Q = XY + ZW + U^2 + V^2 over F_3, the nonsplit form in dimension six.
    # Row-reduced matrices count each rational isotropic subspace once.
    def Q(v):
        x, y, z, w, u, t = v
        return (x*y + z*w + u*u + t*t) % 3

    def count(a):
        number = 0
        for pivots in combinations(range(6), a):
            spots = [(i, j) for i, h in enumerate(pivots)
                     for j in range(h+1, 6) if j not in pivots]
            for values in product(range(3), repeat=len(spots)):
                rows = [[int(j == h) for j in range(6)] for h in pivots]
                for (i, j), v in zip(spots, values):
                    rows[i][j] = v
                if any(map(Q, rows)):
                    continue
                if any(Q([x+y for x, y in zip(u, v)]) for u, v in combinations(rows, 2)):
                    continue
                number += 1
        return number

    assert [count(a) for a in range(3)] == [1, 112, 280]


def verify():
    assert len(JETS) == 285
    # Explicit cubic jets of a_j as printed in the text.
    expected = [
        {(9,): 2},
        {(8,): 2, (6, 6): 2, (6, 9, 9): 2},
        {(0, 9): 1, (1, 8): 1, (2, 7): 1, (3, 6): 1, (4, 5): 1,
         (3, 9, 9): 2, (4, 8, 9): 1, (5, 7, 9): 1, (5, 8, 8): 2,
         (6, 7, 8): 1},
        {(8, 8, 8): 1}, {}, {}
    ]
    for j, sparse in enumerate(expected, 1):
        assert {a: c for a in JETS if (c := height(a, j))} == sparse
    for label, value in zip(LABELS, [414, 34, 513, 174, 326, 374], strict=True):
        t, c = PAIRS[label-1]
        S = obstruction(*section(t, c))
        T = obstruction(*section(t, add(c, 1)))
        assert S[2,] == neg[power(t, -3)] != 0
        assert sub(S[8,], T[8,]) == neg[power(t, -1)] == power(value, 3)
        for idx in JETS:
            diff = sub(S[idx], T[idx])
            for j, sparse in enumerate(expected):
                diff = add(diff, mul(sparse.get(idx, 0), power(value, 3**j)))
            assert diff == 0, (label, idx, diff)
    assert [prod(1+3**j for j in range(n-2)) for n in range(1, 7)] == [
        1, 1, 2, 8, 80, 2240
    ]
    verify_minors()
    verify_singular_support()
    print("p=3: kappa=-1, 285 monomials x 6 pairs through degree 3 verified.")
    print("Partial intersections at sigma=3: multiplicities 1 1 2 8 80 2240.")
    print("Moore divisibility and singular supports for n=3,4,5: 1 112 280.")


if __name__ == '__main__':
    verify()
