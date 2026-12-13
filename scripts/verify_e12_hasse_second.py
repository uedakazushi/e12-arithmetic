#!/usr/bin/env python3
"""Second heights, multinomials and spherical corner tests."""

from collections import Counter
from itertools import combinations
from math import factorial


def expand(p, r):
    n = p**r - 1
    I = {42 - 6 * i - 14 * j: (i, j) for i in range(6) for j in (0, 1)}
    if p == 7:
        I[6] = (6, 0)
    W = sorted(I, reverse=True)
    C = Counter()

    def walk(w, x, y, z, sign, ix):
        if w == 0:
            if x % 7 or y % 3:
                return
            i, j, k = x // 7, y // 3, n // 2
            assert i + j + k + len(z) == n
            v = (
                factorial(n)
                // (factorial(i) * factorial(j) * factorial(k) * sign)
                * (-1) ** (i + j)
            )
            C[z] = v % (p**r)
            return
        for l in range(ix, len(W)):
            t = W[l]
            a, b = I[t]
            for e in range(1, w // t + 1):
                walk(
                    w - e * t,
                    x - e * a,
                    y - e * b,
                    z + (t,) * e,
                    sign * factorial(e),
                    l + 1,
                )

    walk(n, n, n, (), 1, 0)
    return {k: v for k, v in C.items() if v}


W = {42 - 6 * i - 14 * j: (i, j) for i in range(6) for j in (0, 1)}


def choices(D, n):
    if not D:
        if not n:
            yield ()
        return
    d, *tail = D
    if not tail:
        if n % d == 0:
            yield (n // d,)
        return
    for k in range(n // d + 1):
        for u in choices(tail, n - d * k):
            yield (k,) + u


def find(p):
    h = 36 if p == 43 else 42
    G = [v for v in sorted(W, reverse=True) if v < h]
    n = p * p - 1
    for nvar in range(2):
        for a in combinations(G, nvar):
            D = (h,) + a
            if p == 43 and 28 not in D:
                continue
            if any(choices(D, p - 1)):
                continue
            for z in choices(D, n):
                if z[0] == 0:
                    continue
                b = n - sum(v * W[d][0] for d, v in zip(D, z))
                c = n - sum(v * W[d][1] for d, v in zip(D, z))
                assert b % 7 == c % 3 == 0
                counts = z + (b // 7, c // 3, n // 2)
                if min(counts) < 0:
                    continue
                assert sum(counts) == n
                if sum(x // p for x in counts) == p - 2:
                    return D, z


def residue(p):
    # B_{p^2}/p on c_{p-1}=0, for p=5,7
    terms = {k: v for k, v in expand(p, 2).items() if p - 1 not in k}
    assert all(v % p == 0 for v in terms.values())
    return {k: v // p for k, v in terms.items()}


def large(p):
    n = p * p - 1
    if p % 42 == 13:
        counts = (n // 42, n // 7, n // 3, n // 2)
    else:
        assert p % 3 == 2 and p > 257
        M = n // 6
        r = M % p
        v = r % 6
        u = (v - M) % 6 or 6
        a = u * p + v
        b = (M - 7 * a) // 6
        assert 7 * a + 6 * b == M and min(a, b) > 0
        counts = (a, b, 6 * a + 5 * b, n // 3, n // 2)
    assert sum(counts) == n and sum(x // p for x in counts) == p - 2


def verify_corners():
    import verify_e12_hasse_eighteen as grid

    old = grid.P
    grid.P = 5
    try:
        ref = grid.powers("333333", 25)
        one = (5, 11, 13, 17, 19, 23, 25)
        for s in ("333333", "233333", "133333", "333331", "333332"):
            st = grid.powers(s, 25)
            for m in range(3, 26, 2):
                h = grid.homology(st[m - 1].M)
                if m in one:
                    assert h == {m + 1: 1}
                    expected = (1, 1, 1)
                elif m == 21:
                    expected = (12, 0, 0) if s == "333333" else (9, 1, 0)
                    assert h == ({22: 12} if s == "333333" else {21: 9})
                else:
                    expected = (6 if m == 7 else 2, 0, 0)
                    assert h == {m: expected[0]}
                assert grid.detect(st[:m], ref[:m], next(iter(h))) == expected
        for s in ("33333", "133332"):
            st = grid.powers(s, 25)
            assert grid.homology(st[-1].M) == {24: 1}
        print("p=5: checked four corners and three ten-vertex configurations")
    finally:
        grid.P = old


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    assert expand(5, 1) == {(4,): 3}
    assert expand(7, 1) == {(6,): 4}
    assert residue(5) == {(24,): 4, (12, 12): 4}
    s = residue(7)
    assert s[36, 12] == 2 and s[36, 4, 4, 4] == 4 and max(max(k) for k in s) == 36
    print("p=7, V_7", s)
    for p in range(11, 5000):
        if any(p % i == 0 for i in range(2, int(p**0.5) + 1)):
            continue
        if p < 127 or (p <= 257 and p % 3 == 2):
            D, z = find(p)
            assert z[0] and (D[0] == 42 or (p == 43 and D == (36, 28)))
            print(p, D, z)
        if p % 42 == 13 or (p > 257 and p % 3 == 2):
            large(p)

    verify_corners()
