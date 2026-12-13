#!/usr/bin/env python3
"""Third coefficient of [3] from the spherical grid in characteristic three."""

from collections import Counter
from heapq import heappop, heappush
from math import factorial

from verify_e12_hasse_eighteen import (
    OTHER,
    SIMPLE,
    WORDS5,
    Complex,
    P,
    add,
    allowed,
    apply,
    bar,
    classify,
    detect,
    homology,
    join,
    path,
    powers,
    rank,
    word,
)


def height():
    """Coefficient of (wxyz)^26 in W^26, with z^2=13 factors, c_8=-c_4^2."""
    variables = {
        (i, j): 42 - 6 * i - 14 * j
        for i in range(6)
        for j in range(3)
        if 4 <= 42 - 6 * i - 14 * j <= 26
    }
    assert sorted(variables.values()) == [4, 8, 10, 12, 14, 16, 18, 22, 24]
    terms = Counter()

    def expand(a, b, c, n, weights, sgn, den):
        if a == 26:
            assert (26 - b) % 7 == 0 and (26 - c) % 3 == 0
            i = (26 - b) // 7
            j = (26 - c) // 3
            assert 13 + i + j + len(weights) == 26
            ans = (
                factorial(26)
                // (factorial(13) * factorial(i) * factorial(j) * den)
                * sgn
                * (-1) ** (i + j)
            )
            key = tuple(
                sorted(x for w in weights for x in ((4, 4) if w == 8 else (w,)))
            )
            terms[key] += ans
            return
        for (x, y), w in variables.items():
            if w >= n:
                for t in range(1, (26 - a) // w + 1):
                    expand(
                        a + t * w,
                        b + t * x,
                        c + t * y,
                        w + 1,
                        weights + [w] * t,
                        sgn * (-1 if w == 8 and t % 2 else 1),
                        den * factorial(t),
                    )

    expand(0, 0, 0, 0, [], 1, 1)
    assert all(v % 9 == 0 for v in terms.values())
    reduced = {k: v // 9 % 3 for k, v in terms.items()}
    print("B_27 / 9 modulo 3", reduced)
    assert reduced == {
        (4, 22): 1,
        (4, 4, 18): 2,
        (10, 16): 1,
        (12, 14): 1,
        (4, 4, 4, 4, 10): 0,
        (4, 4, 4, 14): 0,
        (4, 10, 12): 0,
    }


def corners():
    full = powers("333333", 23)
    small, candidates, failures = classify(WORDS5)
    assert {word(m) for m in failures} == set(SIMPLE + OTHER)
    for m in small:
        A = powers(word(m), 13)
        assert homology(A[-1].M) == {12: 1}
    yes = candidates - small
    assert yes == {4095} | {4095 - (1 << k) for k in (0, 1, 10, 11)}
    for t in sorted(yes):
        st = powers(word(t), 23)
        for m in range(3, 24, 2):
            H = homology(st[m - 1].M)
            if m in (3, 9, 15):
                expected = {m: 2}, (2, 1, 1)
            elif m == 7:
                expected = {m: 6}, (6, 0, 0)
            elif m == 21:
                expected = ({22: 12}, (12, 0, 0)) if t == 4095 else ({21: 9}, (9, 1, 0))
            else:
                expected = {m + 1: 1}, (1, 1, 1)
            assert H == expected[0]
            assert detect(st[:m], full[:m], next(iter(H))) == expected[1]
    print("Minimal and sufficient masks", [word(m) for m in sorted(yes)])
    assert len(small) == 3 and len(yes) == 5 and len(failures) == 11


# To test H_24 at 23 factors only the underlying complexes are needed.
# Cancel with sparse pivots. The cost key affects performance only.


def shrink(A):
    V = A.cells
    d = A.d
    incoming = [set() for _ in V]
    for i, r in enumerate(d):
        for j in r:
            incoming[j].add(i)
    choices = []

    def offer(i, j):
        if V[i][:2] == V[j][:2]:
            heappush(choices, (len(d[i]) * len(incoming[j]), i, j))

    for i, r in enumerate(d):
        for j in r:
            offer(i, j)
    keep = set(range(len(V)))
    while choices:
        cost, a, b = heappop(choices)
        if a not in keep or b not in d[a]:
            continue
        if len(d[a]) * len(incoming[b]) > cost:
            offer(a, b)
            continue
        keep.remove(a)
        keep.remove(b)
        neginv = -d[a][b]
        for i in list(incoming[b]):
            if i == a:
                continue
            factor = d[i][b] * neginv
            for j, c in d[a].items():
                if allowed(V[i], V[j]):
                    add(d[i], j, c * factor)
                    if j in d[i]:
                        if i not in incoming[j]:
                            incoming[j].add(i)
                            offer(i, j)
                    else:
                        incoming[j].discard(i)
        for i in (a, b):
            for j in incoming[i]:
                d[j].pop(i, None)
            for j in d[i]:
                incoming[j].discard(i)
            d[i].clear()
            incoming[i].clear()
    idx = {i: k for k, i in enumerate(sorted(keep))}
    assert all(V[i][:2] != V[j][:2] for i in idx for j in d[i])
    return Complex(
        [V[i] for i in idx], [{idx[j]: c for j, c in d[i].items()} for i in idx]
    )


def closed(pattern):
    X = M = shrink(bar(pattern)[0])
    for i in range(2, 12):
        M = shrink(join(M, X)[0])
    N = shrink(join(M, X)[0])
    idx = {
        (a, b): m + n
        for a, (u, v, m) in enumerate(M.cells)
        for b, (w, z, n) in enumerate(N.cells)
        if 23 <= m + n <= 25 and path(u, z) and path(w, v)
    }
    rows = {e: i for i, e in enumerate(idx)}
    dims = Counter(idx.values())
    ranks = {}
    lower = {}
    for j in [24, 25]:
        vectors = []
        for (a, b), n in idx.items():
            if n != j:
                continue
            sgn = (-1) ** M.cells[a][2]
            vectors.append(
                {rows[i, b]: c for i, c in M.d[a].items() if (i, b) in rows}
                | {rows[a, k]: sgn * c % P for k, c in N.d[b].items() if (a, k) in rows}
            )
        if j == 24:
            lower = {
                rows[k]: v
                for k, v in zip((k for k in idx if idx[k] == 24), vectors, strict=True)
            }
        else:
            assert all(not apply(lower, v) for v in vectors)
        ranks[j] = rank(sorted(vectors, key=len))

    print(pattern, dims[24], ranks[24], ranks[25])
    assert dims[24] == sum(ranks.values())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    assert P == 3
    height()
    corners()
    for s in SIMPLE + OTHER:
        closed(s)
