"""Integral order-four splitting and cyclic gauge ambiguity."""

from collections import Counter, defaultdict
from heapq import heapify, heappop, heappush
from itertools import combinations, permutations
from math import gcd
from verify_e12_higgs_shuffle import pieces, differential, column
from verify_e12_higgs_cyclic_four import rotations, orbit
from verify_e12_higgs_five_cyclic import sign, cells, matrix, labels


# U records the integral pivot factors and the primitive pivot columns.
# aux carries the projection of the contractions modulo four while the
# columns of the four-letter differential are eliminated over Z.
def reduce1(cols, U, n, aux, history=None):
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
            history.append((j, {k: p * c for k, c in rv.items()}))
        if aux:
            for k, c in rv.items():
                aux[k] = [(x - p * c * y) % 4 for x, y in zip(aux[k], aux[j])]
            aux[j] = []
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


def snf(cols, aux=None):
    U = []
    ker = []
    n = 1
    while cols:
        _, cols = reduce1(cols, U, n, aux)
        if aux:
            ker.extend(w for v, w in zip(cols, aux) if not v and w)
            aux = [w for v, w in zip(cols, aux) if v]
        cols = [v for v in cols if v]
        if cols:
            g = gcd(*(c for v in cols for c in v.values()))
            cols = [{i: c // g for i, c in v.items()} for v in cols]
            assert g > 1
            n *= g
    return U, ker


def read(z, U):
    z = dict(z)
    ans = 0
    k = 0
    for n, i, v in U:
        c = z.pop(i, 0)
        if n % 2 == 0:
            a = c % 4 if n % 4 == 0 else c % 2
            if n % 4 == 0:
                assert a % 2 == 0
                a //= 2
            ans += a << k
            k += 1
        if c:
            for j, t in v.items():
                z[j] = (z.get(j, 0) - c * t) % 4
    assert all(c % 4 == 0 for c in z.values())
    return ans


def perm(z, g, I, B):
    d = {}
    for i, c in z.items():
        w, J = B[i]
        w = tuple(g[j] for j in w)
        J = tuple(g[j] for j in J)
        h = I[min(rotations((w, tuple(sorted(J))), 5))]
        d[h] = c * sign(J)
    return d


def rk(mat):
    piv = {}
    for v in mat:
        while v:
            i = v.bit_length() - 1
            if i not in piv:
                piv[i] = v
                break
            v ^= piv[i]
    return len(piv)


def zeroroot(z, I, B, k, positive=False):
    changes = {0: (3, 1), 2: (1, -1)}
    if positive:
        changes = {1: (2, 1), 3: (0, -1)}
    d = Counter()
    for i, c in z.items():
        w, J = B[i]
        opts = []
        for j, a in enumerate(w):
            if a in changes:
                opts.append((j, changes[a]))
        for j, a in enumerate(J):
            if (a ^ 1) in changes:
                b, s = changes[a ^ 1]
                opts.append((j + 5, (b ^ 1, s)))
        for L in combinations(opts, k):
            cf = c
            W = list(w + J)
            for j, (a, s) in L:
                W[j] = a
                cf *= s
            T = tuple(W[5:])
            if len(set(T)) != 4:
                continue
            cf *= sign(T)
            h = I[min(rotations((tuple(W[:5]), tuple(sorted(T))), 5))]
            d[h] += cf
    return {j: c for j, c in d.items() if c}


def edge(w, J, idx):
    x, b, c, d = w
    # contraction x with third of delta=(i,j,f)+(j,f,i)+(f,i,j)
    # x=e gives i,j ; x=dual i or j gives j,f or f,i.
    for i, j in combinations(range(10), 2):
        if i in J or j in J:
            continue
        if x == 10:
            y = (i, j)
        elif x == i ^ 1:
            y = (j, 11)
        elif x == j ^ 1:
            y = (11, i)
        else:
            continue
        K = (i, j) + J
        yield idx[min(rotations((y + (b, c, d), tuple(sorted(K))), 5))], sign(K)


def coord(mat):
    piv = {}
    for v in mat:
        while v:
            i = (v & (-v)).bit_length() - 1
            if i not in piv:
                piv[i] = v
                break
            v ^= piv[i]
    assert len(piv) == 20
    sol = 1 << next(i for i in range(21) if i not in piv)
    for i, v in sorted(piv.items(), reverse=True):
        if (v & sol).bit_count() % 2:
            sol |= 1 << i
    return sol


def reps(U):
    return [
        {i: n // 2, **{j: c * (n // 2) for j, c in v.items()}}
        for n, i, v in U
        if n % 2 == 0
    ]


def project(U):
    rows = {}
    q = 0
    for n, i, v in U:
        if n % 2 == 0:
            rows[i] = q
            q += 1
    z = [0] * q
    for n, i, v in reversed(U):
        a = list(z)
        if i in rows:
            a[rows[i]] = 1
        for j, c in v.items():
            if j in rows:
                a = [(m - c * l) % 4 for m, l in zip(a, rows[j])]
        if any(a):
            rows[i] = a
        elif i in rows:
            del rows[i]
    return rows, q


def shifts(U, I, X, Y, signed=True):
    if signed:
        X = [x for x in X if orbit(x, 4, -1)]
        Y = [x for x in Y if orbit(x, 4, -1)]
    idx = {x: i for i, x in enumerate(Y)}
    D = []
    aux = []
    lines, N = project(U)
    for x in X:
        terms = orbit(x, 4, -1) if signed else [(x, 1)]
        D.append(
            column(
                ((w, d * c) for v, d in terms for w, c in differential(*v) if w in idx),
                idx,
            )
        )
        col = [0] * N
        for v, d in terms:
            for i, c in edge(*v, I):
                if i in lines:
                    col = [(m + c * d * l) % 4 for m, l in zip(col, lines[i])]
        aux.append(col)
    M, K = snf(D, aux)
    assert len(K) + len(M) == len(X)
    last = U[-1][0] % 4 == 0
    if last:
        assert all(v[-1] % 2 == 0 for v in K)
        for v in K:
            v[-1] //= 2
    data = [sum((c % 2) << i for i, c in enumerate(v)) for v in K]
    print(
        "shift",
        len(X),
        len(Y),
        Counter(n for n, _, _ in M),
        N,
        rk(data),
        sum(c != 0 for c in data),
    )
    return data


def detector():
    size = 6
    A, B = list(labels(size, 3)), list(labels(size, 4))
    assert (len(A), len(B)) == (2016, 1104)
    idx = {x: i for i, x in enumerate(B)}
    D = matrix(A, B, size)
    z = {idx[(J + (11,), J)] for J in combinations(range(size), 4)}
    r = set()
    for a, b in combinations(range(0, size, 2), 2):
        J = (a, a + 1, b, b + 1)
        # Dual words to the test inputs. Each orbit has length five.
        for w in [J + (11,), (a, a + 1, 10, 11, 11), (b, b + 1, 10, 11, 11)]:
            for p in set(permutations(w)):
                r.add(idx[min(rotations((p, J), 5))])
    assert len(r) == 144
    piv = {}
    for y in D:
        a = sum(c for i, c in y.items() if i in r)
        assert a % 2 == 0
        c = (a // 2) % 2
        v = sum(1 << i for i, b in y.items() if b % 2)
        while v:
            i = v.bit_length() - 1
            if i not in piv:
                piv[i] = v, c
                break
            u, q = piv[i]
            v ^= u
            c ^= q
        assert v or c == 0
    sol = 0
    for i, (v, c) in sorted(piv.items()):
        if (c + (v & sol).bit_count()) % 2:
            sol |= 1 << i
    row = [(i in r) + 2 * ((sol >> i) & 1) for i in range(len(B))]
    assert all(sum(row[i] * c for i, c in y.items()) % 4 == 0 for y in D)
    a = sum(row[i] for i in z) % 4
    assert (len(piv), sol.bit_count(), a) == (908, 414, 1)
    print("order-four test", len(r), len(piv), sol.bit_count(), a)
    return dict(zip(B, row))


def no_extension(B, I, U):
    # Weight-zero H^4 / 2. Use actual integral cycles for the free part:
    # every pivot of d_+ on the remaining coordinates is a unit.
    used = {i for _, i, _ in U}
    jj = [i for i in range(len(B)) if i not in used]
    hist = []
    n, cols = reduce1(matrix([B[i] for i in jj], cells(5)[(0,) * 5]), [], 1, None, hist)
    assert n == 4745 and not any(cols)
    piv = {j for j, _ in hist}
    free = []
    V = [{i: 1, **v} for n, i, v in U if n % 2 == 0]
    for i in range(len(jj)):
        if i in piv:
            continue
        free.append(jj[i])
        z = {i: 1}
        for j, h in reversed(hist):
            if sum(c * z.get(k, 0) for k, c in h.items()) % 2:
                z[j] = 1
        V.append({jj[j]: c for j, c in z.items()})
    assert len(V) == 91 and len(free) == 70

    def read2(z):
        z = dict(z)
        row = []
        for n, i, v in U:
            c = z.pop(i, 0) % 2
            if n % 2 == 0:
                row.append(c)
            if c:
                for j, t in v.items():
                    z[j] = (z.get(j, 0) - t) % 2
        row.extend(z.get(i, 0) % 2 for i in free)
        return sum(c << i for i, c in enumerate(row))

    assert all(read2(z) == 1 << i for i, z in enumerate(V))
    Z = read2({I[J + (11,), J]: 1 for J in combinations(range(10), 4)})
    assert Z != 0
    mat = []
    trace = []
    for ii in range(5):
        g = list(range(12))
        if ii == 4:
            g[0], g[1] = 1, 0
        else:
            j = 2 * ii
            g[j : j + 4] = g[j + 2 : j + 4] + g[j : j + 2]
        mat.extend(read2(perm(z, g, I, B)) ^ (1 << i) for i, z in enumerate(V))
        trace.append(rk(mat))
    trace.append(rk(mat + [Z]))
    assert trace == [38, 67, 81, 87, 89, 89]
    print("full P/2, cumulative ranks with Z_4:", trace)


def verify():
    a, b = map(cells, (3, 4))
    L, R = map(lambda r: pieces(4, r, 6 - r), (2, 3))
    zero = (0,) * 5
    A, B = a[zero], b[zero]
    I = {x: i for i, x in enumerate(B)}
    U, _ = snf(matrix(A, B))
    V = reps(U)
    assert len(V) == 21 and all(read(z, U) == 1 << i for i, z in enumerate(V))
    assert read({I[J + (11,), J]: 2 for J in combinations(range(10), 4)}, U) == 1 << 20
    mat = []
    trace = []
    raw = detector()
    primal = []
    fixed_trace = []

    def fixed(v, n):
        primal.extend(
            sum(((a >> j) & 1) << i for i, a in enumerate(v)) for j in range(n)
        )
        fixed_trace.append(rk(primal))

    def ev(W):
        coeffs = [sum(raw.get(B[j], 0) * c for j, c in z.items()) % 4 for z in W]
        assert all(x % 2 == 0 for x in coeffs)
        return sum((v // 2) << i for i, v in enumerate(coeffs))

    for ii in range(5):
        g = list(range(12))
        if ii == 4:
            g[0], g[1] = 1, 0
        else:
            j = 2 * ii
            g[j : j + 4] = g[j + 2 : j + 4] + g[j : j + 2]
        W = [perm(z, g, I, B) for z in V]
        mat.extend(read(z, U) ^ (1 << i) for i, z in enumerate(W))
        trace.append(rk(mat))
        fixed(mat[-21:], 21)
        if ii == 2:
            assert ev(V) == 1835014 and ev(W) == 1327633
            print("standard test, after swapping planes 3,4:", ev(V), ev(W))
    for k in (1, 2):
        wt = (k, k, 0, 0, 0)
        M, _ = snf(matrix(a[wt], b[wt]))
        mat.extend(read(zeroroot(z, I, b[wt], k), U) for z in reps(M))
        J = {x: i for i, x in enumerate(b[wt])}
        fixed([read(zeroroot(z, J, B, k, True), M) for z in V], len(reps(M)))
        trace.append(rk(mat))
    trace.append(rk(mat + [1 << 20]))
    sol = coord(mat)
    assert trace == [6, 12, 16, 18, 19, 20, 20, 21]
    assert sol == 1580235 and all((v & sol).bit_count() % 2 == 0 for v in mat)
    print("cumulative ranks, normalized row:", trace, sol)
    assert fixed_trace == [6, 12, 16, 18, 18, 19, 19]
    line = coord(primal + [sol])
    assert all((v & line).bit_count() % 2 == 0 for v in primal + [sol])
    print("fixed vector in the kernel:", fixed_trace, line)
    no_extension(B, I, U)
    expected = [21, 7, 2, 3, 1, 1]
    weights = [wt for wt in sorted(b) if sum(wt) <= 4 and wt[0] <= 2]
    assert len(weights) == len(expected)
    for wt, d in zip(weights, expected):
        if wt != zero:
            I = {x: i for i, x in enumerate(b[wt])}
            U, _ = snf(matrix(a[wt], b[wt]))
        assert len(reps(U)) == d
        print("weight", wt)
        row = shifts(U, I, L[wt], R[wt])
        assert set(row) == ({0, 1 << 20} if wt == zero else {0})
        assert rk(shifts(U, I, L[wt], R[wt], False)) == d


if __name__ == "__main__":
    verify()
