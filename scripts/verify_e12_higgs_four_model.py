"""A primitive generator for the four-input adjustment and two detection tests.

This file imports the integral signed column operations in the original
calculation. The ordinary preimage is checked on all tensor coordinates.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from verify_e12_higgs_shuffle import STAGE, pieces, weight, column, differential, eliminate
from verify_e12_higgs_cyclic_four import orbit, transgression, differential_sum


def reduce(v, piv):
    used = Counter()
    while v:
        j = next((i for i in v if i in piv), None)
        if j is None:
            break
        h = v[j]
        used[j] += h
        for k, c in piv[j].items():
            v[k] = v.get(k, 0) - h * c
            if not v[k]:
                del v[k]
    return used


def preimage(cols, rhs):
    """Unit pivots with a denominator tag; descend to integral coefficients."""
    piv, book = {}, {}
    data = [(v, i, Counter()) for i, v in enumerate(cols)]
    for divisor in (1, 2, 6):
        n = -1
        while n != len(piv):
            n = len(piv)
            left = []
            for v, i, used in sorted(data, key=lambda x: len(x[0])):
                used.update(reduce(v, piv))
                if not v:
                    continue
                assert all(c % divisor == 0 for c in v.values())
                j = next((k for k, c in v.items() if abs(c) == divisor), None)
                if j is None:
                    left.append((v, i, used))
                    continue
                h = v[j]
                piv[j] = {k: c // h for k, c in v.items()}
                book[j] = (i, h, used)
            data = left
    assert not data
    ans = {}
    coeff = reduce(rhs, piv)
    assert not rhs
    for j, (i, h, used) in reversed(book.items()):
        if not coeff[j]:
            continue
        c = Fraction(coeff[j], h)
        assert c.denominator == 1
        ans[i] = int(c)
        for k, b in used.items():
            coeff[k] -= int(c)*b
    return ans


def generator():
    src, dst = [pieces(4, r, 6-r)[(0,)*5] for r in (2, 3)]
    basis = [x for x in dst if orbit(x, 4, -1)]
    idx = {x: i for i, x in enumerate(basis)}
    cols = [column(((z, a*b) for x, a in orb for z, b in differential(*x)
                    if z in idx), idx)
            for y in src if (orb := orbit(y, 4, -1))]
    piv = {}
    rem, _ = eliminate(cols, piv)
    assert len(piv) == 1174 and len(rem) == 16
    c = rem[0]
    assert all(a % 6 == 0 for a in c.values())
    assert c[22] % 12 == 6
    b = {z: a*d//2 for i, a in c.items() for z, d in orbit(basis[i], 4, -1)}
    assert not differential_sum(b)
    idx = {x: i for i, x in enumerate(dst)}
    cols = [column(differential(*x), idx) for x in src]
    g = preimage(cols, {idx[x]: a for x, a in b.items()})
    tensor = {src[i]: a for i, a in g.items()}
    assert differential_sum(tensor) == b
    print("B and G, supports", len(b), len(tensor), "max", max(map(abs, g.values())))
    return b, tensor


def rank2(cols):
    piv = {}
    for col in cols:
        while col:
            k = col.bit_length()
            if k not in piv:
                piv[k] = col
                break
            col ^= piv[k]
    return len(piv)


def test(b, anisotropic):
    if anisotropic:
        directions = (0, 1, 2, 3, 4)
        # The fifth direction is w4 + w5.
        restriction = {**{i: i for i in directions}, 5: 4}
    else:
        directions = (0, 1, 2, 3, 4, 6, 8)
        restriction = {i: i for i in directions}

    def reduced_weight(w):
        v = weight(w)
        return (v[:2]+v[3:]) if anisotropic else v

    def labels(r):
        for w in product(range(12), repeat=4):
            if sum(STAGE[x] for x in w) != 6-r:
                continue
            for J in combinations(directions, r):
                if reduced_weight(w) == reduced_weight(J):
                    # Sign is trivial mod 2. Include all period-one orbits.
                    o = orbit((w, J), 4, 1)
                    if o:
                        yield o

    target = {o[0][0]: i for i, o in enumerate(labels(3))}
    def vec(terms):
        m = 0
        for (w, J), c in terms:
            if c % 2 and all(i in restriction for i in J):
                u = tuple(sorted(restriction[i] for i in J))
                if (w, u) in target:
                    m ^= 1 << target[w, u]
        return m

    cols = [vec((z, c) for x, a in orb for z, c in differential(*x))
            for orb in labels(2)]
    before = (len(target), len(cols), rank2(cols))
    if anisotropic:
        cols.extend(vec(transgression(i).items()) for i in (4, 5))
    stats = before + (rank2(cols), rank2(cols+[vec(b.items())]))
    print("Q-nonsingular" if anisotropic else "Q-radical", stats)
    return stats


if __name__ == '__main__':
    b, _ = generator()
    assert test(b, False) == (450, 774, 383, 383, 383)
    assert test(b, True) == (316, 664, 271, 272, 273)
