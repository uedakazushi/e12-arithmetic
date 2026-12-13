"""Integral five-cycle Higgs computation and the order-four detector.

The unit-column test uses two sparse dictionaries per matrix entry.
No modular sampling. The test of 1-forms is explicitly over F_3.
"""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product, permutations
from math import factorial, prod
from verify_e12_higgs_shuffle import (
    STAGE,
    weight,
    dominant,
    differential,
    column,
    pieces,
)
from verify_e12_higgs_cyclic_four import rotations


def cells(r):
    groups = defaultdict(list)
    for word in product(range(12), repeat=5):
        if sum(STAGE[i] for i in word) != 8 - r:
            continue
        if min(word[j:] + word[:j] for j in range(5)) != word:
            continue
        groups[weight(word)].append(word)
    ans = defaultdict(list)
    for w, words in groups.items():
        for J in combinations(range(10), r):
            v = tuple(i - j for i, j in zip(w, weight(J)))
            if dominant(v):
                ans[v].extend((a, J) for a in words)
    for v in ans:
        ans[v].sort()
    return ans


from heapq import heappop, heappush, heapify
from math import gcd


def matrix(src, dst, size=10):
    idx = {x: i for i, x in enumerate(dst)}
    cols = []
    for x in src:
        col = Counter()
        for z, c in differential(*x):
            if max(z[1]) >= size:
                continue
            y = min(rotations(z, 5))
            col[idx[y]] += c
        f = 5 if len(set(x[0])) == 1 else 1
        assert all(c % f == 0 for c in col.values())
        cols.append({i: c // f for i, c in col.items() if c})
    return cols


def reduce1(cols):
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

    return rank, [v for v in cols if v]


def labels(n, r):
    uf = defaultdict(list)
    for J in combinations(range(n), r):
        uf[weight(J)].append(J)
    for w in product((*range(n), 10, 11), repeat=5):
        if sum(STAGE[i] for i in w) != 8 - r:
            continue
        if min(w[j:] + w[:j] for j in range(5)) != w:
            continue
        for J in uf[weight(w)]:
            yield w, J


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
    return [(tuple(i ^ 1 for i in B[j][0]), B[j][1]) for j in sorted(r)]


def sign(w):
    return (-1) ** sum(a > b for a, b in combinations(w, 2))


def extcells(r):
    ans = defaultdict(list)
    for w in combinations(range(12), 5):
        if sum(STAGE[i] for i in w) != 8 - r:
            continue
        for J in combinations(range(10), r):
            v = tuple(i - j for i, j in zip(weight(w), weight(J)))
            if dominant(v):
                ans[v].append((w, J))
    return ans


def extmatrix(src, dst):
    index = {x: i for i, x in enumerate(dst)}
    return [
        column(
            (
                ((tuple(sorted(w)), J), sign(w) * a)
                for (w, J), a in differential(*x)
                if len(set(w)) == 5
            ),
            index,
        )
        for x in src
    ]


def rank(cols, p=3):
    piv = {}
    for v in cols:
        v = {i: x % p for i, x in v.items() if x % p}
        while v:
            i = max(v)
            u = v[i]
            if i not in piv:
                piv[i] = {j: c * pow(u, -1, p) % p for j, c in v.items()}
                break
            for j, c in piv[i].items():
                z = (v.get(j, 0) - u * c) % p
                if z:
                    v[j] = z
                else:
                    v.pop(j, None)
    return len(piv)


def solve():
    a, b, c = map(lambda r: pieces(3, r, 4 - r), (0, 1, 2))
    sy = defaultdict(list)
    for t in combinations_with_replacement(range(10), 4):
        if dominant(weight(t)):
            sy[weight(t)].append(
                {(y[:3], (y[3] ^ 1,)): 1 for y in set(permutations(t))}
            )
    for k in sorted(b):
        mid = {x: i for i, x in enumerate(b[k])}
        dst = {x: i + len(mid) for i, x in enumerate(c[k])}
        D = [column(differential(*x), mid) for x in a[k]]
        B = [{mid[x]: c for x, c in t.items()} for t in sy[k]]
        R = []
        for x in b[k]:
            v = column(differential(*x), dst)
            y = rotations(x, 3)[1]
            if y != x:
                v[mid[x]] = 1
                v[mid[y]] = -1
            R.append(v)
        dim = len(a[k]) + len(b[k]) - rank(D + R)
        dim2 = rank(D + B)
        assert dim == dim2
        print(k, len(a[k]), len(b[k]), len(c[k]), dim, dim2, len(B))


def factors(cols):
    ans = {}
    g = 1
    while cols:
        r, cols = reduce1(cols)
        ans[g] = r
        if not cols:
            break
        h = gcd(*(c for v in cols for c in v.values()))
        assert h > 1
        cols = [{i: c // h for i, c in v.items()} for v in cols]
        g *= h
    return ans


def size(k):
    return (
        2 ** sum(bool(i) for i in k)
        * factorial(5)
        // prod(factorial(v) for v in Counter(k).values())
    )


def cyclic():
    a, b, c = map(cells, (3, 4, 5))
    lo, md = map(extcells, (3, 4))
    total = Counter()
    for wt in sorted(b):
        x = factors(matrix(a[wt], b[wt]))
        y = factors(matrix(b[wt], c[wt]))
        ex = factors(extmatrix(lo[wt], md[wt]))
        assert set(x) <= {1, 2, 6, 12} and set(y) <= {1}
        r = len(b[wt]) - sum(x.values()) - sum(y.values())
        assert r == len(md[wt]) - sum(ex.values()) >= 0
        n = size(wt)
        for j in (2, 6, 12):
            total[j] += n * x.get(j, 0)
        total["free"] += n * r
        print(wt, n, len(b[wt]), x, y, len(md[wt]), sum(ex.values()), r)
    assert set(md) <= set(b)
    assert total == {2: 717, 6: 53, 12: 1, "free": 8910}
    print("total", total)


if __name__ == "__main__":
    cyclic()
    solve()
    detector()
