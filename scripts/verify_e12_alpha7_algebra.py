#!/usr/bin/env python3
"""Exact certificate for the full quartic alpha_7 invariant algebra.

Let K = ker(d) in F_7[a0,...,a4], d(ai)=(i+1)*a(i+1).
The manuscript's all-degree Hermite theorem gives

  H_K(t) = ((1-t)^(-5) + (6+2*t+6*t**2)/(1-t**7))/7.

This script certifies thirty minimal algebra generators and generation in
every degree, not by extrapolating a finite window: a finitely generated
initial monomial algebra has exactly this rational Hilbert series.  It also
certifies that the full collision Hilbert ideal has colength 98.  The latter
uses only kernels through degree 11 and the top degree of the quotient.

The thirteen new non-Frobenius generators are explicit d**6(E**j*D**k),
normalized to leading coefficient one, where (A,B,C,D,E)=(a4,...,a0).
The existing fifteen low-degree representatives are preserved.  No full
defining relation ideal of K or of the integral automorphic ring is computed.
Python 3 and SymPy suffice; no numerical sampling is used.
"""
from collections import defaultdict
from itertools import combinations, product
from math import comb

import sympy as sp

import verify_e12_transfer_low_degree as low


NEW_TRANSFER_SEEDS = {
    7: ((2, 5), (4, 3), (5, 2)),
    8: ((3, 5), (4, 4), (5, 3), (6, 2)),
    9: ((4, 5), (5, 4), (6, 3)),
    10: ((5, 5), (6, 4)),
    11: ((6, 5),),
}
EXPECTED_GENERATOR_WEIGHTS = {
    1: (4,), 2: (20, 32), 3: (30, 48), 4: (58, 76),
    5: (74, 86, 92, 104), 6: (102, 114, 120, 132),
    7: (130, 142, 148, 154, 196), 8: (158, 164, 170, 176),
    9: (186, 192, 198), 10: (214, 220), 11: (242,), 12: (),
}
EXPECTED_H_NUMERATOR = {
    0: 1, 3: 2, 4: 2, 5: 4, 6: 3, 7: 3, 8: 4,
    9: 2, 10: 2, 13: 1,
}
# Coordinates are (A,B,C,D).  E**7 is a separate polynomial-axis generator.
# Every listed cone also includes powers of A, B**2, C**2, and D**6.
INITIAL_MODULE = (
    (0, 0, 0, 0), (0, 0, 3, 0), (0, 3, 0, 0),
    (0, 0, 2, 2), (0, 1, 3, 0),
    (0, 0, 1, 4), (0, 0, 3, 2), (0, 1, 2, 2), (0, 1, 4, 0),
    (0, 0, 2, 4), (0, 1, 1, 4), (0, 1, 3, 2),
    (0, 0, 0, 7), (0, 0, 1, 6), (0, 1, 0, 6), (0, 1, 2, 4),
    (0, 0, 0, 8), (0, 0, 1, 7), (0, 1, 0, 7), (0, 1, 1, 6),
    (0, 0, 0, 9), (0, 0, 1, 8), (0, 1, 0, 8), (0, 1, 1, 7),
    (0, 0, 0, 10), (0, 0, 1, 9), (0, 1, 0, 9), (0, 1, 1, 8),
    (0, 0, 0, 11), (0, 1, 0, 10), (0, 1, 1, 9),
    (0, 0, 1, 11), (0, 1, 0, 11), (0, 1, 1, 11),
)
AXIS_PERIODS = (1, 2, 2, 6)


def derivative(p):
    result = {}
    for exponent, coefficient in p.items():
        result = low.add(result, low.deriv_mod(exponent), coefficient)
    return result


def transfer_seed(j, k):
    """Return the monic mod-seven polynomial d**6(E**j*D**k)."""
    p = {(j, k, 0, 0, 0): 1}
    for _ in range(6):
        p = derivative(p)
    assert p and not derivative(p)
    scalar = pow(p[min(p)], -1, 7)
    return {e: scalar*c % 7 for e, c in p.items()}


def kernel_data(limit=12):
    return {m: low.symmetric_kernel(m) for m in range(limit + 1)}


def minimal_generators(kernels):
    """Preserve the old fifteen; add thirteen transfers, D**7, and E**7."""
    generators = []
    for m in range(1, 13):
        new_weights = []
        for d, basis_polys in kernels[m].items():
            products = {}
            for exponents in low.generator_monomials(generators, m, d):
                low.insert(products, low.eval_mon(generators, exponents))
            if m <= 6:
                candidates = [g for g in low.PREFERRED if g[:2] == (m, d)]
                # The same canonical kernel order is used by the earlier
                # low-degree certificate, fixing its x74,...,x132 choices.
                candidates += [(m, d, 'x'+str(4*m+6*d), p)
                               for p in basis_polys]
            else:
                candidates = [(m, d, 'x'+str(4*m+6*d), transfer_seed(j, k))
                              for j, k in NEW_TRANSFER_SEEDS.get(m, ())
                              if 4*j+3*k-6 == d]
                if m == 7 and d in (21, 28):
                    exponent = ((0, 7, 0, 0, 0) if d == 21
                                else (7, 0, 0, 0, 0))
                    candidates.append((m, d, 'D7' if d == 21 else 'E7',
                                       {exponent: 1}))
            for fm, fd, name, p in candidates:
                assert not derivative(p)
                assert all(sum(e) == fm and low.root_degree(e) == fd for e in p)
                if low.insert(products, p):
                    generators.append((fm, fd, name, p))
                    new_weights.append(4*fm+6*fd)
            assert len(products) == len(basis_polys), (m, d)
        assert tuple(new_weights) == EXPECTED_GENERATOR_WEIGHTS[m]
        # Independent check against the closed unigraded Hermite formula.
        correction = {0: 6, 1: 2, 2: 6}.get(m % 7, 0)
        dimension = (comb(m+4, 4)+correction)//7
        assert 7*dimension == comb(m+4, 4)+correction
        assert sum(map(len, kernels[m].values())) == dimension
    assert len(generators) == 30
    return generators


def residue(exponent):
    return tuple(a % period for a, period in zip(exponent, AXIS_PERIODS))


def dominates(lower, upper):
    return all(a <= b for a, b in zip(lower, upper))


def module_insert(basis, exponent):
    same_residue = [e for e in basis if residue(e) == residue(exponent)]
    if any(dominates(e, exponent) for e in same_residue):
        return False
    basis.difference_update(e for e in same_residue if dominates(exponent, e))
    basis.add(exponent)
    return True


def initial_semigroup(kernels):
    """Exact finite module closure, with no truncation in the closure step."""
    basis = {(0, 0, 0, 0)}
    input_leaders = []
    for m in range(1, 13):
        for basis_polys in kernels[m].values():
            echelon = {}
            for p in basis_polys:
                low.insert(echelon, p)
            for e in echelon:
                # Only E-free leaders are needed for this lower-bound algebra.
                if e[0]:
                    continue
                exponent = tuple(reversed(e[1:]))
                if module_insert(basis, exponent):
                    input_leaders.append(exponent)
        # All new terms remain products of actual leading monomials.  Axial
        # multiples are represented by each cone rather than enumerated.
        while True:
            old = set(basis)
            for e in old:
                for f in input_leaders:
                    module_insert(basis, tuple(a+b for a, b in zip(e, f)))
            if old == basis:
                break
    assert basis == set(INITIAL_MODULE) and len(basis) == 34
    # Check closure once more without mutating the certificate.
    for e in basis:
        for f in input_leaders:
            target = tuple(a+b for a, b in zip(e, f))
            assert any(residue(v) == residue(target) and dominates(v, target)
                       for v in basis)
    groups = defaultdict(list)
    for e in basis:
        groups[residue(e)].append(e)
    numerator = defaultdict(int)
    for exponents in groups.values():
        for n in range(1, len(exponents)+1):
            for subset in combinations(exponents, n):
                degree = sum(max(e[j] for e in subset) for j in range(4))
                numerator[degree] += (-1)**(n+1)
    numerator = {d: c for d, c in numerator.items() if c}
    assert numerator == EXPECTED_H_NUMERATOR
    t = sp.Symbol('t')
    h = sum(c*t**d for d, c in numerator.items())
    denominator = (1-t)*(1-t**2)**2*(1-t**6)*(1-t**7)
    hermite = ((1-t)**-5+(6+2*t+6*t**2)/(1-t**7))/7
    assert sp.cancel(h/denominator-hermite) == 0
    return h


def collision_hilbert_ideal(kernels, generators):
    A, B, C, D, E = reversed(low.a)
    by_weight = {4*m+6*d: p for m, d, _, p in generators}
    inputs = [low.expr(by_weight[w]) for w in (4, 20, 32, 48, 76, 104, 132, 196)]
    groebner = sp.groebner(inputs, *low.a, order='grevlex', modulus=7)
    expected = sp.groebner([A, B**2, C**2-3*B*D, B*C*D, B*D**3,
                            C*D**4, D**6, E**7],
                           *low.a, order='grevlex', modulus=7)
    assert list(groebner) == list(expected)
    leaders = [p.LM(order=groebner.order).exponents for p in groebner.polys]
    standard = [e for e in product(range(7), range(6), range(2), range(2), range(1))
                if not any(dominates(lm, e) for lm in leaders)]
    assert len(standard) == 98 and max(map(sum, standard)) == 11
    for m in range(1, 12):
        for polynomials in kernels[m].values():
            for p in polynomials:
                assert groebner.reduce(low.expr(p))[1] == 0
    # Higher homogeneous polynomials, and hence all higher invariants, already
    # lie in the ideal because the quotient's top f-degree is eleven.
    assert max(low.root_degree(e) for e in standard) == 39
    return groebner


def main():
    kernels = kernel_data()
    generators = minimal_generators(kernels)
    print('PASS: all kernels and product ranks through f-degree 12; exactly 30 minimal generators.')
    for m, weights in EXPECTED_GENERATOR_WEIGHTS.items():
        if weights:
            print('GENERATORS', m, weights)
    numerator = initial_semigroup(kernels)
    print('PASS: 34-cone initial semigroup; exact full rational Hilbert-series equality.')
    print('HILBERT_NUMERATOR', numerator)
    collision_hilbert_ideal(kernels, generators)
    print('PASS: full collision Hilbert ideal, 98 standard monomials, top f-degree 11.')
    assert max(m for m, _, _, _ in generators) == 11
    assert max(d for _, d, _, _ in generators) == 33
    assert max(4*m+6*d for m, d, _, _ in generators) == 242
    print('Global K generation uses the manuscript\'s all-degree Hermite Hilbert theorem.')
    print('No full defining relation ideal or integral coefficient lifts beyond the existing formulas are computed.')


if __name__ == '__main__':
    main()
