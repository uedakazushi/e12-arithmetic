#!/usr/bin/env python3
"""Exact full-coefficient certificates for a smaller mixed trace source.

Verifies the 98 quartic module representatives by finite-field polynomial
division. The global module spanning theorem uses graded division/Nakayama.
No full invariant-ring relation kernel or minimal generating set is computed.
"""
from itertools import product
from math import ceil
import sympy as sp
from verify_e12_transfer_low_degree import a, b, K, I, J, V
from verify_e12_transfer_lifts import residue, transfer_lifts
from verify_e12_trace_reduction import ROOT_STAIRCASE, root_degree, PARAMETER_INPUTS, EXTRA_INPUTS, denominator_bound

A, B, C, D, E = reversed(a)
QUARTIC_LIMITS = {(0, 0): 5, (0, 1): 3, (1, 0): 2, (1, 1): 0}


def coefficientwise_remainder(q, groebner):
    """Retain every septic coefficient when reducing in quartic variables."""
    result = 0
    for exponents, coefficient in sp.Poly(q, *b).terms():
        reduced_coeff = sum(residue(c) * sp.prod(x**e for x, e in zip(a, mon))
                            for mon, c in sp.Poly(coefficient, *a).terms())
        remainder = groebner.reduce(reduced_coeff)[1]
        result += remainder * sp.prod(x**e for x, e in zip(b, exponents))
    return sp.expand(result)


def quartic_monomials():
    """Exponents in order (u0,u1,u2,u3,u4)."""
    return [(e, d, c, bb, 0)
            for (bb, c), top in QUARTIC_LIMITS.items()
            for d in range(top + 1) for e in range(7)]


def main():
    g0 = sp.groebner([A, K, I, J], *a, order='grevlex', modulus=7)
    assert list(g0) == [B*C*D, C**2-3*B*D, B**2, A]
    assert coefficientwise_remainder(V, g0) == B*D**3
    g1 = sp.groebner([*g0, B*D**3], *a, order='grevlex', modulus=7)
    lifts = transfer_lifts()
    assert coefficientwise_remainder(lifts['X104'], g1) == 2*C*D**4
    g2 = sp.groebner([*g1, C*D**4], *a, order='grevlex', modulus=7)
    assert coefficientwise_remainder(lifts['X132'], g2) == -3*D**6
    g3 = sp.groebner([*g2, D**6, E**7], *a, order='grevlex', modulus=7)
    leading = {p.LM(order=g3.order).exponents for p in g3.polys}
    expected = {
        (0,0,0,0,1), (0,0,0,2,0), (0,0,2,0,0),
        (0,1,1,1,0), (0,3,0,1,0), (0,4,1,0,0),
        (0,6,0,0,0), (7,0,0,0,0),
    }
    assert leading == expected
    standard = [e for e in product(range(7), range(6), range(2), range(2), range(1))
                if not any(all(x >= y for x, y in zip(e, lm)) for lm in leading)]
    quartic = quartic_monomials()
    assert set(standard) == set(quartic) and len(quartic) == 98
    pure_count = len(ROOT_STAIRCASE)
    pure_top = max(map(root_degree, ROOT_STAIRCASE))
    weight = 6*pure_top + max(sum((28-6*i)*e[i] for i in range(5)) for e in quartic)
    root = pure_top + max(sum((4-i)*e[i] for i in range(5)) for e in quartic)
    ordinary = pure_top + max(sum((5-i)*e[i] for i in range(5)) for e in quartic)
    module_count = pure_count * len(quartic)
    parameter_count = len(PARAMETER_INPUTS) + len(EXTRA_INPUTS) + 1 + 8
    source_count = parameter_count + 11 + module_count - 1
    assert (pure_count, pure_top, parameter_count) == (315, 61, 24)
    assert (module_count, source_count, weight, root, ordinary) == (30870, 30904, 644, 100, 111)
    assert ceil(ordinary**2/2 + ordinary) == 6272
    max_trace_denominator = max(map(denominator_bound, ROOT_STAIRCASE)) + max(sum((4-i)*e[i] for i in range(5)) for e in quartic)
    assert max_trace_denominator == 88
    assert max(map(sum, quartic)) == 11
    print('PASS: full mod-seven polynomial reductions including every septic coefficient.')
    print('PASS: eight leading monomials, exactly 98 quartic module representatives.')
    print('PASS: module 30870, source 30904, weight 644, auxiliary 100, ordinary 111.')
    print('PASS: trace-source denominator bound 88 and relation-lift bound 88D+1.')
    print('The source relation kernel and minimal generating set were not computed.')


if __name__ == '__main__':
    main()
