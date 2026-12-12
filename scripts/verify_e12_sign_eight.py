#!/usr/bin/env python3
"""Check the 24 words in the eight-lift test on the integral exterior algebra.

A mask s=1,...,15 denotes a sorted exterior monomial (w,x,y,z use
successive bits). The source label determines the target and Tate exponent.
The script tests every possible H^3 coefficient in the relevant functor
equation by treating them as independent formal variables. No Floer counts.
"""
from collections import Counter
from itertools import permutations, product

WEIGHTS = (1, 6, 14, 21)
W, X, Y, Z = (1, 2, 4, 8)
LABELS = {0, 1, 6, 7, 14, 15, 20, 21}


def weight(s):
    return sum(q for i, q in enumerate(WEIGHTS) if s & (1 << i))


def target(j, s):
    return (j + weight(s)) % 42


def degree(j, s):
    return s.bit_count() - 2 * ((j + weight(s)) // 42)


def parity(n):
    return -1 if n % 2 else 1


def ordered_sign(s, t):
    return parity(sum((s >> i & 1) * (t >> k & 1)
                      for i in range(4) for k in range(i)))


def exterior(*args):
    s, v = 0, 1
    for t in args:
        if s & t:
            return 0
        v *= ordered_sign(s, t)
        s |= t
    return v


def binary(s, t):
    return parity(s.bit_count()) * exterior(s, t)


def four(inputs):
    rest, value = [], -1
    for s, i in zip(inputs, (X, W, Y, Z)):
        if not s & i:
            return 0
        rest.append(s ^ i)
        value *= ordered_sign(i, s)
    return value * exterior(*rest)


def path(j, inputs):
    total = 0
    for s in inputs:
        total += degree(j, s)
        j = target(j, s)
        assert j in LABELS
    return j, total


def outputs(j, inputs, k):
    dest, n = path(j, inputs)
    return tuple(t for t in range(16)
                 if target(j, t) == dest and degree(j, t) == n + k)


def boundary(p, wanted):
    a, b, c, d = p
    # H^3(a,b,c) is a cochain of degree -2. All degree-compatible
    # output coefficients are enumerated, including exceptional weights.
    for q in outputs(0, p[:-1], -2):
        if q | d == wanted:
            yield (0, p[:-1], q), binary(q, d)
    for q in outputs(weight(a), p[1:], -2):
        if a | q == wanted:
            yield (weight(a), p[1:], q), binary(a, q)
    sigma = -1
    for i in range(3):
        z, t = p[i:i+2]
        if not z & t:
            new = p[:i] + (z | t,) + p[i+2:]
            assert wanted in outputs(0, new, -2)
            yield (0, new, wanted), sigma * binary(z, t)
        sigma *= parity(z.bit_count() - 1)


def verify():
    for dw, dx, dy in product(range(-1, 3), repeat=3):
        assert 20*dw + 15*dx + 7*dy != 21
    formal = Counter()
    total = 0
    nonzero = []
    for u, v, r in permutations((W, X, Y)):
        for row, inputs, prefix, factor in (
            ("A", (u, v, r, Z), 4, 1),
            ("B", (u, v, r | Z, r), 3, -1),
            ("C", (u, v | r | Z, v, r), 2, 1),
            ("D", (Z, u | v | r, u, v), 2, -1),
        ):
            assert path(0, inputs[:prefix]) == (0, 2)
            j = 0
            for s in inputs:
                assert outputs(j, (s,), 0) == (s,)
                j = target(j, s)
            wanted, = outputs(0, inputs, -2)
            denom = exterior(*inputs[:prefix]) * exterior(*inputs[prefix:])
            assert abs(denom) == 1
            multiplier = factor * exterior(u, v, r) * denom
            for key, value in boundary(inputs, wanted):
                formal[key] += value * multiplier
            contribution = four(inputs) * multiplier
            if contribution:
                nonzero.append((row, inputs))
            total += contribution
    assert nonzero == [("A", (X, W, Y, Z))]
    assert total == -1
    assert not any(formal.values())
    print("24 words, all H^3 coefficients cancel, L(h_Tate) = -1")


if __name__ == "__main__":
    verify()
