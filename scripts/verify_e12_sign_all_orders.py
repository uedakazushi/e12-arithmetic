#!/usr/bin/env python3
"""Finite checks for the auxiliary grading and the one-conic sign reduction.

This verifies the cohomology weights, an exterior-algebra specialization
of the Clifford involution, and the real determinants. The all-orders
quasi-equivalence is proved by the Koszul contraction in the text.
"""
from itertools import permutations, product

Q = (1, 6, 14, 21)


def sign(i):
    return 1 - 2*(i % 2)


def edges(start, end):
    """Cohomology labels (subset, periodicity, auxiliary weight)."""
    for u in range(16):
        w = sum(Q[i] for i in range(4) if u >> i & 1)
        m, r = divmod(start-end-w, 42)
        if r == 0:
            yield u, m, (u >> 3) + m


def clifford(s, word):
    """Specialize T=1, l_z=iota_z-epsilon_z, l_i=iota_i otherwise."""
    factor = 1
    for i in reversed(word):
        factor *= sign((s & ((1 << i)-1)).bit_count())
        if s >> i & 1:
            s ^= 1 << i
        elif i == 3:
            factor *= -1
            s ^= 1 << i
        else:
            return 0, 0
    return factor, s


def test_window():
    labels = range(1, 22)
    for start, end in product(labels, repeat=2):
        assert all(v == 0 for _, _, v in edges(start, end))
    assert set(edges(22, 1)) == {(7, 0, 0), (8, 0, 1)}
    for s, u in product(range(16), repeat=2):
        word = [i for i in range(4) if u >> i & 1]
        # (-1)^|f| L f L^{-1}, with L^{-1} = -L.
        actual, out = clifford(s, [3]+word+[3])
        orig, old = clifford(s, word)
        assert out == old
        assert actual*sign(len(word)+1) == orig*sign(u >> 3)
    print("weights on 21 labels; two different weights at gap 21; Clifford signs OK")


def determinant(columns):
    n = len(columns)
    result = 0
    for order in permutations(range(n)):
        v = sign(sum(order[j] > order[i] for i in range(n) for j in range(i)))
        for i in range(n):
            v *= columns[i][order[i]]
        result += v
    return result


def test_conic():
    # Coordinates in (e_w-e_z, e_x-e_z, e_y-e_z).
    e = [[4*(i == j)-1 for i in range(3)] for j in range(4)]
    assert determinant(e[:3]) == 16
    for a, b in product(range(8), repeat=2):
        v = [8*(y+z)+a*x-b*y for x, y, z in zip(e[1], e[2], e[3])]
        assert determinant([v, e[1], [-y for y in e[2]]]) == 8*16
        # Scale all real marked points by 8 to keep integer arithmetic.
        assert determinant([[1, 1], [8, 0]]) == -8
        assert determinant([[1]*4, [8, 8-b, a, 0],
                            [0, 0, 1, 0], [0, -1, 0, 0]]) == -8
    print("real evaluation and domain determinants OK")


if __name__ == "__main__":
    test_window()
    test_conic()
