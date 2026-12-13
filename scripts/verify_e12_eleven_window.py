"""Integer checks for the eleven twists and the thirteen central labels."""
from itertools import combinations

from sympy import Matrix, eye

# Indices are C,A,B,B',Z_1,...,Z_6.
edges = [(0, 1), (0, 2), (2, 3), (0, 4)] + [(i, i+1) for i in range(4, 9)]
Q = -2*eye(10)
for i, j in edges:
    Q[i, j] = Q[j, i] = 1
assert Q.det() == -1


def vec(vertices):
    return Matrix([int(i in vertices) for i in range(10)])


def D(m):
    return Matrix([m] + [(n-k)*(m//n)+max(0, m % n-k)
                         for n in [2, 3, 7] for k in range(1, n)])


def leaf(vertices, i):
    assert i in vertices
    return sum(Q[i, j] for j in vertices if j != i) == 1


def restrict_deg(degrees, vertices):
    return {i: degrees[i] for i in vertices}


def window():
    H = D(6) + vec([9])
    p = {j: D(j)-H for j in range(1, 13)}
    flags = {}
    for j in range(2, 12):
        f = p[j]-p[j-1]
        assert all(c in (0, 1) for c in f)
        vertices = frozenset(i for i in range(10) if f[i])
        degree = restrict_deg(Q*p[j], vertices)
        flags[j] = vertices, degree
        if j != 7:
            assert degree == {i: -int(i == (8 if j == 6 else 0)) for i in vertices}

    singles = set()

    def restrict_leaf(bigger, smaller, i):
        a, u = bigger
        b, v = smaller
        assert b == a-{i} and leaf(a, i) and u[i] == 0
        assert v == restrict_deg(u, b)
        singles.add(i)

    def remove(flag, i):
        a, u = flag
        assert i in singles and leaf(a, i) and u[i] == 0
        return a-{i}, restrict_deg(u, a-{i})

    for j in range(2, 6):
        restrict_leaf(flags[j], flags[j+6], j+2)
    for j in range(8, 12):
        for i in range(j-5, 3, -1):
            flags[j] = remove(flags[j], i)
    restrict_leaf(flags[8], flags[10], 2)
    restrict_leaf(flags[8], flags[11], 1)
    restrict_leaf(flags[9], flags[11], 3)
    assert remove(flags[10], 1) == ({0}, {0: -1})
    singles.add(0)
    for i in [1, 3, 2, 0, 4, 5, 6, 7]:
        flags[6] = remove(flags[6], i)
    assert flags[6] == ({8}, {8: -1})
    singles.add(8)
    assert singles == set(range(9))
    print("Nine boundary sheaves of degree -1 recovered")

    T = vec([0, 4, 5, 6, 7])
    z = vec([9])
    assert p[6] == -z and p[7] == T+vec([8]) and (Q*p[7])[8] == -1
    assert (T.T*Q*z)[0] == 0 and (Q*T)[0] == -1
    support = {0, 4, 5, 6, 7}
    degrees = restrict_deg(Q*T, support)
    assert degrees == {0:-1, 4:0, 5:0, 6:0, 7:-1}
    for i in [7, 6, 5, 4]:
        assert leaf(support, i) and degrees.pop(i) == -1
        support.remove(i)
        for j in support:
            degrees[j] -= Q[i, j]
    assert degrees == {0: -2}
    print("Disjoint supports and endpoint degrees verified")

    # K-class columns in the basis O, ten degree -1 sheaves, class of a point.
    def klass(d):
        h = (d.T*Q*d)[0]
        assert h % 2 == 0
        return Matrix([1, *d, h//2])

    first = Matrix.hstack(*(klass(p[j]) for j in range(1, 12)))
    new = first.row_join(klass(T)-klass(vec([])))
    assert first.rank() == 11 and abs(new.det()) == 1
    print("Rank 11, then unimodular rank 12 after the direct summand")


def peel(missing):
    missing = set(missing)
    leaves = []
    while True:
        labels = [v for v in sorted(missing)
                  if any(sum((u-v) % q == 0 for u in missing) == 1 for q in (7, 3))]
        if not labels:
            return missing, leaves
        leaves += labels
        missing -= set(labels)


def central():
    start = {1, 2, 7, 8, 15, 16, 21, 22}
    extra = {6, 10, 11, 12, 13}
    unused = set(range(21)) - {j % 21 for j in start}
    cycle, added = peel(unused-extra)
    assert added == [9, 14, 20] and cycle == {3, 4, 5, 17, 18, 19}
    assert cycle.isdisjoint(range(6, 17))
    print("13 labels; peel:", added, "remaining cycle:", sorted(cycle))
    # Lower bound only for this specific leaf algorithm and a length-eleven target.
    for count in range(5):
        for chosen in combinations(unused, count):
            cycle, _ = peel(unused-set(chosen))
            assert all(not cycle.isdisjoint((i+j) % 21 for j in range(11))
                       for i in range(21))
    print("Five added labels minimal for this interval-by-leaves test")


if __name__ == "__main__":
    window()
    central()


def lower_bound():
    from itertools import product
    from sympy import symbols, diag
    t, a, b, c, d = symbols("t a b c d")
    for degree, power, exponent, sigma in [(6, 7, 4, -1), (14, 3, 2, -1), (21, 2, 1, 1)]:
        assert power*degree == 42
        source = Matrix([[0, t**exponent], [sigma*t**(power-exponent), 0]])
        target = Matrix([[0, t], [sigma*t**(power-1), 0]])
        even = diag(1, t**(exponent-1))
        odd = Matrix([[0, 1], [-sigma*t**(power-exponent-1), 0]])
        assert target*even - even*source == Matrix.zeros(2)
        assert target*odd + odd*source == Matrix.zeros(2)
        anti = Matrix([[0, 0], [1, 0]])
        assert target*anti + anti*source == t*even
        assert target*diag(0, 1) - diag(0, 1)*source == t*odd
    labels = {(24*i + 28*j + 21*k) % 42 for i, j, k in product([0, 1], repeat=3)}
    assert {i % 21 for i in labels} == {0, 3, 7, 10}
    assert [j for j in range(1, 12) if -j % 42 in labels] == [11]
    print("Three-factor detector, nonzero precisely at j=11 among j=1,...,11")


if __name__ == "__main__":
    lower_bound()
