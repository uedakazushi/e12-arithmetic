#!/usr/bin/env python3
"""Check exact height tests, the finite second-height examples, and the mu_7 family.

All signs refer to W=z^2-y^3-x^7+sum(c_d*x^i*y^j), d=42-6*i-14*j.
No division by p in a residue field is used.
"""

from math import comb, factorial, isqrt

MON = {
    42 - 6 * i - 14 * j: (i, j)
    for i in range(6)
    for j in (0, 1, 2)
    if 42 - 6 * i - 14 * j > 0
}


def primes(limit):
    for p in range(2, limit + 1):
        if all(p % j for j in range(2, isqrt(p) + 1)):
            yield p


def counts(p, s, D):
    n = p**s - 1

    def rec(i, w, z):
        if i == len(D) - 1:
            if w % D[i]:
                return
            a = z + (w // D[i],)
            x = n - sum(MON[d][0] * j for d, j in zip(D, a, strict=True))
            y = n - sum(MON[d][1] * j for d, j in zip(D, a, strict=True))
            assert x % 7 == y % 3 == 0 and n % 2 == 0
            k = a + (x // 7, y // 3, n // 2)
            assert sum(k) == n
            if min(k) >= 0:
                yield k
            return
        for e in range(w // D[i] + 1):
            yield from rec(i + 1, w - e * D[i], z + (e,))

    yield from rec(0, n, ())


def valuation(p, s, k):
    n = p**s - 1
    return sum(n // p**i - sum(x // p**i for x in k) for i in range(1, s))


def coefficient(p, s, D):
    """Integral factorials for every term. Restrict to small p**s here."""
    n = p**s - 1
    out = {}
    fac = factorial(n)
    for k in counts(p, s, D):
        c = fac
        for j in k:
            c //= factorial(j)
        v = valuation(p, s, k)
        assert c % p**v == 0 and c % p ** (v + 1) != 0 and v >= s - 1
        if v == s - 1:
            out[k[:-3]] = (-1) ** sum(k[-3:-1]) * c // p**v % p
    return out


def on_locus(p, s, D):
    for j in range(1, s):
        assert not coefficient(p, j, D)
    return coefficient(p, s, D)


def trim(f):
    while f and not f[-1]:
        f.pop()
    return f


def rem(f, g, p):
    h = f[:]
    inverse = pow(g[-1], -1, p)
    while len(h) >= len(g):
        z = h[-1] * inverse
        offset = len(h) - len(g)
        for j, c in enumerate(g):
            h[offset + j] = (h[offset + j] - z * c) % p
        trim(h)
    return h


def smooth_root(p, f, k, b, zero_ok):
    """f must have a root avoiding T**k=b and optionally T=0.
    If all roots of g satisfy T**k=b then g divides (T**k-b)**deg(g).
    """
    assert len(f) > 1
    if not f[0] and zero_ok:
        return
    while not f[0]:
        f = f[1:]
    d = len(f) - 1
    assert d > 0
    v = [0] * (k * d + 1)
    for j in range(d + 1):
        v[j * k] = comb(d, j) * pow(-b, d - j, p) % p
    assert rem(v, f, p)


def specialize(coeffs):
    assert len({z[0] for z in coeffs}) == len(coeffs)
    f = [0] * (1 + max(z[0] for z in coeffs))
    for z, c in coeffs.items():
        f[z[0]] = c
    return f


def finite_second():
    for p in primes(257):
        if p >= 11 and p % 3 == 2:
            assert any(k[0] and valuation(p, 2, k) == 1 for k in counts(p, 2, (42, 36)))
    for p in primes(126):
        if p < 11 or p % 3 != 1:
            continue
        if p == 43:
            f = specialize(on_locus(p, 2, (36, 28)))
            b = pow(7, 7, p) * pow(243, -3, p) % p
            assert len(f) == 50 and b == 14
            assert sum(c * b ** (j // 7) for j, c in enumerate(f)) % p == 16
            smooth_root(p, f, 7, b, True)
            continue
        d = {37: 22, 73: 22, 79: 22, 109: 16}.get(p, 36)
        i, j = MON[d]
        f = specialize(on_locus(p, 2, (42, d)))
        k = d // 2
        b = (
            pow(-d * pow(42, -1, p), k, p)
            * pow(i * pow(7, -1, p), 3 * i, p)
            * pow(j * pow(3, -1, p), 7 * j, p)
            % p
        )
        smooth_root(p, f, k, b, i + j == 1)
        print("second", p, d, len(f) - 1)


def ternary():
    # Fourth numerator after c2=0, c8=-c4^2. Keep only terms involving c42.
    D = (4, 8, 10, 12, 14, 16, 18, 22, 24, 28, 30, 36, 42)
    coeff = {}
    for k in counts(3, 4, D):
        if k[12] == 0:
            continue
        assert k[12] == 1
        c = factorial(80)
        for a in k:
            c //= factorial(a)
        c *= (-1) ** (k[-3] + k[-2] + k[1])
        z = (4,) * (2 * k[1]) + tuple(
            d for d, a in zip(D[:12], k[:12], strict=True) if d != 8 for _ in range(a)
        )
        coeff[z] = (coeff.get(z, 0) + c) % 81
    assert {z: c for z, c in coeff.items() if c} == {
        (4, 4, 4, 4, 22): 54,
        (4, 4, 4, 12, 14): 54,
        (4, 4, 4, 10, 16): 54,
        (4, 4, 4, 4, 4, 18): 27,
    }
    assert on_locus(3, 4, (42, 10, 14, 36)) == {(0, 3, 1, 1): 1}
    assert on_locus(3, 6, (42, 14)) == {(4, 40): 2}
    # A line of supersingular K3 surfaces. Combine terms before dividing.
    D = (42, 10, 14, 18, 36)
    assert on_locus(3, 4, D) == {
        (0, 3, 1, 2, 0): 1,
        (0, 3, 1, 0, 1): 1,
        (0, 2, 3, 1, 0): 1,
    }
    for s in range(1, 7):
        n = 3**s - 1
        f = [0] * (n // 42 + 1)
        fac = factorial(n)
        for k in counts(3, s, D):
            c = fac
            for j in k:
                c //= factorial(j)
            f[k[0]] += (-1) ** (k[-3] + k[-2]) * c
        assert all(v % 3**s == 0 for v in f)


def finite_higher():
    ternary()
    assert on_locus(3, 5, (42, 14, 18, 30)) == {(1, 13, 1, 0): 1, (0, 13, 0, 2): 2}
    assert on_locus(5, 3, (42, 18, 28)) == {(1, 3, 1): 2}
    assert on_locus(7, 3, (42, 30, 28)) == {(1, 10, 0): 5}
    f = specialize(on_locus(17, 3, (42, 22)))
    assert {j: x for j, x in enumerate(f) if x} == {
        107: 16,
        85: 6,
        63: 13,
        52: 11,
        41: 5,
        19: 14,
        8: 11,
    }
    b = pow(-11 * pow(3, -1, 17), 11, 17) * pow(147, -7, 17) % 17
    assert b == 14 and sum(c * b ** (j // 11) for j, c in enumerate(f)) % 17 == 13
    smooth_root(17, f, 11, b, False)


def mu7():
    for p in primes(10000):
        if p % 7 not in (2, 4) or p == 2:
            continue
        n = p**3 - 1
        L = n // 14
        e = int(p % 3 == 2)
        d = (L - 2 * e) // 3
        assert 3 * d + 2 * e == L and (n - e) % 3 == 0
        lead = (n // 2, n // 7, (n - e) // 3, e, d)
        disc = (n // 2, n // 7, L, 4 * L)
        for row in (lead, disc):
            assert sum(row) == n
            for q in (p, p * p):
                assert n // q - sum(c // q for c in row) == 1
        if p <= 67:
            f = mu7_poly(p, L)
            assert len(f) == d + 1
            assert rem(f, [-4 % p, 0, 27 % p], p)
            # Check both singular constants and every geometric multiple root.
            a = f
            b = [(-4) % p, 0, 27 % p]
            while b:
                a, b = b, rem(a, b, p)
            assert len(a) == 1
            a = f
            b = trim([j * c % p for j, c in enumerate(f) if j])
            while b:
                a, b = b, rem(a, b, p)
            assert len(a) == 1
            print("mu7", p, d, f[-1])


def mu7_poly(p, L):
    n = 14 * L
    # Unit of each factorial modulo p.
    fac = [1]
    for j in range(1, n + 1):
        while j % p == 0:
            j //= p
        fac.append(j * fac[-1] % p)
    f = [0] * (L // 3 + 1)
    for a in range(L // 3 + 1):
        if (L - 3 * a) % 2:
            continue
        b = (L - 3 * a) // 2
        k = (n // 2, n // 7, (n - b) // 3, b, a)
        assert sum(k) == n
        v = valuation(p, 3, k)
        assert v >= 2
        if v == 2:
            c = (-1) ** (k[1] + k[2]) * fac[n]
            for j in k:
                c = c * pow(fac[j], -1, p) % p
            f[a] = c
    return trim(f)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    finite_second()
    finite_higher()
    mu7()
    print("Height arities: finite checks passed")
