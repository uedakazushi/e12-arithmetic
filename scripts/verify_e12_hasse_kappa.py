#!/usr/bin/env python3
"""Signed Tate-transfer check for the second height at p=3 (3333)."""

from functools import cache, lru_cache

from verify_e12_hasse_eighteen import (
    Complex,
    P,
    add,
    allowed,
    bar,
    check_chain,
    compose,
    identity,
    join,
    path,
    rotation,
    trace,
)
from verify_e12_hasse_support import binary, boundary, degree, move, sign, steps

S = "3333"


@cache
def cliff(i, j, k, l):
    """Normal-order l_i eps_j l_k eps_l, recording repeated l's in r."""
    terms = [(i, j, 0, 1)]
    for bit in (1, 2, 4, 8):
        if k & bit:
            more = []
            for u, v, r, f in terms:
                if v & bit:
                    more.append((u, v ^ bit, r, f * sign((v // (2 * bit)).bit_count())))
                more.append(
                    (
                        u ^ bit,
                        v,
                        r | (u & bit),
                        f * sign(v.bit_count() + (u // (2 * bit)).bit_count()),
                    )
                )
            terms = more
    out = []
    for u, v, r, f in terms:
        if not v & l:
            swaps = sum((v // (2 * b)).bit_count() for b in (1, 2, 4, 8) if l & b)
            out.append((u, v | l, r, f * sign(swaps + int(bool(r & 8)))))
    return tuple(out)


def multiply(left, right):
    # monomial w^m x^n y^q, e=0,1,2,3 for 1,a,a^2,c
    (i, j, m, n, q, e), s = left
    (k, l, o, p, t, d), h = right
    if e and d and e + d > 2:
        return
    for u, v, r, f in cliff(i, j, k, l):
        x = n + p + (5 if r & 2 else 0)
        y = q + t + int(bool(r & 4))
        if r & 1:
            if e + d < 2:
                yield (u, v, m + o + 2, x + 4, y + 1, e + d + 1), -f * s * h
            if e + d == 0:
                yield (u, v, m + o + 6, x + 1, y + 2, 3), -f * s * h
        else:
            yield (u, v, m + o, x, y, e + d), f * s * h


def branch(word):
    for j in range(1, len(word)):
        a = lift(word[:j])
        if a:
            b = lift(word[j:])
            for term, coeff in a:
                f = coeff * sign((term[0] | (term[1] << 4)).bit_count())
                for other in b:
                    yield from multiply((term, f), other)


@lru_cache(300000)
def lift(word):
    if len(word) == 1:
        return (((word[0], 0, 0, 0, 0, 0), 1),)
    out = {}
    for (i, j, w, x, y, e), h in branch(word):
        for k, exponent in enumerate((w, x, y)):
            if j & (1 << k):
                break
            if exponent:
                term = (i, j | (1 << k), w - (k == 0), x - (k == 1), y - (k == 2), e)
                add(out, term, -h * sign(i.bit_count()))
                break
    return tuple(out.items())


@cache
def transfer(word):
    out = {}
    for (i, j, w, x, y, e), h in branch(word):
        if j == w == x == y == 0:
            add(out, (i, e), h)
    return out


def symbol(row, e=1):
    _, w, v = row
    return transfer(w).get((v, e), 0)


# Lift the reduced bar cycles, retaining the homotopies in each contraction.
def minimize(A):
    V = A.cells
    assert not any(compose(A, A.d, A.d, A))
    d = [x.copy() for x in A.d]
    lifts = identity(A)
    incoming = [set() for _ in V]
    for i, r in enumerate(d):
        for j in r:
            incoming[j].add(i)
    units = [(i, j) for i, r in enumerate(d) for j in r if V[i][:2] == V[j][:2]]
    order = []
    keep = set(range(len(V)))
    while units:
        a, b = units.pop()
        if a not in keep or b not in d[a]:
            continue
        keep.remove(a)
        keep.remove(b)
        neginv = -pow(d[a][b], -1, P)
        for i in sorted(incoming[b]):
            if i == a:
                continue
            factor = d[i][b] * neginv
            for j, c in d[a].items():
                if allowed(V[i], V[j]):
                    add(d[i], j, c * factor)
                    if j in d[i]:
                        incoming[j].add(i)
                        if V[i][:2] == V[j][:2]:
                            units.append((i, j))
                    else:
                        incoming[j].discard(i)
            for j, c in lifts[a].items():
                if allowed(V[i], V[j]):
                    add(lifts[i], j, c * factor)
        order.append(
            (a, b, -neginv, {j: c * neginv for j, c in d[a].items() if j != b})
        )
        for i in (a, b):
            for j in incoming[i]:
                d[j].pop(i, None)
            for j in d[i]:
                incoming[j].discard(i)
    idx = {i: k for k, i in enumerate(sorted(keep))}
    M = Complex(
        [V[i] for i in idx], [{idx[j]: c for j, c in d[i].items()} for i in idx]
    )
    projection = [{} for _ in V]
    for i, k in idx.items():
        projection[i][k] = 1
    h = [{} for _ in V]
    for a, b, u, ts in reversed(order):
        for j, f in lifts[a].items():
            add(h[b], j, f * u)
        for t, c in ts.items():
            for j, f in h[t].items():
                if allowed(V[b], V[j]):
                    add(h[b], j, c * f)
            for j, u in projection[t].items():
                if allowed(V[b], M.cells[j]):
                    add(projection[b], j, c * u)
    inclusion = [lifts[i] for i in idx]
    check_chain(M, inclusion, A)
    check_chain(A, projection, M)
    assert compose(M, inclusion, projection, M) == identity(M)
    assert not any(compose(M, M.d, M.d, M))
    return M, inclusion, projection, h


class Power:
    def __init__(self, A, idx):
        self.raw, self.index = A, idx
        self.keys = list(idx)
        self.M, self.inc, self.proj, self.h = minimize(A)


def powers(pattern, m):
    stages = [Power(*bar(pattern))]
    for _ in range(m - 1):
        stages.append(Power(*join(stages[-1].M, stages[0].M)))
    return stages


def decompose(v, pivots):
    x, y = v.copy(), {}
    while x and (i := max(x)) in pivots:
        b, a = pivots[i]
        t = x[i]
        for k, c in b.items():
            add(x, k, -t * c)
        for k, c in a.items():
            add(y, k, t * c)
    return x, y


def cycles(st):
    M = st[-1].M
    D, R = trace(M), rotation(st)
    pivots = {}
    xs = []
    for i in sorted(D):
        if M.cells[i][2] == len(st):
            v = D[i].copy()
            for j, c in R[i].items():
                add(v, j, c)
            add(v, i, -1)
        elif M.cells[i][2] == len(st) + 1:
            v = D[i]
        else:
            continue
        r, w = decompose(v, pivots)
        add(w, i, -1)
        if r:
            t = pow(r[max(r)], -1, P)
            pivots[max(r)] = (
                {j: t * c % P for j, c in r.items()},
                {j: -t * c % P for j, c in w.items()},
            )
        else:
            x = {k: c for k, c in w.items() if M.cells[k][2] == len(st)}
            if x:
                xs.append(x)
    return xs


def ladder(st):
    # Each level contracts a single factor. A slot is a pair
    # (block, raw?) implicit in the cell list.
    C = [st[0].raw.cells] * len(st)
    for i in range(len(st)):
        B = C.copy()
        B[i] = st[0].M.cells
        yield C, B, i, st[0]
        C = B
    for s in st[1:]:
        B = [s.M.cells] + C[2:]
        yield C, B, 0, s
        C = B


def change(v, C, B, i, s, kind):
    out = {}
    for t, coef in v.items():
        count = int(len(C) != len(B))
        j = t[i] if not count or kind == "inc" else s.index[t[:2]]
        if kind == "h":
            coef *= sign(sum(C[a][t[a]][2] for a in range(i)))
        for k, c in getattr(s, kind)[j].items():
            if kind == "proj":
                u = t[:i] + (k,) + t[i + 1 + count :]
            else:
                u = (
                    t[:i]
                    + (s.keys[k] if count else (k,))
                    + t[i + 1 + int(count and kind == "h") :]
                )
            T = C if kind == "h" else B
            assert len(u) == len(T)
            if all(path(T[a][u[a]][0], T[a - 1][u[a - 1]][1]) for a in range(len(T))):
                add(out, u, coef * c)
    return out


def raw(st, x):
    a = inc(x, None, st)
    v = minus({u[-1:] + u[:-1]: c for u, c in a.items()}, a)
    b, hs = project(v, st)
    K = st[-1].M
    y = solve(
        b, {i: c for i, c in sorted(trace(K).items()) if K.cells[i][2] == len(st) + 1}
    )
    return a, inc(y, hs, st)


def vertex(t):
    return (t // 2, t % 2)


def ht(t):
    return t // 2 + t % 2


def arrow(i, j):
    return {0: 0, 1: 4, 2: 2, 3: 6}[j - i] if j >= i else 15 ^ arrow(j, i)


def rescale(i, j, m):
    if m == 0:
        return sign(ht(i))
    if m == 4:
        return sign(i // 2)
    if m in (2, 6, 15):
        return 1
    return rescale(j, i, m ^ 15) * sign(ht(j)) * binary(m ^ 15, m)


def to_rows(blocks):
    signs = sign(sum(r * (len(b) - 1) for r, b in enumerate(blocks)))
    letters = []
    for i, q in enumerate(blocks):
        letters.append((blocks[i - 1][-1], q[0], 15 ^ arrow(q[0], blocks[i - 1][-1])))
        letters.extend((s, t, arrow(s, t)) for s, t in zip(q, q[1:]))
    if len(letters) == 2 * len(blocks):
        for j in range(len(blocks[-1])):
            w = letters[-j:] + letters[:-j]
            yield (
                (vertex(w[0][0]), tuple(m for i, t, m in w), 15),
                signs * sign(j + ht(w[0][0])) * prod_sign(w),
            )
    else:
        assert len(letters) == 2 * len(blocks) + 1
        i, t, bit = letters[0]
        yield (
            (vertex(t), tuple(m for i, t, m in letters[1:]), 15 ^ bit),
            signs * sign(ht(t)) * prod_sign(letters[1:]) * rescale(t, i, 15 ^ bit),
        )


def prod_sign(w):
    f = 1
    for i, t, m in w:
        f *= rescale(i, t, m)
    return f


def make_L(a, b, s):
    L = {}
    for d in (a, b):
        for u, c in d.items():
            for row, t in to_rows([s.keys[k] for k in u]):
                add(L, row, c * t)
    return L


def pairing(L):
    # Evaluate Q,Z and the linear form in g by transposing the bracket.
    direct = [0, 0]
    adj_a, adj_g = {}, {}
    for row, f in L.items():
        s, w, v = row
        direct[0] += f * symbol(row, 2)
        direct[1] += f * symbol(row, 3)
        start = s
        for j in range(10):
            h = sum(map(degree, w[j : j + 9])) - 8
            end = start
            for m in w[j : j + 9]:
                end = move(end, m)
            for t in steps:
                if degree(t) == h and move(start, t) == end:
                    factor = symbol((s, w[:j] + (t,) + w[j + 9 :], v))
                    if factor:
                        add(adj_a, (start, w[j : j + 9], t), f * factor)
            if j < 9:
                for (t, e), c in transfer(w[j : j + 10]).items():
                    if e == 1 and t:
                        assert t in steps and move(start, t) == move(end, w[j + 9])
                        add(
                            adj_g,
                            (s, w[:j] + (t,) + w[j + 10 :], v),
                            -f * c * sign(sum(degree(m) - 1 for m in w[:j])),
                        )
            start = move(start, w[j])
    print("Bracket terms", len(adj_a), len(adj_g), flush=True)
    return direct, adj_a, adj_g


def minus(v, w, t=1):
    out = v.copy()
    for k, c in w.items():
        add(out, k, -t * c)
    return out


def transpose(N):
    out = {}
    for row, t in N.items():
        for k, c in boundary(row).items():
            add(out, k, t * c)
    return out


def push(M):
    N = {}
    for row, coeff in M.items():
        s, w, v = row
        while v in (9, 11, 13):
            f = 15 ^ v
            start = move(s, v)
            t = (start, (f,) + w, 15)
            z = binary(f, v) * coeff
            add(N, t, z)
            s, w, v = start, t[1][:-1], 15 ^ w[-1]
            coeff = -binary(v, t[1][-1]) * z
    return N


def encode(s, w, v, st):
    # distinguished 0 with first DA, or distinguished DA
    if v == 15:
        letters = w
        first = 2 * s[0] + s[1]
        extra = 1
    else:
        letters = (15 ^ v,) + w
        i, j = move(s, v)
        first = 2 * i + j
        extra = rescale(2 * s[0] + s[1], first, v)
    blocks = []
    u = first
    for j, m in enumerate(letters):
        end = move(vertex(u), m)
        t = 2 * end[0] + end[1]
        if j or v == 15:
            extra *= rescale(u, t, m)
        if m & 1:
            blocks.append((t,))
        else:
            blocks[-1] += (t,)
        u = t
    assert len(blocks) == 5 and u == first
    return tuple(st[0].index[b] for b in blocks), extra * sign(
        sum(i * (len(b) - 1) for i, b in enumerate(blocks))
    )


def project(v, st):
    hs = []
    for lev in ladder(st):
        hs.append(change(v, *lev, "h"))
        v = change(v, *lev, "proj")
    return {k: c for (k,), c in v.items()}, hs


def inc(y, hs, st):
    v = {(k,): c for k, c in y.items()}
    for C, B, i, s in reversed(list(ladder(st))):
        v = change(v, B, C, i, s, "inc")
        if hs:
            v = minus(v, hs.pop(), -1)
    return v


def solve(target, cols):
    pivots = {}
    for i, v in cols.items():
        b, y = decompose(v, pivots)
        if b:
            add(y, i, -1)
            t = pow(b[max(b)], -1, P)
            pivots[max(b)] = (
                {j: c * t % P for j, c in b.items()},
                {j: -c * t % P for j, c in y.items()},
            )
    r, y = decompose(target, pivots)
    assert not r, r
    return y


def second(M):
    # Seek N with N delta = M in the five-block cone.
    st = powers("3333", 5)
    raw = st[0]
    K = st[-1].M
    D = trace(K)
    N = push(M)
    residual = minus(M, transpose(N))
    assert all(r[2] in (15, 0, 2, 4, 6) for r in residual)
    # Unit rows starting at a dual arrow determine the first cone component.
    X = {}
    for (s, w, v), c in residual.items():
        if v == 15 and w[0] & 1:
            k, f = encode(s, w, v, st)
            add(X, k, c * f)
    b, hs = project(X, st)
    y = solve(b, {i: v for i, v in sorted(D.items()) if K.cells[i][2] == 5})
    W = inc(y, hs, st)
    L = make_L(W, {}, raw)
    # Subtract the lift and solve for the remaining dual rows.
    residual = minus(residual, transpose(L), -1)
    assert all(r[2] != 15 for r in residual)
    N = minus(N, L)
    Y = {}
    for (s, w, v), c in residual.items():
        k, f = encode(s, w, v, st)
        add(Y, k, c * f)
    b, _ = project(Y, st)
    cols = {}
    for i in sorted(D):
        if K.cells[i][2] == 6:
            cols[i] = D[i]
        elif K.cells[i][2] == 5:
            x = inc({i: 1}, None, st)
            cols[i] = minus(
                project(minus(x, {u[-1:] + u[:-1]: c for u, c in x.items()}), st)[0],
                {k + len(K): c for k, c in D[i].items()},
            )
    sol = solve(b, cols)
    reduced = {i: c for i, c in sol.items() if K.cells[i][2] == 5}
    Z = inc(reduced, None, st)
    E = minus(Y, minus(Z, {u[-1:] + u[:-1]: c for u, c in Z.items()}))
    b, hs = project(E, st)
    y = solve(b, {i: v for i, v in sorted(D.items()) if K.cells[i][2] == 6})
    U = inc(y, hs, st)

    f1 = make_L(Z, {}, raw)
    f2 = make_L({}, U, raw)

    return minus(minus(N, f1, -1), f2, -1)


def valid(r, n, drop):
    s, w, v = r
    assert len(w) == n and v in (0, *steps)
    assert degree(v) + drop == sum(map(degree, w))
    u = s
    assert u in V
    for m in w:
        assert m in steps
        u = move(u, m)
        assert u in V
    assert u == move(s, v)


V = {vertex(i) for i in range(8)}


def row_count(n, drop):
    # Count compatible words by endpoints and ordinary degree.
    F = {(u, u, 0): 1 for u in V}
    for _ in range(n):
        G = {}
        for (u, s, d), c in F.items():
            for m in steps:
                t = move(s, m)
                if t in V and d + degree(m) <= drop + 2:
                    k = u, t, d + degree(m)
                    G[k] = G.get(k, 0) + c
        F = G
    return sum(
        c
        for (u, t, d), c in F.items()
        for m in (0, *steps)
        if move(u, m) == t and degree(m) == d - drop
    )


def certificate():
    st = powers(S, 9)
    x = cycles(st)[0]
    a, b = raw(st, x)
    print("Lifted nine-block cycles", len(a), len(b), flush=True)
    return make_L(a, b, st[0])


def verify():
    assert __debug__
    counts = (row_count(9, 8), row_count(10, 8), row_count(18, 16))
    print("Rows", counts, flush=True)
    assert counts == (970022, 1447408, 78123107780)
    L = certificate()
    for r in L:
        valid(r, 18, 16)
    assert not transpose(L)
    print("L delta = 0, support", len(L), flush=True)
    assert len(L) == 172374
    (q, z), A1, A2 = pairing(L)
    M = minus(A1, A2, -1)
    for r in M:
        valid(r, 9, 8)
    N = second(M)
    for r in N:
        valid(r, 10, 8)
    assert transpose(N) == M
    assert (len(N), len(M)) == (4697, 405)
    t = sum(symbol(r) * f for r, f in N.items())
    print("N delta = L [A,-], supports", len(N), len(M))
    print("LQ LZ NA", q % 3, z % 3, t % 3)
    assert (q % 3, z % 3, t % 3) == (2, 2, 0)
    kappa = ((q - 2 * t) * pow(z, -1, 3)) % 3
    assert kappa == 1
    print("kappa =", kappa)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to verify the certificates.")
    verify()
