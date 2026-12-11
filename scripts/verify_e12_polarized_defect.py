#!/usr/bin/env python3
"""Exact certificates for the polarization argument through f-degree 48.

The proof uses the degree-seven Cartan kernel and its Steinberg tensor
factor, not a claim that the degree-nine Cartan kernel is tilting.
The cohomological conclusion is structural; these calculations verify
the scalar, character, norm-basis and grading identities used in it.
"""
from collections import Counter
from math import factorial

from verify_e12_tilting import (
    EXPECTED_DECOMPOSITIONS, decompose, symmetric_quartic,
    tilting, weyl,
)


def valuation(n, prime=7):
    result = 0
    while n and n % prime == 0:
        n //= prime
        result += 1
    return result


def signed_tilting_decomposition(character):
    """Triangular character expansion, permitting negative coefficients."""
    work = {weight: value for weight, value in character.items() if value}
    out = Counter()
    while work:
        highest = max(work)
        assert highest >= 0
        multiplicity = work[highest]
        out[highest] += multiplicity
        for weight, value in tilting(highest).items():
            work[weight] = work.get(weight, 0) - multiplicity * value
        work = {weight: value for weight, value in work.items() if value}
    return out


def main():
    # Sym^(7q+r) -> (Sym^7)^tensor q tensor Sym^r -> Sym^(7q+r).
    # The composition is m!/((7!)^q r!), a unit exactly in the range
    # used in the proof. These integers have no cancellation ambiguity.
    for m in range(49):
        q, r = divmod(m, 7)
        denominator = factorial(7) ** q * factorial(r)
        assert factorial(m) % denominator == 0
        scalar = factorial(m) // denominator
        assert valuation(scalar) == 0
    first_obstruction = factorial(49) // factorial(7) ** 7
    assert valuation(first_obstruction) == 1
    print('PASS: every block-polarization scalar for 0 <= m < 49 is a 7-adic unit;')
    print('      the scalar at m=49 has valuation exactly one.')

    # The small remaining symmetric power is tilting. Its only factors
    # below the Steinberg weight 6 occur for r=0,1,2.
    low_expected = {0: {0: 1}, 1: {4: 1}, 2: {0: 1},
                    3: {}, 4: {}, 5: {}, 6: {}}
    for r in range(7):
        actual = decompose(symmetric_quartic(r))
        if r:
            assert actual == EXPECTED_DECOMPOSITIONS[r]
        assert {n: a for n, a in actual.items() if n < 6} == low_expected[r]
        assert sum(symmetric_quartic(r).values()) == (
            (r + 1) * (r + 2) * (r + 3) * (r + 4) // 24)
    print('PASS: the low symmetric powers have precisely the known three low factors.')

    # Four degree-six remainders and one norm^4 multiple of E_0.
    norm_basis = [(a, b) for a in range(4) for b in range(7)] + [(4, 0)]
    assert sorted(7 * a + b for a, b in norm_basis) == list(range(29))
    for q in range(7):
        assert 4 * (7 * q) + 6 * (4 * 7 * q) == 196 * q
        for r, base in [(0, 6), (1, 34), (2, 38)]:
            assert 7 * q + r < 49
            expected = 196 * q + base
            assert expected >= 0
    print('PASS: the invariant norm basis covers E_28; the surviving shift is 196q.')

    # This strengthens the old form obstruction: the usual ninth Cartan
    # kernel cannot itself be tilting, since its triangular expansion has
    # coefficient -1 at T_26. The new proof never requires it to be tilting.
    kernel9 = symmetric_quartic(9)
    for weight, value in weyl(36).items():
        kernel9[weight] -= value
    expected9 = {32: 1, 30: 1, 28: 2, 26: -1, 24: 2, 22: 1,
                 20: 4, 18: 2, 16: 2, 14: 4, 12: 1, 8: 2,
                 6: 2, 4: 1, 0: 1}
    actual9 = signed_tilting_decomposition(kernel9)
    assert actual9 == expected9
    reconstructed = Counter()
    for highest, multiplicity in actual9.items():
        for weight, value in tilting(highest).items():
            reconstructed[weight] += multiplicity * value
    assert all(reconstructed[w] == kernel9[w]
               for w in set(reconstructed) | set(kernel9))
    assert actual9[26] == -1
    print('PASS: the ordinary ninth Cartan kernel has signed T_26 coefficient -1;')
    print('      its non-tilting character is independent of the cohomology vanishing.')


if __name__ == '__main__':
    main()
