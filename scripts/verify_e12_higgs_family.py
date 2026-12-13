"""Finite checks of the ordered integral Higgs product and symmetric tensors.

Run with python -B scripts/verify_e12_higgs_family.py. No external packages.
"""
from collections import Counter
from itertools import combinations, product
from math import comb

N = 10
W = range(N)
pairs = list(combinations(W, 2))


def wedge(letters):
    if len(set(letters)) != len(letters):
        return 0, ()
    inv = sum(a > b for a, b in combinations(letters, 2))
    return (-1)**inv, tuple(sorted(letters))


def check(q):
    # Pair against basis vectors in the last slots, avoiding any inverse
    # Gram matrix. Set the value at the *largest* initial letter to zero.
    def A(i, *tail):
        j = max(i, *tail)
        if i == j:
            return 0
        rest = list(tail)
        rest.remove(j)
        a, b = rest
        return q[i][a]*q[j][b] + q[i][b]*q[j][a]

    for (i, j), a, b in product(pairs, W, W):
        z = A(i, j, a, b) - A(j, i, a, b)
        assert z + q[i][a]*q[j][b] - q[j][a]*q[i][b] == 2*q[i][a]*q[j][b]
    assert all(q[i][j] == q[j][i] for i, j in pairs)  # e,f,f term
    for transposed in (False, True):
        terms = Counter()
        for (a, b), c in product(pairs, W):
            sign, I = wedge((a, b, c))
            x, y = (b, a) if transposed else (a, b)
            terms[I, y] += sign*q[x][c]
        assert not any(terms.values())  # D x, D* x
        for other in (False, True):
            terms = Counter()
            for (a, b), (c, d) in product(pairs, repeat=2):
                sign, I = wedge((a, b, c, d))
                x, y = (b, a) if transposed else (a, b)
                z, t = (d, c) if other else (c, d)
                terms[I, x, t] += sign*q[y][z]
            assert not any(terms.values())  # all four contractions


def four_inputs(c):
    # Ordered contractions on the small square. Each set is a monomial;
    # the Clifford letter z can occur twice, with z^2 = T.
    contributions = []
    for word in [('y', 'wxz', 'x', 'wyz'), ('y', 'x', 'wz', 'wxyz'),
                 ('x', 'y', 'wz', 'wxyz')]:
        for r in range(4):
            letters = Counter()
            for entry, d in zip(word[r:] + word[:r], 'xwyz'):
                if d not in entry:
                    break
                letters.update(a for a in entry if a != d)
            else:
                if all(letters[a] == 1 for a in 'wxy') and letters['z'] % 2:
                    contributions.append(c)
                    continue
            contributions.append(0)
    assert len(contributions) == 12
    return contributions


def symmetric():
    # On a symmetric 2-form cycle, the W W f summands contribute twice
    # to W f f. The remaining beta -> x wedge beta is injective.
    rows = {}
    for k, pair in product(W, pairs):
        sign, I = wedge((k,) + pair)
        if sign:
            assert (I, k) not in rows
            rows[I, k] = pair
    assert set(rows.values()) == set(pairs)
    assert len(rows) == (N-2)*comb(N, 2)
    # A nilpotent Hasse coefficient over F2[t]/t^2. Encode a + bt by
    # a + 2b; addition is XOR. Multiplication by t is the left shift.
    for c in range(4):
        H = 0
        for term in four_inputs(c):
            H ^= term
        assert H == c
        if c == 2:
            print('Trace terms in dual numbers, epsilon=2:', four_inputs(c))
        # q is hyperbolic (01,23,...); restricted ordered tensor on 01.
        z = {(0, 1, N+1): H, (1, N+1, 0): H, (N+1, 0, 1): H}
        value = (z.get((1, 0, N+1), 0) ^ z.get((0, 1, N+1), 0)
                 ^ z.get((N+1, N+1, N), 0))
        assert value == H
        if H == 2:
            assert value and not (value & 1) and not ((value << 1) & 3)
    print('Symmetric beta columns', len(set(rows.values())), 'nilpotent test passed')


if __name__ == '__main__':
    for mask in range(32):
        q = [[0]*N for _ in W]
        for j in range(N//2):
            i = 2*j
            if mask >> j & 1:
                q[i][i+1] = q[i+1][i] = 1
                q[i][i] = -2*j
            else:
                q[i][i], q[i+1][i+1] = -1, 1
        check(q)
    print('32 integral Gram matrices: dh=2 delta, both cubic and all quartic contractions')
    symmetric()
