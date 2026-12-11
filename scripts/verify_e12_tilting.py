#!/usr/bin/env python3
"""Exact character certificates for the low-f tilting argument, p=7.

The module-theoretic inputs are Doty--Henke, Lemmas 1.1 and 1.4,
and integral tilting reduction/tensor closure in Heidersdorf--Wenzl.
This script checks the finite integer character identities and explicit
quartic invariants. It does not substitute for these representation theorems.
"""
from collections import Counter
from functools import lru_cache
from math import comb
import sympy as sp


def multiply(left, right):
    out = Counter()
    for i, a in left.items():
        for j, b in right.items():
            out[i + j] += a * b
    return out


def weyl(n):
    return Counter({i: 1 for i in range(-n, n + 1, 2)})


@lru_cache(None)
def tilting(n):
    if n <= 6:
        return weyl(n)
    if n <= 12:
        return weyl(n) + weyl(12 - n)
    a = 6 + (n - 6) % 7
    b = (n - a) // 7
    return multiply(tilting(a), Counter({7 * i: v for i, v in tilting(b).items()}))


def decompose(character):
    work, out = character.copy(), Counter()
    while work:
        n = max(work)
        coefficient = work[n]
        assert n >= 0 and coefficient > 0
        out[n] += coefficient
        for weight, value in tilting(n).items():
            work[weight] -= coefficient * value
        assert all(v >= 0 for v in work.values())
        work += Counter()
    return out


def symmetric_quartic(m):
    coefficients = {(0, 0): 1}
    for weight in [-4, -2, 0, 2, 4]:
        nxt = Counter()
        for (degree, exponent), value in coefficients.items():
            for j in range(m - degree + 1):
                nxt[degree + j, exponent + weight * j] += value
        coefficients = nxt
    return Counter({w: v for (d, w), v in coefficients.items() if d == m})


EXPECTED_DECOMPOSITIONS = {
    1: {4: 1},
    2: {8: 1, 0: 1},
    3: {12: 1, 8: 1, 6: 1},
    4: {16: 1, 12: 1, 8: 2},
    5: {20: 1, 16: 1, 14: 1, 12: 1, 8: 2, 6: 1},
    6: {24: 1, 20: 1, 18: 1, 16: 1, 14: 1, 12: 2, 8: 2, 6: 1},
}
EXPECTED_TRANSFER = {
    3: {12: 1, 24: 1, 30: 1, 36: 1, 48: 1},
    4: {16: 1, 28: 1, 34: 1, 40: 2, 52: 2, 58: 1, 64: 1, 76: 1},
    5: {20: 1, 32: 1, 38: 1, 44: 2, 50: 1, 56: 2, 62: 2, 68: 2,
        74: 1, 80: 2, 86: 1, 92: 1, 104: 1},
    6: {24: 1, 36: 1, 42: 1, 48: 2, 54: 1, 60: 3, 66: 2, 72: 3,
        78: 2, 84: 3, 90: 2, 96: 3, 102: 1, 108: 2, 114: 1, 120: 1, 132: 1},
}


def main():
    decompositions = {}
    for m in range(1, 7):
        character = symmetric_quartic(m)
        decompositions[m] = decompose(character)
        assert decompositions[m] == EXPECTED_DECOMPOSITIONS[m]
        assert sum(character.values()) == comb(m + 4, 4)
        if m >= 3:
            assert min(decompositions[m]) >= 6
    h = {6: Counter({0: 1})}
    for n in range(8, 25, 2):
        tensor = decompose(multiply(tilting(6), tilting(n - 6)))
        assert min(tensor) >= 6 and tensor[n] == 1
        value = Counter({(n - 6 - w) // 2: v for w, v in tilting(n - 6).items()})
        for lower, count in tensor.items():
            if lower == n:
                continue
            for degree, multiplicity in h[lower].items():
                value[degree + (n - lower) // 2] -= count * multiplicity
        assert all(v >= 0 for v in value.values())
        h[n] = value + Counter()
        assert 7 * sum(h[n].values()) == sum(tilting(n).values())
    for m in range(3, 7):
        transfer = Counter()
        for n, count in decompositions[m].items():
            for degree, multiplicity in h[n].items():
                weight = 4 * m + 6 * (degree + (4 * m - n) // 2)
                transfer[weight] += count * multiplicity
        assert transfer == EXPECTED_TRANSFER[m]
        assert max(transfer) < 252
        print(f"m={m}: H1 vanishing character certificate; transfer dimension "
              f"{sum(transfer.values())}, weights {sorted(transfer.items())}")

    a = sp.symbols('a0:5')
    s = sp.symbols('s')
    translated = {a[i]: sum(comb(j, i) * a[j] * s ** (j - i) for j in range(i, 5))
                  for i in range(5)}
    invariant_i = 12 * a[0] * a[4] - 3 * a[1] * a[3] + a[2] ** 2
    invariant_k = 3 * a[3] ** 2 - 8 * a[4] * a[2]
    omega = a[3] ** 3 - 4 * a[4] * a[3] * a[2] + 8 * a[4] ** 2 * a[1]
    invariant_j = (72 * a[0] * a[2] * a[4] + 9 * a[1] * a[2] * a[3]
                   - 27 * a[0] * a[3] ** 2 - 27 * a[1] ** 2 * a[4] - 2 * a[2] ** 3)
    cubic = [a[4] ** 3, a[4] * invariant_k, omega, a[4] * invariant_i, invariant_j]
    for polynomial, weight in zip(cubic, [12, 24, 30, 36, 48]):
        assert sp.expand(polynomial.xreplace(translated) - polynomial) == 0
        terms = sp.Poly(polynomial, *a).terms()
        assert all(sum(mon) == 3 for mon, coefficient in terms)
        assert all(sum(exponent * (28 - 6 * i) for i, exponent in enumerate(mon)) == weight
                   for mon, coefficient in terms)
        assert any(int(coefficient) % 7 for mon, coefficient in terms)
    low = {1: {4}, 2: {8, 20, 32}, 3: {12, 24, 30, 36, 48}}
    products = {x + y for m in [1, 2, 3] for x in low[m] for y in low[4 - m]}
    assert products == {16, 28, 34, 40, 52, 64}
    assert {58, 76}.isdisjoint(products)
    print('PASS: all integer character identities, cubic transfer representatives, '
          'and mandatory mixed directions (f-degree 4, weights 58 and 76).')


if __name__ == '__main__':
    main()
