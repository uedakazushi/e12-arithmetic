"""Test the leading arrow equations at D=x^3, C=x^7+x, all nonzero F2 directions.

The all-field proof uses the twelve evaluations of verify_e12_so_nodal.py.
The finite-field census tests the interpolation bound, not all geometric v.
"""

from collections import Counter


def coeff(x, i):
    return (x >> i) & 1


def mul(x, y):
    z = 0
    while y:
        if y & 1:
            z ^= x
        x <<= 1
        y >>= 1
    return z


def initial(v, w):
    V, H = v & 3, v >> 2
    s, q = w & 3, w >> 2
    B, D, C = mul(V, s), mul(H, s) ^ mul(V, q), mul(H, q)
    r = coeff(D, 2)
    D ^= r << 2
    C ^= r ^ (r << 6)
    p = (coeff(C, 3) | (coeff(B, 1) << 1) | (coeff(C, 5) << 2))
    C ^= p << 3
    s2 = B ^ p
    assert not s2 & 2 and not C & (8 | 32)
    q_squares = sum(coeff(C, 2*i) << i for i in range(4))
    Lw = coeff(s2, 0) | (coeff(s2, 2) << 1) | (q_squares << 2)
    Mw = (D & 3) | ((D >> 3) << 2) | (coeff(C, 1) << 4)
    return Lw, Mw


def evaluate(row, value):
    return (row & value).bit_count() & 1


def rows(v):
    cols = [initial(v, 1 << j) for j in range(6)]
    L, M = [[sum(coeff(cols[j][k], i) << j for j in range(6))
             for i in range(n)] for k, n in enumerate((6, 5))]
    for w in range(64):
        assert tuple(sum(evaluate(r, w) << i for i, r in enumerate(A))
                     for A in (L, M)) == initial(v, w)
    return L, M


def square(r, L):
    t = 0
    for j, line in enumerate(L):
        if coeff(r, j):
            t ^= line
    return t


def pivot(r, table):
    while r:
        k = r.bit_length()-1
        if k not in table:
            table[k] = r
            return True
        r ^= table[k]
    return False


def run():
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    counts = Counter()
    for v in range(1, 64):
        L, M = rows(v)
        assert {w for w in range(64) if initial(v, w) == (w, 0)} == {0, v}
        table, levels = {}, []
        for j in range(5):
            for row in M:
                assert evaluate(row, v) == 0
                if pivot(row, table):
                    levels.append(j)
            M = [square(row, L) for row in M]
        assert len(table) == 5
        index = v & -v
        assert pivot(index, table)
        weight = sum(2**j for j in levels)
        assert weight <= 31
        counts[2*weight-6] += 1
        if v == 16:   # V=0, H=x^2
            assert L == [8, 32, 1, 4, 16, 1]
            print("D' direction:", levels, 2*weight-6)
    print("degrees at the 63 F2 directions:", sorted(counts.items()))
    assert 56 == max(counts)
    assert 6*(56-1)+1 == 331 and 331-56 == 275
    assert 6*56*7 == 2352
    assert all(18-((j & -j).bit_length()-1) >= 7 for j in range(1, 2352))


if __name__ == "__main__":
    run()
