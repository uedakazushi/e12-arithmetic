#!/usr/bin/env python3
"""Third height coefficient: pure septics, tangent witnesses and inverse metric."""

from math import comb, isqrt


def power(P, m, n):
    f = [1]
    for _ in range(m):
        a = [0] * (len(f) + 7)
        for k, x in enumerate(P):
            if x:
                for j, y in enumerate(f):
                    a[k + j] += x * y
        f = [t % n for t in a]
    return f


def get(f, j):
    return f[j] if 0 <= j < len(f) else 0


def test(P, p):
    m = (p + 1) // 6
    r = m - 1
    s = 5 * m - 1
    R = power(P, r, p)
    S = power(P, s - 1, p)
    A = [get(R, p - 1 - i) for i in range(5)]
    assert any(A)
    assert (
        sum(
            x * y * get(S, (j + 1) * p - 1 - i)
            for i, x in enumerate(P)
            for j, y in enumerate(A)
        )
        % p
        == 0
    )
    D = [
        sum(y * get(S, (j + 1) * p - 1 - i) for j, y in enumerate(A)) % p
        for i in range(8)
    ]
    assert D[0]
    T = power(P, p, p * p)
    for i, x in enumerate(P):
        T[p * i] -= x
    assert all(x % p == 0 for x in T)
    T = [x // p for x in T]
    U = [
        sum(
            v * t * get(T, (l + 1) * p - 1 - i - j)
            for l, v in enumerate(D)
            for j, t in enumerate(R)
        )
        % p
        for i in range(5)
    ]
    return A, U


def rank(L, p):
    L = [a[:] for a in L]
    r = 0
    for j in range(len(L[0])):
        if (k := next((i for i in range(r, len(L)) if L[i][j] % p), None)) is not None:
            L[k], L[r] = L[r], L[k]
            z = pow(L[r][j], -1, p)
            for a in range(r + 1, len(L)):
                t = L[a][j] * z
                L[a] = [(x - t * y) % p for x, y in zip(L[a], L[r], strict=True)]
            r += 1
    return r


def smooth(P, p):
    import sympy as S

    X = S.symbols("X")
    f = S.Poly(P[::-1], X, modulus=p)
    return f.gcd(f.diff()).degree() == 0


def mul(f, g, p):
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g):
                h[i + j] += a * b
    return [x % p for x in h]


def a3(P, p):
    m = (p - 1) // 6
    M = m * (p + 1)
    Q = power(P, p, p**3)
    for j, x in enumerate(P):
        Q[j * p] -= x
    low = power(P, m, p**3)
    v = 0

    for k in range(3):
        H = power(P, M - k, p ** (3 - k))
        v += comb(M, k) * sum(
            w * get(H, p * p - 1 - i) for i, w in enumerate(low[p - 1 :: p])
        )
        if k < 2:
            low = mul(low, Q, p**3)
    return v % p**3


def witnesses():
    rows = {
        29: ([2, 3, 1, 3, 1], 12, 24),
        41: ([1, 1, 0, 2, 2], 2, 29),
        47: ([2, 3, 1, 0, 2], 4, 23),
        53: ([2, 0, 1, 0, 2], 1, 52),
        59: ([1, 0, 3, 0, 1], 10, 49),
        71: ([1, 0, 2, 0, 3], 35, 36),
        83: ([3, 3, 0, 1, 3], 21, 26),
        89: ([1, 3, 2, 1, 2], 3, 43),
        101: ([1, 2, 3, 1, 2], 57, 63),
        107: ([1, 1, 1, 2, 0], 45, 77),
        113: ([1, 3, 0, 0, 2], 10, 91),
    }
    assert set(rows) == {
        p for p in range(29, 131, 6) if all(p % d for d in range(2, isqrt(p) + 1))
    }
    for p, (low, x, y) in rows.items():
        L = []
        for t in (x, y):
            P = [t] + low + [0, 1]
            assert smooth(P, p)
            L.extend(test(P, p))
        assert rank(L, p) == (3 if p <= 41 else 4)
        if p <= 41:
            assert L[0] == L[2]
        print("tangent", p, x, y, rank(L, p))


def direct():
    for p, low, ts, val in [
        (13, [4, 2, 12, 0, 0], [2, 7], 8),
        (19, [12, 11, 16, 0, 18], [15, 8], 11),
        (31, [10, 14, 11, 19, 30], [7, 20], 8),
        (43, [0, 6, 29, 38, 31], [36, 37], 12),
    ]:
        m = (p - 1) // 6
        for t, a in zip(ts, [0, val], strict=True):
            P = [t] + low + [0, 1]
            if p == 43:
                P[:2] = [19, t]
            assert smooth(P, p)
            assert power(P, m, p)[p - 1] == power(P, m * (p + 1), p * p)[p * p - 1] == 0
            assert a3(P, p) == p * p * a
        print("direct", p, ts, val)


def generic(p):
    """A at x^7+x^6+C, V and its derivatives at x^7+x+C."""
    r = (p - 5) // 6
    n = p * p - 1
    M = n // 6
    A = []
    for j in range(5):
        row = []
        for a in range(r + 1):
            b = 7 * (r - a) - (p - 1 - j)
            row.append(comb(r, a) * comb(r - a, b) % p if b >= 0 else 0)
        A.append(row)
    assert rank(A, p) >= 4
    fac = [1]
    for j in range(1, p):
        fac.append(j * fac[-1] % p)

    def coeff(e, k):
        out = [0] * (M // 7 + 3)
        # 7*x+b=n-k, a+b+x=e
        for b in range((n - k) % 7, (7 * e - n + k) // 6 + 1, 7):
            x = (n - k - b) // 7
            a = e - b - x
            if x % p + b % p + a % p >= p:
                continue
            v = 1
            for s in (1, p):
                z = fac[a // s % p] * fac[b // s % p] * fac[x // s % p]
                v = v * fac[e // s % p] * pow(z, -1, p) % p
            out[a] = v
        return out

    def shift(f):
        assert f[-1] == 0
        return [0] + f[:-1]

    V = coeff(M, 0)
    D = [coeff(M - 1, k) for k in range(7)]
    L = [
        [(7 * x + 6 * y) % p for x, y in zip(shift(D[k]), D[k + 1], strict=True)]
        for k in range(1, 6)
    ]
    assert rank(L + [V, shift(V)], p) == 7
    print("generic", p, rank(A, p), 7)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    witnesses()
    direct()
    for p in range(131, 251, 6):
        if all(p % d for d in range(2, isqrt(p) + 1)):
            generic(p)
