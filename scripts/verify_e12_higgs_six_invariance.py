"""Change of ordered hyperbolic basis in the integral four-form model.
All parameters are tracked exactly by torus weights. Negative signs in
the four-letter rotation are included in the imported rotate function.
"""

from collections import Counter
from functools import cache
from itertools import combinations, product
from verify_e12_higgs_five_change import (
    differential,
    pieces,
    cells,
    snf,
    matrix,
    rotations,
    orbit,
    form,
    solver,
    unorb,
    sign,
    pair,
    lin,
    linear,
    rotate,
    contract,
    Vop,
    Wop,
)
from verify_e12_higgs_shuffle import weight


def wt(x):
    w, J = x
    return tuple(i - j for i, j in zip(weight(w), weight(J)))


def diff(F):
    return lin((v, c * k) for x, c in F.items() for v, k in differential(*x))


def moves(i):
    if i == 5:
        return {1: (2, 1), 3: (0, -1)}
    g = list(range(12))
    if i == 4:
        g[0], g[1] = 1, 0
    else:
        j = 2 * i
        g[j : j + 4] = g[j + 2 : j + 4] + g[j : j + 2]
    return g


def act(T, i):
    g = moves(i)
    O = Counter()
    for (w, J), c in T.items():
        if i < 5:
            a, b = tuple(g[x] for x in w), tuple(g[x] for x in J)
            O[a, tuple(sorted(b))] += c * sign(b)
        else:
            opts = []
            for x in w:
                opts.append([(x, 1)] + ([g[x]] if x in g else []))
            for x in J:
                v = [(x, 1)]
                if x ^ 1 in g:
                    j, e = g[x ^ 1]
                    v.append((j ^ 1, e))
                opts.append(v)
            for R in product(*opts):
                a = tuple(x for x, t in R[: len(w)])
                b = tuple(x for x, t in R[len(w) :])
                d = c
                for x, t in R:
                    d *= t
                # Each nonidentity replacement raises the torus weight
                # by the same nonzero root. Thus specializing the root
                # parameter to 1 is injective on this graded expression.
                j = sum(x != y for x, y in zip(a + b, w + J))
                assert wt((a, b)) == (j, j, 0, 0, 0)
                if len(set(b)) == len(J):
                    O[a, tuple(sorted(b))] += d * sign(b)
    return {x: c for x, c in O.items() if c}


@cache
def cmat(n, v):
    s = (-1) ** (n + 1)
    r = n - 2
    A = [x for x in pieces(n, r, n)[v] if orbit(x, n, s)]
    B = [x for x in pieces(n, r + 1, n - 1)[v] if orbit(x, n, s)]
    I = {b: j for j, b in enumerate(B)}
    return A, I, form(A, I, n, s)


def obtain(F, n):
    S = {}
    for w in sorted(set(wt(x) for x in F)):
        A, B, M = cmat(n, w)
        T, d = solver(M, {B[x]: c for x, c in F.items() if x in B})
        S.update(unorb(A, T, n, (-1) ** (n + 1)))
    assert diff(S) == F
    return S


def minus(F):
    return {x: -c for x, c in F.items()}


@cache
def spaces():
    return tuple(map(cells, (3, 4)))


@cache
def info5(w):
    p, q = spaces()
    U, _ = snf(matrix(p[w], q[w]))
    return U, {x: i for i, x in enumerate(q[w])}


def projection(E, i):
    counts = []
    assert not diff(E)
    for w in sorted(set(wt(x) for x in E)):
        U, I = info5(w)
        d = lin((I[min(rotations(x, 5))], c) for x, c in E.items() if wt(x) == w)
        print("E", i, w, len(d))
        counts.append(len(d))
        # Test divisibility by the 2-part of every integral pivot.
        # The free component is tested over Z without reduction.
        for n, j, v in U:
            x = d.pop(j, 0)
            assert x % (n & -n) == 0
            if x:
                for k, a in v.items():
                    d[k] = d.get(k, 0) - x * a
        assert not any(d.values())
    return counts


def check(i):
    delta = {
        x: 1
        for j, k in combinations(range(10), 2)
        for x in rotations(((j, k, 11), (j, k)), 3)
    }
    d = act(delta, i)
    H = obtain(linear([d, minus(delta)]), 3)
    P = lin(pair(H, delta))
    P1 = lin(pair(H, d))
    D = linear([P, rotate(P, 1), rotate(P1, 2), rotate(P1, 3)])
    Q = lin(pair(H, H))
    X = {x: c for x, c in Q.items() if x[0][:2] < x[0][2:]}
    G = linear([X, rotate(X, 1)])
    R = linear([D, minus(diff(G))])
    L = linear([G, obtain(R, 4)])
    assert diff(L) == D and linear([L, minus(rotate(L, 1))]) == Q
    print("counts", i, len(d), len(H), len(L), len(Q))
    HH = lin(contract(H, lin(contract(H, delta, 1)), 0))
    E = linear([Vop(delta, L), Wop(d, L), HH])
    return len(H), len(L), projection(E, i)


if __name__ == "__main__":
    expected = [
        (12, 734, [2092]),
        (12, 428, [806]),
        (12, 404, [751]),
        (12, 372, [908]),
        (3, 160, [364]),
        (6, 586, [1339, 135]),
    ]
    for i, target in enumerate(expected):
        result = check(i)
        assert result == target
    print("All six changes are integral. All five-letter differences vanish at 2.")
