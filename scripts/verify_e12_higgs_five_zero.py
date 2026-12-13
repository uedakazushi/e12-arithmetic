"""Change of the four-input integral class under s=0 -> 2v.

Run next to the two earlier certificates. Q is integral and is read in
the dual (evaluation) basis before reduction. The last check expands the
formal Brauer coefficient in weight 3 on U=0.
"""

from functools import lru_cache
from collections import Counter
from verify_e12_higgs_third_hasse import add, boundary, cone, faces, sign
from itertools import product

import verify_e12_higgs_lift as lift
import verify_e12_sphere_four_residual as dual


def lift_coordinate():
    for name, support, expected in (("0123", 84, 10),
                                    ("0145", 96, 10),
                                    ("2345", 38, 0)):
        dual.dual(*map(int, name))
        assert len(dual.Lam) == support
        value = sum(lift.Q.get((tuple(i ^ 1 for i in word), indices), 0)
                    for word, indices in dual.Lam)
        assert value == expected and not value % 2
        print("lambda(Q)", name, support, value)


def brauer_coefficient():
    # A monomial in B4 can involve only coefficients of weight <= 3.
    terms = {}
    for x, y, z in product(range(8), range(4), range(3)):
        w = 42 - 6*x - 14*y - 21*z
        if not 0 <= w <= 3 or w == 1:
            continue
        terms[w, x, y, z] = w
    assert set(terms) == {(0, 0, 0, 2), (0, 0, 3, 0), (0, 7, 0, 0),
                          (2, 2, 2, 0), (3, 3, 0, 1)}
    b4 = Counter()
    for w in product(terms, repeat=3):
        if all(sum(c) == 3 for c in zip(*w)):
            b4[tuple(sorted(terms[x] for x in w))] += 1
    assert b4 == {(0, 0, 3): 6}
    assert b4[0, 0, 3] // 2 % 2 == 1
    print("coefficients in B4 up to vertex signs", dict(b4))


def rotate(v):
    out = Counter()
    for (a, b, c, d), m in v.items():
        k = (len(d)-1) * (len(a)+len(b)+len(c)-3)
        out[d, a, b, c] += sign(k)*m
    return out


@lru_cache(None)
def diagonal(j, x):
    if not j:
        return Counter((x[:i+1], x[i:k+1], x[k:l+1], x[l:])
                       for i in range(len(x))
                       for k in range(i, len(x))
                       for l in range(k, len(x)))
    v = diagonal(j-1, x)
    w = v.copy()
    add(w, rotate(v), sign(j))
    if j % 2 == 0:
        add(w, rotate(rotate(v)))
        add(w, rotate(rotate(rotate(v))))
    for y, c in faces(x):
        add(w, diagonal(j, y), sign(j)*c)
    answer = cone(w, x[0])
    assert boundary(answer) == w
    return answer


def fourth_power():
    simplex = (0, 1, 2)
    counts = [len(diagonal(j, simplex)) for j in range(7)]
    assert diagonal(6, simplex) == {(simplex,)*4: -2}
    print("C4 on triangle, supports and D6 coefficient", counts, -2)


if __name__ == "__main__":
    lift_coordinate()
    brauer_coefficient()
    fourth_power()
