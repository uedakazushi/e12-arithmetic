#!/usr/bin/env python3
"""Exact K0 and intersection matrices for the twelve E12 markings.

Uses the window and McKay formulae proved in the manuscript. This verifies
finite matrix identities, not the categorical or open-closed comparisons.
"""
from sympy import Matrix, diag, eye, zeros


def verify():
    # Basis order o-p, p, O, E0,...,E8. Here O denotes the section.
    arms = {2: [2], 3: [3, 1], 7: [5, 6, 7, 8, 0, -1]}
    boundary = -2 * eye(10)
    for arm in arms.values():
        for a, b in zip([4] + arm, arm):
            boundary[1 + a, 1 + b] = boundary[1 + b, 1 + a] = 1
    hyp = Matrix([[0, 1], [1, 0]])
    form = diag(-hyp, boundary)
    fibre = Matrix([0, 1, 2, 3, 4, 6, 5, 4, 3, 2])
    to_m = Matrix.hstack(fibre, fibre + eye(10)[:, 0], eye(10)[:, 2:])
    e8 = boundary[2:, 2:]
    assert abs(to_m.det()) == 1 and to_m.T * boundary * to_m == diag(hyp, e8)
    assert [(-e8[:i, :i]).det() for i in range(1, 9)] == [2, 4, 6, 5, 4, 3, 2, 1]

    def line(j):
        c = zeros(10, 1)
        c[5] = j
        for n, arm in arms.items():
            t, r = divmod(j, n)
            for k, e in enumerate(arm, 1):
                mult = t * (n - k) + max(0, r - k)
                assert n * mult == j * (n - k) - min(r * (n - k), (n - r) * k)
                c[1 + e] = mult
        square = (c.T * boundary * c)[0]
        assert square % 2 == 0
        return Matrix([1, 1 + square // 2, *c])

    h = [1] + [0] * 42
    for wt in [1, 6, 14, 21]:
        for k in range(wt, 43):
            h[k] += h[k - wt]
    h[42] -= 1
    delta = {}
    for j in range(1, 43):
        assert line(j)[1] + 1 == h[j]
        delta[j] = -line(j) - sum((h[j-k] * delta[k] for k in range(1, j)), zeros(12, 1))
    for j in range(1, 22):
        assert delta[j] == -delta[j + 21]

    order = [(i, j) for j in (1, 2) for i in range(1, 7)]
    gram = Matrix([[int(i >= k and j >= l) + int(i <= k and j <= l)
                    for k, l in order] for i, j in order])

    def marking(i, j):
        return sum((delta[42 - (6*a + 14*b) % 42]
                    for a in range(i) for b in range(j)), zeros(12, 1))

    change = Matrix.hstack(*(marking(i, j) for i, j in order))
    assert change.det() == -1 and change.T * form * change == -gram
    assert gram.det() == 1 and set(gram.inv()) == {-1, 0, 1}
    assert gram * gram.inv() == eye(12)
    print("det(change)=-1, det(Euler)=1, -Euler = (-U) + U + E8(-1), signature (2,10)")
    print("K0 coordinates (o-p,p,O,E0,...,E8) of S_11,...,S_61,S_12,...,S_62")
    for row in change.tolist():
        print(" ".join(f"{int(n):2d}" for n in row))


if __name__ == "__main__":
    verify()
