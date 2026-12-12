"""Integral reflection generators and minimum number of marked unit classes."""
from collections import Counter
from itertools import combinations, product
from math import comb

from flint import fmpz_mat
from sympy import Matrix, eye, diag


def main():
    c = [0] * 42
    for bits in product(range(2), repeat=4):
        c[sum(x*y for x, y in zip(bits, (1, 6, 14, 21))) % 42] += (-1)**sum(bits)
    rows = [[c[(j-i) % 42] for j in range(42)] for i in range(42)]
    R = Matrix(rows)
    G = R[:12, :12]
    assert G.det() == 1 and R == R.T
    D = G.inv()
    V = D*R[:12, :]
    assert V.T*G*V == R and V[:, 21:] == -V[:, :21]
    B = -G
    v = lambda j: V[:, j-1]
    def pair(x, y):
        return (x.T*B*y)[0]

    e = D[:, -1]
    assert list(e) == [2, 3, 2, 0, -1, 0, 1, 0, -2, -3, -2, 0]
    assert pair(e, e) == 0 and pair(e, v(12)) == -1
    idx = [i for i in range(11) if i != 6]
    N = eye(12)[:, idx]
    H = N.T*B*N
    assert H.det() == -1 and e.T*B*N == 0*N[:1, :]
    reached = {0}
    for _ in idx:
        reached |= {j for i in reached for j in range(10) if abs(H[i, j]) == 1}
    assert len(reached) == 10
    n = N*H.inv()*N.T*B*v(12)
    f = (1 + pair(n, n)/2)*e + n - v(12)
    assert pair(e, f) == 1 and pair(f, f) == 0 and N.T*B*f == 0*N.T[:, 0]
    def trans(a, t, x):
        return x - pair(t, x)*a + pair(a, x)*(t - pair(t, t)/2*a)
    def ref(t, x):
        return x + pair(x, t)*t
    assert trans(e, n, v(12)) == e - f
    r = v(7) - e
    for j in range(1, 13):
        assert ref(v(7), ref(r, v(j))) == trans(e, r, v(j))
    for j in (1, 2, 3, 10, 9, 2, 1, 11, 5, 10, 3, 2, 9, 10):
        r = ref(v(j), r)
    assert r == v(11)
    print("12 generators verified; n =", list(n))
    J = (1, 2, 3, 5, 6, 8, 9, 11, 12, 13)
    A = V[:, [j-1 for j in J]]
    a = D[:, 3] + D[:, 6]
    W = Matrix.hstack(a, D[:, 9] + D[:, 6])
    assert (A.T*B*A).det() == 16 and W.T*B*W == diag(4, 4)
    assert W.T*B*A == 0*A[:2, :] and (G*W)[[3, 9], :].det() == 1
    print("ten-label detector verified", J)
    consecutive = Matrix.hstack(e, D[:, 10] - e)
    assert consecutive.T*B*consecutive == Matrix([[0, 2], [2, 0]])
    assert consecutive.T*B*V[:, :10] == 0*A[:2, :]
    stats = Counter()
    for tail in combinations(range(1, 21), 8):
        ids = (0,) + tail
        mat = [[rows[i][j] for j in ids] for i in ids]
        d = int(fmpz_mat(mat).det())
        if d > 0:
            for k in range(1, 9):
                assert fmpz_mat([row[:k] for row in mat[:k]]).det() > 0, ids
        stats[(d > 0) - (d < 0)] += 1
    assert sum(stats.values()) == comb(20, 8)
    print("negative, zero, positive determinants", [stats[k] for k in (-1, 0, 1)])


if __name__ == "__main__":
    main()
