"""Finite identities for the mod (2,u^2) detector. Python standard library.

Coordinate indices of A, B, H in the first check are arguments of covariant
tensors. W has five hyperbolic pairs. X and Y map to basis vectors 0 and 1.
Rows are bit strings representing linear equations over F_2.
"""
from itertools import combinations, product

W = range(10)
normal = range(2, 10)
dirs = (0, 1)


def q(i, j):
    return int((i ^ 1) == j)


def anti_zero():
    # Do NOT require t to be symmetric over Z. A Koszul coboundary
    # N_x(e wedge H) has skew B_x with H the alternating form below.
    def h(a, b):
        return int((a, b) == (0, 1)) - int((a, b) == (1, 0))

    def a(i, j, k, l):
        return q(i, j)*h(k, l)-q(i, k)*h(j, l)+q(i, l)*h(j, k)

    def n(i, j, k, l):
        return a(i, j, k, l) - q(j, k)*h(i, l)+q(j, l)*h(i, k)

    assert h(0, 1) != h(1, 0)
    for i, j, k, l in product(W, repeat=4):
        assert n(i, j, k, l) == n(j, i, k, l)
    print("Skew term in an integral closed alternating one-form: OK")


def coefficient_derivatives():
    keys = [(i, j) for i in dirs for j in W]
    keys += [(i, *t) for i in dirs for t in combinations(W, 3)]
    bit = {key: 1 << j for j, key in enumerate(keys)}

    def a(i, j, k, l):
        return bit.get((i, *sorted((j, k, l))), 0)

    def n(i, j, k, l):
        return a(i, j, k, l) ^ (q(j, k)*bit[i, l]) ^ (q(j, l)*bit[i, k])

    rows = {}

    def reduce_row(v):
        while v and v.bit_length() in rows:
            v ^= rows[v.bit_length()]
        return v

    for k, l in combinations(W, 2):
        r = reduce_row(n(0, 1, k, l) ^ n(1, 0, k, l))
        if r:
            rows[r.bit_length()] = r
    assert not reduce_row(bit[0, 1] ^ bit[1, 0])

    def h(i, j):
        if j < i:
            return h(j, i)
        return bit[i, j] if i < 2 else 0

    def adjusted(i, j, k, l):
        return (a(i, j, k, l) ^ (q(i, j)*h(k, l)) ^
                (q(i, k)*h(l, j)) ^ (q(i, l)*h(j, k)))

    for j, k in product(W, repeat=2):
        assert not reduce_row(adjusted(0, 1, j, k) ^ adjusted(1, 0, j, k))
        for i in dirs:
            assert adjusted(i, j, j, k) == q(i, k)*h(j, j)

    for c in normal:
        # D_X x and D_Y y are multiples of x and y respectively.
        for i in dirs:
            assert not reduce_row(adjusted(i, 0, 1, c))
        for r in W:
            # D_X n is orthogonal to x, D_Y n is orthogonal to y.
            if not q(0, r):
                assert not reduce_row(adjusted(1, 0, 1, r))
            if not q(1, r):
                assert not reduce_row(adjusted(0, 0, 1, r))
            # D_X y + D_Y x is a linear combination of x and y.
            assert not reduce_row(adjusted(1, 0, r, c) ^ adjusted(0, r, 1, c))
            if r < 2:
                assert not reduce_row(adjusted(1, 0, r, c))
    print("Closed alternating coefficients: variables, rank, nullity",
          len(keys), len(rows), len(keys)-len(rows))


def evaluate():
    e, f = 10, 11

    def higgs(i, a):
        if a == e:
            return i
        if a != f and q(i, a):
            return f
        return None

    def test(w, var=None):
        # A particular solution plus every symmetric free parameter.
        def pair(i, j, k):
            return ((q(i, j) * q(w, k)) if w is not None else 0) ^ int(
                var == (i, min(j, k), max(j, k)))

        def z(i, a, b, c):
            result = int(sorted((a, b, c)) == [e, f, f] and var == (i,))
            for j, k, l in ((a,b,c), (b,c,a), (c,a,b)):
                if j == f and k < e and l < e:
                    result ^= pair(i, k, l)
            return result

        def boundary(a, b, c):
            value = 0
            for i, j in ((0, 1), (1, 0)):
                for r in range(3):
                    v = [a, b, c]
                    v[r] = higgs(i, v[r])
                    if v[r] is not None:
                        value ^= z(j, *v)
            return value

        for c in normal:
            result = boundary(0, 1, c) ^ boundary(f, e, c)
            assert result == (q(w, c) if w is not None else 0)

    for c in normal:
        test(c)
    for i in dirs:
        test(None, (i,))
        for j, k in product(W, repeat=2):
            if j <= k:
                test(None, (i, j, k))
    print("8 normal vectors and 112 free coefficients in Z_1: OK")


if __name__ == "__main__":
    anti_zero()
    coefficient_derivatives()
    evaluate()
