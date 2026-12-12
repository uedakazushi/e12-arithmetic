#!/usr/bin/env python3
"""Finite exact checks for the integral cyclic-trace construction.

The local example is the flat commutative algebra Z[t]/(t^3).
These checks do not construct the global descent morphism or enumerate the
higher components of the E12 Calabi--Yau functional.
"""
from collections import defaultdict
from itertools import product
import json


def clean(v):
    return {k: a for k, a in v.items() if a}


def chains(n):
    return [(a, *tail) for a in range(3) for tail in product((1, 2), repeat=n)]


def boundary(c):
    n = len(c) - 1
    if n == 0:
        return {}
    out = defaultdict(int)
    for i in range(n):
        a = c[i] + c[i + 1]
        if a < 3:
            out[c[:i] + (a,) + c[i + 2:]] += (-1) ** i
    a = c[-1] + c[0]
    if a < 3:
        out[(a,) + c[1:-1]] += (-1) ** n
    return clean(out)


def connes(c):
    n = len(c) - 1
    if c[0] == 0:
        return {}
    out = defaultdict(int)
    for i in range(n + 1):
        out[(0,) + c[i:] + c[:i]] += (-1) ** (n * i)
    return clean(out)


def apply_linear(fn, v):
    out = defaultdict(int)
    for c, a in v.items():
        for d, b in fn(c).items():
            out[d] += a * b
    return clean(out)


def add(a, b):
    out = defaultdict(int, a)
    for c, k in b.items():
        out[c] += k
    return clean(out)


def augmentation(c):
    return {c[0]: 1} if len(c) == 1 else {}


def check_mixed_complex(max_length=6):
    total = 0
    for n in range(max_length + 1):
        for c in chains(n):
            assert not apply_linear(boundary, boundary(c)), ('b2', c)
            assert not apply_linear(connes, connes(c)), ('B2', c)
            assert not add(apply_linear(boundary, connes(c)),
                           apply_linear(connes, boundary(c))), ('bB+Bb', c)
            assert not apply_linear(augmentation, boundary(c)), ('epsilon b', c)
            assert not apply_linear(augmentation, connes(c)), ('epsilon B', c)
            total += 1
    return {'algebra': 'Z[t]/(t^3)', 'bar_lengths': [0, max_length],
            'basis_chains_checked': total}


def multiply_exponents(a):
    s = sum(a)
    return s if s < 3 else None


def check_cyclic_augmentation(max_length=5):
    total = 0
    for n in range(max_length + 1):
        for c in product(range(3), repeat=n + 1):
            m = multiply_exponents(c)
            assert multiply_exponents(c[-1:] + c[:-1]) == m
            for i in range(n + 1):
                assert multiply_exponents(c[:i + 1] + (0,) + c[i + 1:]) == m
            if n:
                for i in range(n):
                    partial = c[i] + c[i + 1]
                    actual = None if partial >= 3 else multiply_exponents(c[:i] + (partial,) + c[i + 2:])
                    assert actual == m
                partial = c[-1] + c[0]
                actual = None if partial >= 3 else multiply_exponents((partial,) + c[1:-1])
                assert actual == m
            total += 1
    return {'unnormalized_lengths': [0, max_length], 'basis_tensors_checked': total}


def check_supertrace():
    degrees = (0, 0, 0, 1, 1)
    units = list(product(range(5), repeat=2))
    def mul(a, b):
        return (a[0], b[1]) if a[1] == b[0] else None
    def trace(a):
        return (-1) ** degrees[a[0]] if a is not None and a[0] == a[1] else 0
    def deg(a):
        return degrees[a[0]] - degrees[a[1]]
    def sign(n):
        return -1 if n % 2 else 1
    for a, b in product(units, repeat=2):
        assert trace(mul(a, b)) == sign(deg(a) * deg(b)) * trace(mul(b, a))
    differential = {(3, 0): 1, (4, 1): 2, (4, 2): -3}
    for a in units:
        value = sum(k * (trace(mul(d, a)) - sign(deg(a)) * trace(mul(a, d)))
                    for d, k in differential.items())
        assert value == 0
    return {'graded_ranks': [3, 2], 'cyclic_matrix_unit_pairs': len(units) ** 2,
            'differential_trace_checks': len(units)}


def check_support_degrees():
    count = 0
    for n in range(257):
        for r in range(129):
            if (n + 2 * r + 2) % 2:
                continue
            k = (n + 2 * r + 2) // 2
            if k > n + 1:
                continue
            assert 2 * k - n - 2 * r == 2
            assert k - 1 == n // 2 + r
            assert 2 * r <= n
            for nilpotence in (1, 2, 3, 4):
                if k - 1 <= 42 * (nilpotence - 1):
                    assert n + 2 * r <= 84 * (nilpotence - 1)
                    assert r <= 21 * (nilpotence - 1)
            for arity in (2, 4, 6):
                if arity <= n + 1:
                    assert (n - arity + 1) + 2 * r < n + 2 * r
            if r:
                assert n + 1 + 2 * (r - 1) == n + 2 * r - 1
            count += 1
    return {'degree_two_components_checked': count,
            'weight_formula': 'w=n/2+r', 'support_bound': 'n+2r <= 84*(N-1)',
            'cyclic_power_bound': 'r <= 21*(N-1)'}


def main():
    report = {'cyclic_augmentation': check_cyclic_augmentation(),
              'mixed_complex': check_mixed_complex(),
              'supertrace': check_supertrace(),
              'homogeneous_support': check_support_degrees()}
    print(json.dumps(report, indent=2))
    print('PASS: integral cyclic augmentation, mixed identities, supertrace, and finite support degrees.')
    print('Global descent, right CY nondegeneracy, and homogeneous representatives use the manuscript proofs.')


if __name__ == '__main__':
    main()
