#!/usr/bin/env python3
"""Third binary height coefficient. Relative bar sectors over F_2.

A cell (i,j,n) in homological degree n represents a projective
A(-,i) tensor A(j,-). Arrows of matrices are sparse and determined
by a pair of cells. The composition may be zero even for nonzero
coefficients, since each coordinate of the grid may increase only once.
"""
from collections import Counter


def path(i, j):
    return j >= i and j//2-i//2 <= 1 and j % 2 >= i % 2


def allowed(a, b):
    return path(a[0], b[0]) and path(b[1], a[1])


class Complex:
    def __init__(self, cells, d):
        self.cells = cells
        self.d = d

    def __len__(self):
        return len(self.cells)


def bar(pattern):
    vertices = [i for i in range(2*len(pattern)) if int(pattern[i//2]) & (1 << (i % 2))]

    def chains(c):
        yield c
        for t in vertices:
            if t > c[-1] and path(c[-1], t):
                yield from chains(c+(t,))

    index = {s: i for i, s in enumerate(c for t in vertices for c in chains((t,)))}
    cells = [(c[0], c[-1], len(c)-1) for c in index]
    d = [{index[t] for j in range(len(s)) if (t := s[:j]+s[j+1:]) in index}
         for s in index]
    return Complex(cells, d), index


def join(A, B):
    # The intermediate factor DA(j,k) is the dual of A(k,j).
    pairs = ((a, b) for a, X in enumerate(A.cells) for b, Y in enumerate(B.cells)
             if path(Y[0], X[1]))
    index = {ab: i for i, ab in enumerate(pairs)}
    cells = [(A.cells[a][0], B.cells[b][1], A.cells[a][2]+B.cells[b][2])
             for a, b in index]
    d = [{index[t, b] for t in A.d[a] if (t, b) in index}
         | {index[a, t] for t in B.d[b] if (a, t) in index} for a, b in index]
    return Complex(cells, d), index


def identity(C):
    return [{j} for j in range(len(C))]


def compose(A, f, g, B):
    result = []
    for v, col in zip(A.cells, f, strict=True):
        out = set()
        for k in col:
            out.symmetric_difference_update(j for j in g[k] if allowed(v, B.cells[j]))
        result.append(out)
    return result


def check_chain(A, f, B):
    assert len(f) == len(A)
    for i, v in enumerate(f):
        assert all(allowed(A.cells[i], B.cells[k]) and A.cells[i][2] == B.cells[k][2]
                   for k in v)
    assert compose(A, f, B.d, B) == compose(A, A.d, f, B)


def minimize(A):
    # Cancel identity pivots while keeping the inclusion and projection.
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
        for i in list(incoming[b]):
            if i == a:
                continue
            for j in d[a]:
                if allowed(V[i], V[j]):
                    d[i].symmetric_difference_update((j,))
                    incoming[j].symmetric_difference_update((i,))
                    if V[i][:2] == V[j][:2] and j in d[i]:
                        units.append((i, j))
            lifts[i].symmetric_difference_update(j for j in lifts[a] if allowed(V[i], V[j]))
        order.append((a, b, d[a]-{b}))
        for i in (a, b):
            for j in incoming[i]:
                d[j].discard(i)
            for j in d[i]:
                incoming[j].discard(i)
    idx = {i: k for k, i in enumerate(sorted(keep))}
    M = Complex([V[i] for i in idx], [{idx[j] for j in d[i]} for i in idx])
    projection = [set() for _ in V]
    for i, k in idx.items():
        projection[i].add(k)
    for _, b, ts in reversed(order):
        for t in ts:
            projection[b].symmetric_difference_update(j for j in projection[t]
                                                       if allowed(V[b], M.cells[j]))
    inclusion = [lifts[i] for i in idx]
    check_chain(M, inclusion, A)
    check_chain(A, projection, M)
    assert compose(M, inclusion, projection, M) == identity(M)
    assert not any(compose(M, M.d, M.d, M))
    return M, inclusion, projection


class Power:
    def __init__(self, A, idx):
        self.raw, self.index = A, idx
        self.keys = list(idx)
        self.M, self.inc, self.proj = minimize(A)


def powers(pattern, m):
    stages = [Power(*bar(pattern))]
    for _ in range(m-1):
        stages.append(Power(*join(stages[-1].M, stages[0].M)))
    return stages


def compare(stages, target):
    # Compare a set of vertices with the full rectangle.
    first = current = None
    for P, Q in zip(stages, target, strict=True):
        if current is None:
            raw = [{Q.index[c]} for c in P.keys]
        else:
            raw = [{Q.index[i, j] for i in current[a] for j in first[b]
                    if (i, j) in Q.index} for a, b in P.keys]
        current = compose(P.M, P.inc, compose(P.raw, raw, Q.proj, Q.M), Q.M)
        check_chain(P.M, current, Q.M)
        if first is None:
            first = current
    return current


def rotation(stages):
    # M_n -> M_1 * M_(n-1), using M_n -> M_(n-1) * M_1 repeatedly.
    M1 = stages[0].M
    split = [[stages[1].keys[k] for k in col] for col in stages[1].inc]
    for n in range(3, len(stages)+1):
        P, Q = stages[n-1], stages[n-2]
        new = []
        for v, col in zip(P.M.cells, P.inc):
            out = set()
            for key in col:
                a, b = P.keys[key]
                for i, j in split[a]:
                    if (j, b) not in Q.index:
                        continue
                    for t in Q.proj[Q.index[j, b]]:
                        target = M1.cells[i][0], Q.M.cells[t][1]
                        if allowed(v, target) and path(Q.M.cells[t][0], M1.cells[i][1]):
                            out.symmetric_difference_update(((i, t),))
            new.append(out)
        split = new
    # Take the remaining trace factor and rotate it to the inside.
    P = stages[-1]
    D = trace(P.M)
    rot = {}
    for k in D:
        out = set()
        for i, j in split[k]:
            if (j, i) in P.index:
                out.symmetric_difference_update(t for t in P.proj[P.index[j, i]] if t in D)
        rot[k] = out
    for i in D:
        assert apply(D, rot[i]) == apply(rot, D[i])
    return rot


def trace(A):
    inds = {i for i, (a, b, _) in enumerate(A.cells) if path(a, b)}
    return {i: A.d[i] & inds for i in inds}


def apply(f, vector):
    out = set()
    for i in vector:
        out ^= f[i]
    return out


def rank(vs):
    piv = {}
    for a in vs:
        a = set(a)
        while a:
            i = max(a)
            if i not in piv:
                piv[i] = a
                break
            a ^= piv[i]
    return len(piv)


def homology(A):
    D = trace(A)
    dim = Counter(A.cells[i][2] for i in D)
    for n in list(dim):
        r = rank(v for i, v in D.items() if A.cells[i][2] == n)
        dim[n] -= r
        dim[n-1] -= r
    assert all(v >= 0 for v in dim.values())
    return +dim


def detect(stages, target):
    A, B = stages[-1].M, target[-1].M
    m = len(stages)
    h = homology(A)[m]
    if not h:
        return 0, 0, 0
    f = compare(stages, target)
    D, E = trace(A), trace(B)
    R = rotation(stages)
    u = [i for i in D if A.cells[i][2] == m]
    v = [i for i in D if A.cells[i][2] == m+1]
    w = [i for i in E if B.cells[i][2] == m+1]
    # Verify rho^m = 1 on H_m by computing the rank of rho^m+1.
    base = rank(D[i] for i in u) + rank(D[i] for i in v)
    tests = [D[i] for i in v]
    for i in u:
        col = {i}
        for _ in range(m):
            col = apply(R, col)
        tests.append(D[i] | (col ^ {i}))
    assert rank(tests) == base
    # Solve dx=0, (1+rho)x = dy, then append the image of x modulo d.
    # d(x) and (1+rho)x have distinct homological degrees.
    C = [D[i] | ({i} ^ R[i]) for i in u] + [D[i] for i in v]
    flags = C + [{j+len(A) for j in E[i]} for i in w]
    r = rank(C)
    for j, i in enumerate(u):
        flags[j] = flags[j] | {k+len(A) for k in f[i] if k in E}
    img = rank(flags) - r - rank(E[i] for i in w)
    inv = h - (r - rank(D[i] for i in u) - rank(D[i] for i in v))
    if h > 1 and m == 8:
        # Dropping the rotation condition would give a false positive.
        unrotated = [D[i] | {k+len(A) for k in f[i] if k in E} for i in u]
        unrotated.extend({j+len(A) for j in E[i]} for i in w)
        assert rank(unrotated) == rank(D[i] for i in u) + rank(E[i] for i in w) + 1
    return h, inv, img


MINIMUM = {
    2: ('33', '132'),
    4: ('1133', '1233', '1323', '1331', '2233', '2332',
        '3132', '3311', '3312', '3322', '11132', '13222'),
    8: ('1333', '2333', '3331', '3332', '11323', '11332', '12331', '13322',
        '22331', '23311', '23312', '31322', '111322', '113222',
        '313133', '313313', '323133', '323233', '323323', '331313', '332313', '332323')
}


def mask(t):
    return sum(int(a) << (2*i) for i, a in enumerate(t))


def word(m):
    return ''.join(str(m >> (2*i) & 3) for i in range(6))


def verify(m):
    good = {mask(t) << (2*j) for t in MINIMUM[m] for j in range(7-len(t))}
    assert all(a & b != a for a in good for b in good if a != b)
    if m > 2:
        smaller = {mask(t) << (2*j) for t in MINIMUM[m//2] for j in range(7-len(t))}
        assert all(any(a & b == b for b in smaller) for a in good)
    bad = {k for k in range(4096) if not any(k & s == s for s in good)}
    maximal = {k for k in bad if not any((k | 1 << i) in bad
                                        for i in range(12) if not k & 1 << i)}
    counts = Counter(k.bit_count() for k in range(4096) if k not in bad)
    print('Sector', m, 'minimum, maximal failure, sufficient:',
          len(good), len(maximal), 4096-len(bad), sorted(counts.items()))
    assert (len(good), len(maximal), 4096-len(bad)) == {
        2: (9, 40, 1224), 4: (34, 55, 650), 8: (38, 68, 271)
    }[m]
    if m == 8:
        assert counts == {7: 30, 8: 82, 9: 90, 10: 56, 11: 12, 12: 1}
        assert Counter(k.bit_count() for k in good) == {7: 30, 10: 8}
    ref = powers('333333', m)
    assert homology(ref[-1].M) == {m: 1} and detect(ref, ref) == (1, 1, 1)
    print('Full: (raw, reduced) counts', [(len(x.raw), len(x.M)) for x in ref])
    for codes in (good, maximal):
        stats = Counter()
        ambiguous = set()
        for k in sorted(codes):
            stages = powers(word(k), m)
            signature = detect(stages, ref)
            if m == 8 and k in good:
                assert homology(stages[-1].M) == {8: 1}
                assert signature == (1, 1, 1)
            if m == 8 and signature[0] > 1:
                ambiguous.add(word(k))
                print('Nontrivial rotation:', word(k), signature)
            assert signature[-1] == int(k in good), (word(k), signature)
            stats[signature] += 1
        print('Ranks (H, invariants, image):', dict(stats))
        if m == 8 and codes == maximal:
            assert stats == {(0, 0, 0): 61, (4, 2, 0): 7}
            assert ambiguous == {'133133', '233233', '331133', '331233',
                                '331331', '332233', '332332'}


if __name__ == '__main__':
    for sector in (2, 4, 8):
        verify(sector)
