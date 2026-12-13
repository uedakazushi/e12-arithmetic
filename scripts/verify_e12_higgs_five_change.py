"""Integral change of the two Hasse lifts at arity four.

We reuse the signed-orbit conventions of the five-letter calculations.
All preimages are verified on the original integer matrices.  No rank
is inferred from pointwise sampling.
"""

from collections import Counter, defaultdict
from heapq import heapify, heappop, heappush
from itertools import combinations
from math import gcd
from verify_e12_higgs_five_line import (
    cells,
    snf,
    matrix,
    column,
    pieces,
    differential,
    sign,
    rotations,
    orbit,
)
from fractions import Fraction
from math import lcm

zero = (0,) * 5


def red(cols, U, n, history):
    limit = 500000
    rows = defaultdict(dict)
    for j, b in enumerate(cols):
        for i, c in b.items():
            rows[i][j] = c
    rp = [(len(v), i) for i, v in rows.items()]
    heapify(rp)
    rank = 0
    while rp:
        l, i = heappop(rp)
        rv = rows[i]
        if not rv or l != len(rv):
            continue
        a = [(len(cols[j]), j) for j, c in rv.items() if abs(c) == 1]
        if not a:
            continue
        _, j = min(a)
        p = rv.pop(j)
        cp = cols[j]
        cp.pop(i)
        U.append((n, i, {h: p * c for h, c in cp.items()}))
        if history is not None:
            history.append((j, {k: p * c for k, c in rv.items()}, p))
        for y in cp:
            rows[y].pop(j)
        for k, c in rv.items():
            v = cols[k]
            v.pop(i)
            for h, t in cp.items():
                w = v.get(h, 0) - c * p * t
                if w:
                    v[h] = w
                    rows[h][k] = w
                else:
                    v.pop(h)
                    rows[h].pop(k)
        if len(rp) > limit:
            rp = [(len(v), i) for i, v in rows.items() if v]
            heapify(rp)
        for y in cp:
            if rows[y]:
                heappush(rp, (len(rows[y]), y))

        cp.clear()
        rv.clear()
        rank += 1

    return rank, cols


def solver(D0, z):
    cols = [dict(x) for x in D0]
    n = 1
    js = list(range(len(cols)))
    sol = {}
    hist = []
    rem = dict(z)
    while cols:
        U = []
        H = []
        _, cols = red(cols, U, n, H)
        for (_, i, w), (j, x, p) in zip(U, H):
            d = rem.pop(i, 0)
            if d:
                sol[js[j]] = Fraction(p * d, n)
            for h, c in w.items():
                rem[h] = rem.get(h, 0) - d * c
            hist.append((js[j], {js[k]: c for k, c in x.items()}))
        js = [j for j, v in zip(js, cols) if v]
        cols = [v for v in cols if v]
        if cols:
            g = gcd(*(c for v in cols for c in v.values()))
            assert g > 1
            cols = [{i: c // g for i, c in v.items()} for v in cols]
            n *= g
    if any(rem.values()):
        print("free", sum(bool(v) for v in rem.values()))
        raise ValueError
    for j, x in reversed(hist):
        c = sol.get(j, 0) - sum(c * sol.get(k, 0) for k, c in x.items())
        if c:
            sol[j] = c
        else:
            sol.pop(j, None)
    dd = lcm(*(c.denominator for c in sol.values()))
    print("solution", len(D0), len(hist), len(sol), dd)
    check = Counter()
    for j, x in sol.items():
        for i, c in D0[j].items():
            check[i] += c * int(x * dd)
    assert all(check[i] == z.get(i, 0) * dd for i in set(check) | set(z))
    assert dd == 1
    return {i: int(c * dd) for i, c in sol.items()}, dd


def lin(terms):
    out = Counter()
    for i, c in terms:
        out[i] += c
    return {i: c for i, c in out.items() if c}


def cyc(n, r, t, sgn):
    data = [x for x in pieces(n, r, t)[zero] if orbit(x, n, sgn)]
    return data, {x: i for i, x in enumerate(data)}


def form(X, Y, n, sgn):
    return [
        column(
            (
                (w, d * c)
                for v, d in orbit(x, n, sgn)
                for w, c in differential(*v)
                if w in Y
            ),
            Y,
        )
        for x in X
    ]


def unorb(X, z, n, sgn):
    return {v: d * c for i, c in z.items() for v, d in orbit(X[i], n, sgn)}


def pair(U, V):
    d = defaultdict(list)
    for ((a, b, c), J), m in V.items():
        d[c ^ 1].append((a, b, J, m))
    for ((a, b, c), J), m in U.items():
        for x, y, K, t in d[c]:
            if not set(K) & set(J):
                yield ((a, b, x, y), tuple(sorted(J + K))), sign(J + K) * m * t


def rotate(z, i):
    return {rotations(t, 4)[(-i) % 4]: (-1) ** i * c for t, c in z.items()}


def contract(H, G, j):
    d = defaultdict(list)
    for (v, K), m in H.items():
        d[v[-1] ^ 1].append((v[:-1], K, m))
    for (w, J), c in G.items():
        for v, K, m in d[w[j]]:
            if not set(J) & set(K):
                yield ((w[:j] + v + w[j + 1 :], tuple(sorted(J + K)))), sign(
                    J + K
                ) * c * m


def linear(a):
    return lin((x, c) for v in a for x, c in v.items())


def Qhom(H, P, D, A, Y):
    Q = lin(pair(H, H))
    G = {v: c for v, c in Q.items() if v[0][:2] < v[0][2:]}
    G = linear([G, rotate(G, 1)])
    assert linear([G, {v: -c for v, c in rotate(G, 1).items()}]) == Q
    R = lin((t, -c * w) for v, c in G.items() for t, w in differential(*v))
    R = linear(
        [
            R,
            {v: 2 * c for v, c in rotate(P, 2).items()},
            {v: 2 * c for v, c in rotate(P, 3).items()},
        ]
    )
    assert rotate(R, 1) == R
    print("Q P G R", len(Q), len(P), len(G), len(R))
    T, k = solver(D, {Y[x]: c for x, c in R.items() if x in Y})
    assert k == 1
    L = linear([G, unorb(A, T, 4, -1)])
    assert linear([L, {v: -c for v, c in rotate(L, 1).items()}]) == Q
    return L


def Wop(delta, L):
    return lin((x, (-1) ** j * c) for j in range(3) for x, c in contract(delta, L, j))


def Vop(delta, L):
    return lin((x, -c) for j in range(2) for x, c in contract(L, delta, j))


def project5(C, I, U, last):
    terms = lin((I[min(rotations(v, 5))], m) for v, m in C.items())
    ans = []

    for n, i, w in U:
        x = terms.pop(i, 0)
        if n % 2 == 0:
            ans.append(x % 4)
        if x:
            for j, c in w.items():
                terms[j] = terms.get(j, 0) - c * x
    assert not any(terms.values())
    assert len(ans) == 21 and all(c % 2 == 0 for c in ans[:20]) and ans[20] == last
    print("norm, coefficients mod 4 at even factors", len(C), ans)


def go():
    p, q = map(cells, (3, 4))
    wt = (0,) * 5
    U, _ = snf(matrix(p[wt], q[wt]))
    I = {v: i for i, v in enumerate(q[wt])}
    A, X = cyc(3, 1, 3, 1)
    B, Y = cyc(3, 2, 2, 1)
    d = {Y[(i, j, 11), (i, j)]: 1 for i, j in combinations(range(10), 2)}
    S, l = solver(form(A, Y, 3, 1), {i: c * 2 for i, c in d.items()})
    H = unorb(A, S, 3, 1)
    delta = unorb(B, d, 3, 1)
    A, X = cyc(4, 2, 4, -1)
    B, Y = cyc(4, 3, 3, -1)
    D = form(A, Y, 4, -1)
    r = lin(
        (Y[w], (-1) ** i * c)
        for v, c in pair(H, delta)
        for i, w in enumerate(rotations(v, 4))
        if w in Y
    )
    print("D", len(r))
    T, k = solver(D, r)
    K = unorb(A, T, 4, -1)
    J = Qhom(H, lin(pair(H, delta)), D, A, Y)
    print("K J", len(K), len(J))
    HH = lin(contract(H, lin(contract(H, delta, 1)), 0))
    print("HH", len(HH))
    c1 = linear([Vop(delta, K), Wop(delta, K)])
    c2 = linear(
        [Vop(delta, J), Wop(delta, J), HH, {v: 2 * c for v, c in Wop(delta, K).items()}]
    )
    c3 = linear([{v: 2 * c for v, c in Wop(delta, J).items()}])
    assert [len(C) for C in (c1, c2, c3)] == [33540, 41770, 29286]
    for C, last in ((c1, 0), (c2, 2), (c3, 0)):
        project5(C, I, U, last)
        r = lin((w, c * w0) for v, c in C.items() for w, w0 in differential(*v))
        assert not r
    z = {Y[J + (11,), J]: 3 for J in combinations(range(10), 3)}
    T, k = solver(D, z)
    K = unorb(A, T, 4, -1)

    # U is a signed invariant primitive for 3 z N.  The formula
    # V(delta,U)+W(delta,U) equals T(U) before taking the norm.
    C = linear([Vop(delta, K), Wop(delta, K)])
    project5(C, I, U, 2)
    assert not lin((w, c * w0) for v, c in C.items() for w, w0 in differential(*v))


if __name__ == "__main__":
    go()
