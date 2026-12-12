"""The transported tensor ring: two distinguished columns and the eight-unit test.

Test the integral signs on a basis of the shifted K3 cohomology.
A basis vector is a formal label, irrespective of its numerical value.
"""
from itertools import combinations, product
from flint import fmpz_mat
from sympy import Matrix


def columns():
    c = [0]*42
    for bits in product(range(2), repeat=4):
        c[sum(a*b for a, b in zip(bits, (1, 6, 14, 21))) % 42] += (-1)**sum(bits)
    r = Matrix(42, 42, lambda i, j: c[(j-i) % 42])
    g = r[:12, :12]
    assert g.det() == 1
    v = g.inv()*r[:12, :]
    assert v.T*g*v == r and v[:, 21:] == -v[:, :21]
    s = Matrix.hstack(*(sum((v[:, (-6*a-14*b-1) % 42]
                             for a in range(i) for b in range(j)),
                            Matrix.zeros(12, 1))
                        for j in (1, 2) for i in range(1, 7)))
    # Rows: o-p, p, followed by the ten boundary classes.
    w = Matrix([
        [1,0,0,0,0,0,0,0,0,0,0,0],
        [1,1,1,1,1,1,1,1,1,1,1,1],
        [0,0,0,0,0,0,1,1,1,1,1,1],
        [0,0,0,0,0,1,1,1,1,1,1,1],
        [0,0,0,1,1,1,0,0,0,1,1,1],
        [0,0,0,0,1,1,0,0,1,1,1,1],
        [0,0,0,1,1,1,0,0,1,2,2,1],
        [0,-1,-1,0,1,1,0,0,1,2,2,1],
        [0,-1,-1,0,1,1,1,0,1,2,2,1],
        [0,0,-1,0,1,1,1,1,1,2,2,1],
        [0,0,0,0,1,1,1,1,1,2,2,1],
        [0,0,0,0,1,1,1,1,1,1,2,1],
    ])
    assert w.det() == -1
    op = w.inv()[:, 0:2]*Matrix([[1, 0], [1, 1]])
    assert list(op[:, 0]) == [1]+[0]*11
    assert list(op[:, 1]) == [0,-1,0,1,1,0,0,1,1,0,-1,-1]
    y = s*op
    assert y.T*g*y == Matrix([[2, 1], [1, 0]])
    labels = (2,4,5,9,10,11,15,21)
    sample = v[:, [j-1 for j in labels]]
    assert y[:, 0] == -sample[:, -1]
    assert y[:, 1] == sample*Matrix([1,-1,-1,-2,-2,-1,-1,-1])
    rows = [[int(t) for t in v[:, j]] for j in range(21)]
    target = [[int(t) for t in y[:, j]] for j in range(2)]
    counts = []
    for k in range(1, 9):
        count = 0
        for block in combinations(rows, k):
            if fmpz_mat(list(block)+target).rank() == k and fmpz_mat(list(block)).rank() == k:
                count += 1
        counts.append(count)
    assert counts == [0]*7+[21]
    print("independent subsets spanning O,P for sizes 1..8:", counts)


def multiplication():
    # Order O,P,1_X,pt, W^2.  Use U+E8(-1) and its negative for W^2.
    m = Matrix.zeros(10)
    m[0,1] = m[1,0] = 1
    for j in range(2,10):
        m[j,j] = -2
    for j,k in [(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(4,9)]:
        m[j,k] = m[k,j] = 1
    assert m.det() == -1
    w = Matrix.diag(m, -m)
    q = [[int(x) for x in row] for row in w.tolist()]
    rho = [1]*4+[-1]*20
    tau = [2,1]+[0]*22
    pairing = Matrix.diag(Matrix([[-2,-1],[-1,0]]),
                          Matrix([[0,-1],[-1,0]]), -w)
    def mul(a, b):
        if a*b == 0:
            return 1, a+b
        if a >= 4 and b >= 4:
            return -q[a-4][b-4], 1
        return int({a,b} == {2,3}), 1
    def n(l, a):
        if a == 2:
            return 1, l
        return (q[l-4][a-4] if a >= 4 else 0), 3
    def vec(coefficient, entry):
        c, i = entry
        return tuple(coefficient*c if k == i else 0 for k in range(24))
    basis = range(24)
    for a,b in product(basis, repeat=2):
        x, ab = mul(a,b)
        assert mul(a,b) == mul(b,a)
        assert -tau[ab]*rho[a]*x == pairing[a,b]
        assert rho[a]*rho[b]*x == rho[ab]*x
        for c in basis:
            y, bc = mul(b,c)
            assert vec(x,mul(ab,c)) == vec(y,mul(a,bc))
        for l in range(4,14):
            x1, na = n(l,a)
            x2, nb = n(l,b)
            lhs = vec(x,n(l,ab))
            rhs = tuple(i+j for i,j in zip(vec(x1,mul(na,b)),vec(x2,mul(a,nb))))
            assert lhs == rhs
            assert x1*rho[na] == -x1*rho[a]
    print("24 basis elements: associativity, pairing, involution, 10 divisor actions")
    for i,j,k in product((0,1), repeat=3):
        left = (i-1)+(i+j-1)
        right = (i-1)+(j-1)+(i-1)
        assert (left-right) % 2 == 1
    print("opposite bar signs for 8 parities")


if __name__ == "__main__":
    multiplication()
    columns()
