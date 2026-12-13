#!/usr/bin/env python3
"""Two deformations of the order-seven family in characteristics 61, 73 and 97."""

from math import factorial


def coefficient(p, e, moments):
    """Raw [wxyz] coefficients. Each moment is a list of (x-degree,y-degree)."""
    q = p**e
    n = q - 1
    f = [1]
    v = [0]
    for i in range(1, q):
        a = 0
        t = i
        while t % p == 0:
            t //= p
            a += 1
        v.append(v[-1] + a)
        f.append(f[-1] * t % p)
    output = []
    for word in moments:
        z = n // 2
        i = sum(x for x, _ in word)
        j = sum(y for _, y in word)
        r = len(word)
        m, u = divmod(n - i, 7)
        assert u == 0
        poly = {}
        # Ordered derivatives, not divided derivatives.
        for b in range((n - j) % 3, n, 3):
            a = (n - j - b) // 3
            c = n - z - m - r - a - b
            if c < 0:
                break
            h = v[n] - v[z] - v[m] - v[a] - v[b] - v[c]
            assert h >= e - 1
            if h == e - 1:
                t = f[z] * f[m] * f[a] * f[b] * f[c]
                sign = (-1) ** ((m + a) % 2)
                poly[c] = sign * pow(3, b, p) * f[n] * pow(t, -1, p) % p
        output.append(poly)
    return output


def evaluate(f, C, p):
    return sum(t * pow(C, i, p) for i, t in f.items()) % p


def derivative(f, p):
    return {i - 1: (i * t) % p for i, t in f.items() if i * t % p}


def scale(f, a, p):
    return {i: t * a % p for i, t in f.items() if t * a % p}


def solve(x, y, a, b, p):
    w = (a - b) * pow(x - y, -1, p) % p
    return (a - x * w) % p, w


def pair(p):
    s = [p**e % 7 - 1 for e in (1, 2, 3)]
    assert s == ([2, 1, 5] if p % 7 == 3 else [4, 3, 5])
    rows = []
    for e, t in enumerate(s, 1):
        w = [[(t, 0)]]
        if e < 3:
            w.append([(t, 1)])
        if e == 1 and p % 7 == 3:
            w.append([(3, 0)] * 3)
        if e < 3 and p % 7 == 5:
            w.append([(t - 2, 0), (2, 0)])
        if e == 3:
            j = 2 if p % 7 == 3 else 3
            w.extend([[(j, r), (5 - j, 0)] for r in range(2)])
            w.append([(3, 0)] * 4 if p % 7 == 3 else [(1, 0), (2, 0), (2, 0)])
        fs = coefficient(p, e, w)
        L = fs[0]
        n = p**e - 1
        N = (n - t) // 7
        a = n // 6 - N - 1
        assert max(L) == a
        if e < 3:
            assert max(fs[1]) == a - 1
            assert (2 * fs[1][a - 1] - 3 * a * L[a]) % p == 0
            if len(fs) == 3:
                assert fs[2] == scale(derivative(L, p), -N if p % 7 == 3 else 1, p)
        else:
            assert fs[1] == derivative(L, p)
            assert (2 * fs[2][a - 2] - 3 * a * (a - 1) * L[a]) % p == 0
            second = derivative(derivative(L, p), p)
            assert fs[3] == scale(second, -N if p % 7 == 3 else 1, p)
        rows.append(fs)
    admissible = []
    for c in range(p):
        if (c * c - 4) % p == 0:
            continue
        L = [evaluate(fs[0], c, p) for fs in rows]
        if not all(L):
            continue
        vals = [
            [evaluate(f, c, p) * pow(l, -1, p) % p for f in fs[1:]]
            for fs, l in zip(rows, L, strict=True)
        ]
        for d, other in admissible:
            if any(vals[i][0] == other[i][0] for i in (0, 1)):
                continue
            u = v = 0
            for i in range(2):
                if len(vals[i]) < 2:
                    continue
                x, y = vals[i]
                X, Y = other[i]
                a, b = solve(x, X, y, Y, p)
                div = factorial(3 if p % 7 == 3 else 2) if i == 0 else 1
                u -= a * pow(div, -1, p)
                v -= b * pow(div, -1, p)
            val = []
            for A, B, D in [vals[2], other[2]]:
                div = 24 if p % 7 == 3 else 2
                val.append((u * A + v * B + D * pow(div, -1, p)) % p)
            if val[0] != val[1]:
                print("pair", p, c, d, u % p, v % p, *val)
                return
        admissible.append((c, vals))
    raise AssertionError(p)


def singular(p):
    import sympy as sp

    C = sp.symbols("C")
    (f,) = coefficient(p, 1, [[(5, 0)]])
    h = sp.Poly.from_dict({(i,): t for i, t in f.items()}, (C,), modulus=p)
    assert h.degree() == (p - 13) // 42
    assert h.gcd(h.diff()).degree() == 0
    assert h.eval(2) and h.eval(-2)
    print("sigma1", p, h.degree(), h.as_expr())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    pair(61)
    pair(73)
    singular(97)
    singular(139)
