"""Oriented two-sphere test and the terminal-vertex contraction, §3.140.

A chain is written in increasing order, so the terminal object is last.
The calculation is over Z, with a unit obstruction also modulo 2.
"""
from itertools import combinations
from sympy import Matrix, zeros, symbols


def chains(top, degree):
    return [s for s in combinations(range(1, top + 1), degree + 1)
            if all(a & b == a for a, b in zip(s, s[1:]))]


def coboundary(left, right):
    matrix = zeros(len(right), len(left))
    for i, chain in enumerate(right):
        for j in range(len(chain)):
            matrix[i, left.index(chain[:j] + chain[j+1:])] = (-1)**j
    return matrix


def orient(chain):
    a, b, c = chain
    order = (a, b ^ a, c ^ b, 15 ^ c)
    assert sorted(order) == [1, 2, 4, 8]
    return (-1)**sum(x > y for x, y in combinations(order, 2))


def check_sphere():
    vertices, edges, triangles, higher = [chains(14, r) for r in range(4)]
    assert list(map(len, [vertices, edges, triangles, higher])) == [14, 36, 24, 0]
    d0, d1 = coboundary(vertices, edges), coboundary(edges, triangles)
    assert (d1*d0).is_zero_matrix and d1.rank() == 23
    cycle = Matrix([orient(t) for t in triangles])
    assert (cycle.T*d1).is_zero_matrix
    x, y = symbols("x y")
    # Coefficient of u theta_2 theta_1 in d(P1 theta_1 + P2 theta_2).
    for P1, P2, expected in [(x, 0*x, 0), (y, 0*x, 1), (0*x, x, -1)]:
        coefficient = P1.diff(y) - P2.diff(x)
        assert coefficient == expected
        for t in range(len(triangles)):
            z = zeros(len(triangles), 1)
            z[t] = coefficient
            assert abs(cycle.dot(z)) == abs(expected)
    print("Sphere: 14, 36, 24. Paired obstruction for P1=y is a unit.")


def check_cone():
    basis = [chains(15, r) for r in range(5)]
    d = [coboundary(a, b) for a, b in zip(basis, basis[1:])]
    contraction = []
    for r, (a, b) in enumerate(zip(basis, basis[1:])):
        m = zeros(len(a), len(b))
        for i, chain in enumerate(a):
            if chain[-1] != 15:
                m[i, b.index(chain + (15,))] = (-1)**(r+1)
        contraction.append(m)
    for r in range(1, 4):
        assert (d[r-1]*contraction[r-1] + contraction[r]*d[r]
                == Matrix.eye(len(basis[r])))
    print("Cone: d s + s d = 1 in positive degrees 1, 2, 3.")


if __name__ == "__main__":
    check_sphere()
    check_cone()
