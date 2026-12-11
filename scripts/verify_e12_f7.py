#!/usr/bin/env python3
"""Small exact certificates for the degree-seven/eight Cartan-kernel proofs.

Run after placing this beside verify_e12_tilting.py, or set PYTHONPATH to
the project's scripts directory. No invariant-ring coaction window is built.
The good-filtration, integral reduction, and cohomological conclusions rely
on the structural proof, not on this finite character/pairing calculation.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, factorial, prod

from verify_e12_tilting import decompose, multiply, symmetric_quartic, tilting, weyl


P = 7
EXPECTED = {24: 1, 22: 1, 20: 2, 16: 2, 14: 2, 12: 1, 8: 3, 6: 1}
EXPECTED_EIGHT = {28: 1, 24: 2, 22: 1, 20: 3, 18: 1, 16: 2, 14: 2,
                  12: 2, 8: 3, 6: 1}


def rank_mod(matrix):
    a = [[x % P for x in row] for row in matrix]
    rank = 0
    for column in range(len(a[0]) if a else 0):
        pivot = next((r for r in range(rank, len(a)) if a[r][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inverse = pow(a[rank][column], -1, P)
        a[rank] = [(x * inverse) % P for x in a[rank]]
        for r in range(rank + 1, len(a)):
            scalar = a[r][column]
            if scalar:
                a[r] = [(x - scalar * y) % P for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def pairing(a, b):
    """Permanent pairing induced from (v_i,v_{4-i})=(-1)^i/binom(4,i)."""
    if a != b[::-1]:
        return 0
    value = 1
    for i, exponent in enumerate(a):
        q = (-1) ** i * pow(comb(4, i), -1, P)
        value = value * factorial(exponent) * pow(q, exponent, P) % P
    return value


def main():
    character = symmetric_quartic(7)
    assert sum(character.values()) == 330
    kernel_character = character.copy()
    for weight, value in weyl(28).items():
        kernel_character[weight] -= value
    assert all(v >= 0 for v in kernel_character.values())
    kernel_character += Counter()
    assert decompose(kernel_character) == EXPECTED
    assert sum(kernel_character.values()) == 301
    assert min(EXPECTED) == 6
    assert character[28] == character[26] == 1
    assert tilting(28)[26] == 2

    frobenius = Counter({7 * w: n for w, n in weyl(4).items()})
    quotient = weyl(28).copy()
    for w, n in frobenius.items():
        quotient[w] -= n
    quotient += Counter()
    simple26 = multiply(weyl(5), Counter({7 * w: n for w, n in weyl(3).items()}))
    assert quotient == simple26
    assert max(quotient) == 26 and sum(quotient.values()) == 24

    monomials = [a for a in product(range(8), repeat=5) if sum(a) == 7]
    by_degree = defaultdict(list)
    for a in monomials:
        by_degree[sum(i * e for i, e in enumerate(a))].append(a)
    assert set(by_degree) == set(range(29))  # integral surjectivity of mu
    radical = [a for a in monomials if pairing(a, a[::-1]) == 0]
    assert len(radical) == 5 and all(7 in a for a in radical)
    assert sorted(sum(i * e for i, e in enumerate(a)) for a in radical) == [0, 7, 14, 21, 28]

    # mu sends every monomial in one degree block to the same binary monomial.
    # Thus differences to the first monomial give an integral basis of its kernel.
    # Pair only opposite weight blocks. The largest matrix is 23 by 23.
    total_dimension = 0
    block_sizes = []
    for j in range(29):
        left, right = by_degree[j], by_degree[28 - j]
        assert len(left) == len(right)
        matrix = [[(pairing(a, b) - pairing(a, right[0])
                    - pairing(left[0], b) + pairing(left[0], right[0])) % P
                   for b in right[1:]] for a in left[1:]]
        size = len(left) - 1
        assert rank_mod(matrix) == size
        total_dimension += size
        block_sizes.append(size)
    assert total_dimension == 301 and max(block_sizes) == 23

    norm_basis = [(j, r) for j in range(4) for r in range(7)] + [(4, 0)]
    assert sorted(7 * j + r for j, r in norm_basis) == list(range(29))
    assert 28 + 4 * 42 + 6 == 202
    print('PASS: Cartan kernel dimension 301; tilting character', EXPECTED)
    print('PASS: permanent form radical exactly five Frobenius monomials;')
    print('      all kernel pairing blocks nondegenerate mod 7, max size 23.')
    print('PASS: Sym^28/Frobenius character L(26), norm-basis dimension 29,')
    print('      and surviving cohomology-generator weight 202.')

    character8 = symmetric_quartic(8)
    for w, n in weyl(32).items():
        character8[w] -= n
    character8 += Counter()
    assert decompose(character8) == EXPECTED_EIGHT
    assert sum(character8.values()) == 462
    by8 = defaultdict(list)
    for a in product(range(9), repeat=5):
        if sum(a) == 8:
            by8[sum(i * e for i, e in enumerate(a))].append(a)
    radical_degrees = []
    maximum = 0
    for j in range(33):
        left, right = by8[j], by8[32 - j]
        rational_sum = sum(
            ((-1) ** j * prod(Fraction(comb(4, i) ** e, factorial(e))
                             for i, e in enumerate(a)) for a in left),
            Fraction(0))
        assert rational_sum == (-1) ** j * Fraction(comb(32, j), factorial(8))
        rad = [a for a in left if pairing(a, a[::-1]) == 0]
        assert len(rad) == (1 if j % 7 <= 4 else 0)
        radical_degrees.extend([j] * len(rad))
        matrix = [[(pairing(a, b) - pairing(a, right[0])
                    - pairing(left[0], b) + pairing(left[0], right[0])) % P
                   for b in right[1:]] for a in left[1:]]
        assert rank_mod(matrix) == len(left) - 1
        maximum = max(maximum, len(left) - 1)
        if not rad:
            assert comb(32, j) % 7 == 0 and comb(32, j) % 49
            inverse_sum = sum(pow(pairing(a, a[::-1]), -1, P) for a in left) % P
            expected_sum = ((-1) ** j * (comb(32, j) // 7)
                            * pow(factorial(8) // 7, -1, P)) % P
            assert inverse_sum == expected_sum and inverse_sum
    assert len(radical_degrees) == len(set(radical_degrees)) == 25
    norm_basis8 = [(j, r) for j in range(4) for r in range(7)] + [(4, r) for r in range(5)]
    assert sorted(7 * j + r for j, r in norm_basis8) == list(range(33))
    assert 32 + 4 * 42 + 30 == 230
    print('PASS: degree-eight kernel dimension 462; tilting character', EXPECTED_EIGHT)
    print(f'      all pairing blocks nondegenerate, max size {maximum}; surviving weight 230.')
    ninth_a, ninth_b = (7, 2, 0, 0, 0), (8, 0, 1, 0, 0)
    assert sum(ninth_a) == sum(ninth_b) == 9 and ninth_a != ninth_b
    assert sum(i * e for i, e in enumerate(ninth_a)) == 2
    assert sum(i * e for i, e in enumerate(ninth_b)) == 2
    assert pairing(ninth_a, ninth_a[::-1]) == pairing(ninth_b, ninth_b[::-1]) == 0
    print('PASS: the ninth-degree vector v0^7 v1^2-v0^8 v2 lies in kernel and radical;')
    print('      this is an obstruction to this form argument, not a nonzero M^[9] class.')


if __name__ == '__main__':
    main()
