#!/usr/bin/env python3
"""Finite integer tests for the E12 formal Brauer coordinate.

The ten exponents correspond to G0,...,G6,D0,E0,H0.  All polynomial
operations discard only total degrees > 3 in these ten variables.
This is a finite check, not a proof of integrality or a computation of
the full K3 crystal. Python standard library only.
"""
from itertools import combinations_with_replacement
from math import comb, factorial, prod

DEGREE = 3
T_ORDER = 49
VARS = 10
ZERO = (0,) * VARS
ONE = {ZERO: 1}
G6 = (0,) * 6 + (1, 0, 0, 0)
# Polynomial exponents of x,y,z after w=1, before division by xyz.
BOUNDARY = [(j, 0, 0) for j in range(7)] + [(0, 1, 0), (0, 2, 0), (0, 0, 1)]
VERTICES = [(0, 0, 2), (0, 3, 0), (7, 0, 0)]


def multi_indices():
    for d in range(DEGREE+1):
        for indices in combinations_with_replacement(range(VARS), d):
            yield tuple(indices.count(j) for j in range(VARS))


keys = list(multi_indices())
assert len(keys) == comb(DEGREE + VARS, VARS)
products = [(a, b, tuple(i+j for i, j in zip(a, b)))
            for a in keys for b in keys if sum(a) + sum(b) <= DEGREE]


def add_into(poly, other, sign=1):
    for k, v in other.items():
        poly[k] = poly.get(k, 0) + sign*v


def mul(a, b):
    out = {}
    for i, j, k in products:
        if i in a and j in b:
            out[k] = out.get(k, 0) + a[i]*b[j]
    return out


def frobenius(poly, p):
    return {tuple(p*i for i in k): v for k, v in poly.items()
            if p*sum(k) <= DEGREE}


def check_mod(a, b, modulus):
    assert all((a.get(k, 0)-b.get(k, 0)) % modulus == 0 for k in keys)


def coefficient(k):
    # Solve 7c + X = 3b + Y = 2a + Z = a+b+c+sum(k) = m.
    # The inverse of 1-1/2-1/3-1/7 is exactly 42.
    x, y, z = (sum(e*n for e, n in zip(row, k)) for row in zip(*BOUNDARY))
    m = 42*sum(k) - 6*x - 14*y - 21*z
    counts = ((m-z)//2, (m-y)//3, (m-x)//7, *k)
    assert min(counts) >= 0 and sum(counts) == m
    for row in zip(*(VERTICES+BOUNDARY)):
        assert sum(u*v for u, v in zip(row, counts)) == m
    coeff, rem = divmod(factorial(m), prod(factorial(i) for i in counts))
    assert rem == 0
    return m, coeff


data = {k: coefficient(k) for k in keys}
assert data[G6] == (6, 60)
assert max(m for m, _ in data.values()) == 126
tau = {k: c for k, (_, c) in data.items()}
tau_inv = ONE.copy()
for k in keys[1:]:
    tau_inv[k] = -sum(tau[i]*tau_inv[j] for i, j, q in products
                      if q == k and i != ZERO)
assert all(v == int(k == ZERO) for k, v in mul(tau, tau_inv).items())


def B(n):
    return {k: (-1)**m * comb(n-1, m) * c for k, (m, c) in data.items() if m < n}


def test_hasse():
    for p in (2, 3, 5, 7):
        expected = {ZERO: 1, G6: 4} if p == 7 else ONE
        check_mod(B(p), expected, p)
    for p, bound in [(2, 7), (3, 5), (5, 4), (7, 3), (11, 2), (13, 2)]:
        for s in range(1, bound+1):
            check_mod(mul(B(p**s), frobenius(tau, p)),
                      mul(tau, frobenius(B(p**(s-1)), p)), p**s)
        print(f"p={p}: period congruences through p^{bound}")


def test_integrality():
    # E(0)=1, t E' = E sum_{j>=1} (B_j/tau) t^j.
    scaled = [None] + [mul(B(n), tau_inv) for n in range(1, T_ORDER+1)]
    E = [ONE]
    for n in range(1, T_ORDER+1):
        derivative = {}
        for j in range(1, n+1):
            add_into(derivative, mul(E[n-j], scaled[j]))
        assert all(v % n == 0 for v in derivative.values())
        E.append({k: v//n for k, v in derivative.items()})
        assert E[n][ZERO] == 1
    assert E[1] == tau_inv and E[1][G6] == -60 and E[7][G6] == -147
    print(f"E(t): {len(keys)} monomials per order, t^0 through t^{T_ORDER}")
    print("[G6*t] E = -60, [G6*t^7] E = -147")


if __name__ == "__main__":
    test_hasse()
    test_integrality()
