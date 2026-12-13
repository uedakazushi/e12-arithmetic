#!/usr/bin/env python3
"""Check second-height separation for p = 1 mod 6 over the whole Hasse fibre.

Only C is varied in P(x) = C + a[1] x + ... + a[7] x**7. Quotient
computations avoid constructing coefficients of x-degree p**2-1.
"""

from math import comb, factorial, isqrt


def trim(f):
    while f and not f[-1]:
        f.pop()
    return f


def mul(f, g, n):
    t = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            t[i + j] += a * b
    return trim([a % n for a in t])


def prime_to(f, g, p):
    f, g = (trim([x % p for x in a]) for a in (f, g))
    while g:
        d = pow(g[-1], -1, p)
        while len(f) >= len(g):
            z = f[-1] * d
            for i, x in enumerate(g):
                j = len(f) - len(g) + i
                f[j] = (f[j] - z * x) % p
            trim(f)
        f, g = g, f
    return len(f) == 1


def deriv(f):
    return [i * x for i, x in enumerate(f) if i]


def hasse(a, p):
    """[x^(p-1)]P(x)^m in C, ignoring its invertible multinomial."""
    m = (p - 1) // 6
    x = [1]
    out = [0] * (m // 7 + 1)
    for k in range(1, m + 1):
        x = mul(x, a, p * p)
        if len(x) >= p:
            out[m - k] = comb(m, k) * x[p - 1] % (p * p)
    return out


def monic(h, p):
    z = pow(h[-1], -1, p * p)
    return [z * x % (p * p) for x in h]


def admissible(a, h, p):
    if not h[-1] % p or not prime_to(h, deriv(h), p):
        return False
    # A root of H(C) is a bad constant iff H(-P_0(x)) and P'_0 intersect.
    g = []
    for c in h[::-1]:
        g = mul(g, [-x for x in a], p)
        if not g:
            g = [0]
        g[0] = (g[0] + c) % p
    return prime_to(g, deriv(a), p)


def step(v, h, n):
    """Multiplication by C in (Z/n)[C]/h for h monic."""
    t = [0] + v[:-1]
    return [(x - v[-1] * y) % n for x, y in zip(t, h[:-1], strict=True)]


def mod_h(f, h, n):
    v = [0] * (len(h) - 1)
    for x in f[::-1]:
        v = step(v, h, n)
        v[0] = (v[0] + x) % n
    return v


def samples(a, h, p):
    """Coefficients at x^((j+1)p-1) of P^(p+m), modulo p^2 and h."""
    m = (p - 1) // 6
    n = p * p
    d = len(h) - 1
    row = [[1] + [0] * (d - 1)]
    for _ in range(p + m):
        nxt = [step(v, h, n) for v in row] + [[0] * d for _ in range(7)]
        for j, c in enumerate(a):
            if c:
                for k, v in enumerate(row):
                    w = nxt[k + j]
                    for i in range(d):
                        w[i] += c * v[i]
        row = [[z % n for z in v] for v in nxt]
    out = row[p - 1 :: p]
    assert len(out) == 8 and all(z % p == 0 for v in out for z in v)
    return [[z // p for z in v] for v in out]


def upper(a, h, p):
    """Coefficients at x^(p-1-j) of (C^p+P_0(x))^(m-1) modulo p and h."""
    m = (p - 1) // 6
    out = [[0] * (len(h) - 1) for _ in range(8)]
    x = [1]
    for k in range(1, m):
        x = mul(x, a, p)
        if len(x) < p - 7:
            continue
        c = comb(m - 1, k)
        v = mod_h([0] * (p * (m - 1 - k)) + [1], h, p)
        for j in range(8):
            t = p - 1 - j
            if t < len(x):
                out[j] = [
                    (u + c * x[t] * z) % p for u, z in zip(out[j], v, strict=True)
                ]
    return out


def value(a, h, p):
    m = (p - 1) // 6
    c = factorial(6 * m) // (factorial(m) * factorial(2 * m) * factorial(3 * m))
    # K_M = K_m^2 mod p; M = m(p+1) is even.
    v = [0] * (len(h) - 1)
    for u, w in zip(samples(a, h, p), upper(a, h, p), strict=True):
        t = mod_h(mul(u, w, p), h, p)
        v = [(x + c * c * m * y) % p for x, y in zip(v, t, strict=True)]
    return v


def check_binomial(p):
    """Compare Wronskian mod p and all binomial coefficients mod p^2."""
    m = (p - 1) // 6
    M = m * (p + 1)
    L = [0]
    for j in range(1, m + 1):
        L.append((L[-1] + pow(j, -1, p)) % p)
    f = [comb(m, j) ** 2 for j in range(m + 1)]
    g = [x * (L[j] - L[m - j]) for j, x in enumerate(f)]

    def theta(h):
        return [j * x for j, x in enumerate(h)]

    left = [
        (x - 2 * y + 2 * z) % p
        for x, y, z in zip(
            mul(f, f, p), mul(f, theta(g), p), mul(g, theta(f), p), strict=True
        )
    ]
    assert left == [(-1) ** j * comb(2 * m, j) % p for j in range(2 * m + 1)]
    c = 1
    for j in range(M + 1):
        a, b = divmod(j, p)
        expect = 0
        if b <= m:
            expect = (
                comb(m, a)
                * comb(m, b)
                * (1 + p * (m * L[m] - a * L[b] - (m - a) * L[m - b]))
            )
        assert (c - expect) % (p**2 if b <= m else p) == 0
        c = c * (M - j) // (j + 1)


def power_basis(h, v, p):
    """Check independence of powers of D in F_p[C]/(H)."""
    d = len(h) - 1
    rows = []
    z = [1] + [0] * (d - 1)
    for _ in range(d):
        rows.append(z)
        z = mod_h(mul(z, v, p), h, p)
    for i in range(d):
        t = next((j for j in range(i, d) if rows[j][i]), None)
        if t is None:
            return False
        rows[i], rows[t] = rows[t], rows[i]
        a = pow(rows[i][i], -1, p)
        for j in range(i + 1, d):
            b = rows[j][i] * a
            rows[j] = [(x - b * y) % p for x, y in zip(rows[j], rows[i], strict=True)]
    return True


def direct157(a, root):
    """One direct coefficient modulo 157^2 via Kronecker substitution."""
    p = 157
    m = (p*p-1)//6
    n = p*p
    assert (7*m+1)*(n-1)**2 < 2**48

    def packed(poly):
        return int.from_bytes(b"".join(x.to_bytes(6, "little") for x in poly), "little")

    def multiply(t, u):
        d = len(t)+len(u)-1
        b = (packed(t)*packed(u)).to_bytes(6*d, "little")
        return [int.from_bytes(b[j:j+6], "little") % n for j in range(0, 6*d, 6)]

    # No reduction by H or Frobenius splitting in this calculation.
    t = [1]
    for bit in bin(m)[2:]:
        t = multiply(t, t)
        if bit == "1":
            t = multiply(t, [root]+a[1:])
    c = factorial(6*m)//(factorial(m)*factorial(2*m)*factorial(3*m))
    b = (-1)**(3*m)*c*t[6*m] % n
    assert b % p == 0
    return b//p


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for p in range(127, 242, 6):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        check_binomial(p)
        a = [0, 1, 2, 3, 4, 5, 6, 1]
        h = hasse(a, p)
        assert admissible(a, h, p)
        h = monic(h, p)
        v = value(a, h, p)
        print(p, [z % p for z in h], v, flush=True)
        assert any(v[1:]) and power_basis(h, v, p)
        if p == 127:
            assert [z % p for z in h] == [93, 57, 85, 1] and v == [99, 18, 118]

            # Explicit inverse C = 96 + 28 D + 46 D^2.
            vv = mod_h(mul(v, v, p), h, p)
            assert [
                (c + 28 * x + 46 * y) % p
                for c, x, y in zip([96, 0, 0], v, vv, strict=True)
            ] == [0, 1, 0]
        if p == 157:
            def at(poly, r):
                return sum(c*pow(r, i, p) for i, c in enumerate(poly)) % p
            roots = [r for r in range(p) if not at(h, r)]
            assert roots == [14, 24, 48] and [at(v, r) for r in roots] == [67, 22, 6]
            assert [direct157(a, r) for r in roots] == [67, 22, 6]
