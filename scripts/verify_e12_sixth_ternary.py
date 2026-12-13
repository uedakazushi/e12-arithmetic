#!/usr/bin/env python3
"""Height six vs supersingular in characteristic three. Run without -O.
Uses the weighted monomial enumeration in verify_e12_height_arity.
"""

from collections import defaultdict
from functools import lru_cache

import sympy as S
from verify_e12_height_arity import MON, counts

# We keep x^6 in one chart.
MON[6] = (6, 0)


@lru_cache(None)
def facts(s):
    n = 3**s - 1
    u = [1]
    v = [0]
    for j in range(1, n + 1):
        h = 0
        while j % 3 == 0:
            j //= 3
            h += 1
        u.append(u[-1] * j % (n + 1))
        v.append(v[-1] + h)
    return v, [pow(x, -1, n + 1) for x in u], u[-1]


def poly(s, D, X, F=None, jet=False):
    """Sum the numerator in Z/3^s first; in jet mode take coefficient of c4."""
    F = F or {}
    n = 3**s - 1
    v, u, uf = facts(s)
    out = defaultdict(int)
    L = tuple(F) + D + ((4,) if jet else ())
    for z in counts(3, s, L):
        if jet and z[-4] != 1:
            continue
        r = v[n] - sum(v[k] for k in z)
        if r >= s:
            continue
        c = (-1) ** (z[-3] + z[-2]) * uf * 3**r
        for i in z:
            c = c * u[i] % (n + 1)
        for i, d in enumerate(F):
            c *= F[d] ** z[i]
        out[z[len(F) : len(F) + len(D)]] += c
    m = 3 ** (s - 1)
    assert all(a % m == 0 for a in out.values())
    if X:
        return S.Poly.from_dict(
            {z: c // m for z, c in out.items() if c % (n + 1)}, *X, modulus=3
        ).as_expr()
    return out[()] // m % 3


def red(x, X):
    return S.Poly(x, *X, modulus=3).as_expr()


def chart_a():
    A = r, d, f, b, h, i, c = S.symbols("r d f b h i c")
    X = A + (S.Symbol("t"),)
    t = X[-1]
    D = (6, 12, 24, 28, 30, 36, 42)
    F = {4: 1, 8: -1}
    e = S.Symbol("e")
    assert poly(3, D + (18,), A + (e,), F) == -e

    def get(s):
        g = poly(s, D, A, F)
        return red(g.subs(f, f + b), A)

    P = get(4)
    assert (
        P
        == b**2 * d
        + b * d**3
        + d**3 * i
        - d**2 * f
        + d * h * r
        + f * i
        - h**2
        - i * r**2
    )
    Q = red(S.rem(get(5), P, h), A)
    assert S.degree(Q, c) <= 1
    U, V = Q.coeff(c), Q.subs(c, 0)
    assert red(V.subs({d: 0, h: 0, i: 0}) - b**4 * (f - r**2) ** 3 * r, A) == 0
    for x in A:
        assert (
            red(
                U.diff(x).subs({d: 0, h: 0, i: 0})
                + int(x == i) * (f - r**2) ** 3 * r**2,
                A,
            )
            == 0
        )
    fd = -(t**2) + b**2 / d + r * t + b * d

    def ci(g):
        return red((g.subs({i: 0, h: d * t, f: fd}) * d**3).expand(), X)

    T = (t - r) * b**2 / d - b * d * t
    B = b**2 - d * t**2
    K = (b - d**2) ** 3
    L = (r + t) ** 3
    G = K**2 - d**3 * L**2
    assert red(ci(V) - T * ci(U), X) == 0
    assert red(ci(U) / d + B * G - d**5 * (b * K - d**2 * t * L - d**5), X) == 0
    # Derivative along P=0 at i=0 with f eliminated.
    di = d**3 * ci(U.diff(i)) + d * (fd + d**3 - r**2) * ci(U.diff(f))
    assert (
        red(
            di
            + d**2 * (b**2 + b * d**2 + d * r * t - d * t**2) * G
            + d**9 * (K + r * L)
            - d**12,
            X,
        )
        == 0
    )
    print("a != 0")


def chart_b():
    A = u, e, f, h, i, c = S.symbols("u e f h i c")
    D = (10, 18, 24, 30, 36, 42)
    F = {14: 1}
    P = poly(4, D, A, F)
    assert P == e**2 * u**3 + e * u**2 - f + h * u**5 + i * u**3

    def elim(g):
        return red(S.rem(g, P, f), A)

    W = poly(5, D, A, F)
    Q = elim(W)
    J = elim(poly(5, D, A, F, True) + poly(4, D, A, F, True) * W.diff(f))
    assert S.degree(Q, c) <= 1 and S.degree(J, c) <= 1
    U, V = Q.coeff(c), Q.subs(c, 0)
    T = -(u**3 * e + u**2) * i
    assert red((U - (e - u**6) * (1 + u**9 * (i + e**2))).subs(h, 0), A) == 0
    assert red((V - T * U).subs(h, 0), A) == 0
    for g, z in [(U.diff(h), u**3), (J.coeff(c), u**7)]:
        assert red((g - z * (1 + i * u**9 + u**21)).subs({h: 0, e: u**6}), A) == 0
    print("a = 0, R != 0")


def chart_c():
    X = S.symbols("r d e f h i c l b")
    h, i, c = X[4:7]
    D = (6, 12, 18, 24, 30, 36, 42, 22, 28)
    for D0, X0, F in [(D, X, {10: 1}), (D + (16,), X + (S.Symbol("v"),), {})]:
        Q = poly(5, D0, X0, F)
        assert S.degree(Q, c) <= 1
    P = poly(4, D[:7], X[:7], {10: 1})
    Q = poly(5, D[:7], X[:7], {10: 1})
    assert P == h and Q.subs(h, 0) == i**2
    assert poly(4, D[:7], X[:7], {16: 1}) == -1
    print("R = 0")


def witness():
    for i in [0, 1]:
        F = {4: 1, 8: -1, 24: 1, 28: 1}
        if i:
            F[36] = 1
        assert [poly(s, (), (), F) for s in range(1, 7)] == [0] * 5 + [2 * i]
    print("74-input lower bound")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    chart_a()
    chart_b()
    chart_c()
    witness()
