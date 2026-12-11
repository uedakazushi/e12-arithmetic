#!/usr/bin/env python3
"""Finite arithmetic checks for the pure-septic cohomology calculation.

The manuscript proves the all-degree result from the cyclic resolution,
the exact sequence U(-1) --sum(z_i)--> U --> D, and stable elements.
This script verifies the normalizer lifts, their source twist, the norm
coefficient, and all twelve periodic characters.  It does not construct
an infinite cochain complex or formally verify a spectral sequence.

Root degree is used: deg(z_i)=1 and deg(Delta)=42.  Python 3 and SymPy
suffice.  No point evaluation or probabilistic rank calculation is used.
"""
from functools import lru_cache
import sympy as sp

P = 7


def normalizer_matrix(a):
    """Rows give n_a(z_i)=sum_{j=0}^{a-1} z_{a*i+j}, modulo cyclic indices."""
    return sp.Matrix(P, P, lambda i, j: sum(
        (a*i+r) % P == j for r in range(a)))


def permanent(matrix):
    """Exact coefficient of z_0 ... z_6 in the product of the seven rows."""
    @lru_cache(None)
    def step(mask):
        i = mask.bit_count()
        if i == P:
            return 1
        return sum(int(matrix[i, j])*step(mask | (1 << j))
                   for j in range(P) if not mask & (1 << j))
    return step(0)


def cohomology_shift(q):
    assert q >= 1
    if q % 2 == 0:
        return 7*((q//2) % 6)
    return 1+7*(((q-1)//2) % 6)


def main():
    sigma = sp.Matrix(P, P, lambda i, j: int(j == (i+1) % P))
    lifts = {a: normalizer_matrix(a) for a in range(1, P)}
    norm_coefficients = []
    for a, matrix in lifts.items():
        # Row-vector substitution reverses the order of matrix products.
        assert sigma*matrix == matrix*sigma**a
        assert list(sp.ones(1, P)*matrix) == [a]*P  # n_a(c)=a*c
        assert abs(matrix.det()) == a  # invertible over Z_(7)
        coefficient = permanent(matrix)
        assert coefficient % P == a
        norm_coefficients.append(coefficient)
        for b, other in lifts.items():
            difference = other*matrix-lifts[(a*b) % P]
            # Each row is a multiple of c=sum(z_i), so the quotient action
            # obeys the group law even though the chosen lifts need not.
            assert all(len(set(difference.row(i))) == 1 for i in range(P))
    print('PASS: all six normalizer lifts, 36 quotient group laws, source twist.')
    print('Norm coefficients over Z:', norm_coefficients)

    # eta in H^2(C_7,V) has character a^(-1).  In odd cohomological degree
    # the connecting map uses U(-1) with the additional character a from c.
    for q in range(1, 25):
        j = (q+1)//2
        twist = 1 if q % 2 else 0
        good = [r for r in range(6) if all(
            pow(a, (r-j+twist) % 6, P) == 1 for a in range(1, P))]
        assert len(good) == 1
        degree = 7*good[0]+twist
        assert degree == cohomology_shift(q)
        assert cohomology_shift(q+12) == degree
    expected = [1, 7, 8, 14, 15, 21, 22, 28, 29, 35, 36, 0]
    assert [cohomology_shift(q) for q in range(1, 13)] == expected
    print('PASS: twelve cohomology shifts:', expected)

    # H^1_(Delta)(k[Delta](-s)) has highest root degree s-42.
    local_shifts = {i: cohomology_shift(i-2) for i in range(3, 7)}
    assert local_shifts == {3: 1, 4: 7, 5: 8, 6: 14}
    assert {i: s-42 for i, s in local_shifts.items()} == {
        3: -41, 4: -35, 5: -34, 6: -28}
    print('PASS: local-cohomology shifts in degrees 3,...,6:', local_shifts)
    print('All-degree exactness and depth are structural proofs in the manuscript.')


if __name__ == '__main__':
    main()
