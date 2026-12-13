#!/usr/bin/env python3
"""Integral minors for the nonlinear Tate terms, using the gauge on one square."""

from collections import Counter, defaultdict
from itertools import islice, product

BASE = (4, 10, 12, 16, 18, 22, 24, 28, 30, 36, 42)
X, Y, D = (2, 13), (4, 11), (2, 4, 9)
A = (0, 2, 4, 6, 9, 11, 13, 15)


def partitions(W, d, lo=0):
    if not d:
        yield ()
    for i in range(lo, len(W)):
        if W[i] <= d:
            for rest in partitions(W, d - W[i], i):
                yield (W[i],) + rest


def strings(d):
    if d == 3:
        yield "YYX"
        return
    for s in product("XY", repeat=d - 4):
        code = "YYX" + "".join(s) + "X"
        if "YY" not in code[1:]:
            yield code


def encode(s, split=False):
    return sum(
        (D if i == 2 and split else X if c == "X" else Y for i, c in enumerate(s)), ()
    )


def delta(code):
    # The ordinary composition in the regraded 2 by 2 trivial extension
    # is disjoint union of masks. Non-unit arrows have even degree.
    # Only composable words will be used to query this list.
    out = Counter()
    word = encode(code) + (2,)
    for a in A[1:]:
        if not a & 2:
            out[((a,) + word, a ^ 2)] += 1
            out[(word + (a,), a ^ 2)] += 1
    for j, t in enumerate(word):
        for a in A[1:]:
            if a != t and a & t == a and a ^ t in A:
                v = word[:j] + (a, a ^ t) + word[j + 1 :]
                out[(v, 2)] += (-1) ** (j + 1)
    return out


def test(W):
    alphabet = sorted(W)
    codes = {}
    for d in range(3, 43):
        keys = list(partitions(alphabet, d))
        codes.update(zip(keys, islice(strings(d), len(keys)), strict=True))
    B = defaultdict(list)
    for key, code in codes.items():
        for (word, t), z in delta(code).items():
            if z:
                B[word].append((t, key, z))
    lengths = {len(w) for w in B}
    n = other = 0
    for N in codes:
        if len(N) < 2:
            continue
        w = encode(codes[N[1:]], True) + encode(codes[N[:1]], True) + (2,)
        assert len(w) == 2 * sum(N) + 3
        row = Counter()
        for k in lengths:
            if len(w) - k + 1 not in lengths:
                continue
            for j in range(len(w) - k + 1):
                for t, inner, h in B.get(w[j : j + k], ()):
                    u = w[:j] + (t,) + w[j + k :]
                    for v, outer, z in B.get(u, ()):
                        if v == 2:
                            row[tuple(sorted(inner + outer))] += (-1) ** (j + 1) * h * z
        assert row[N] == 1, (N, row)
        assert all(not z or m == N or m[0] < N[0] for m, z in row.items())
        other += sum(bool(z) and m != N for m, z in row.items())
        n += 1
    print(
        "Weights",
        alphabet,
        "codes",
        len(codes),
        "unit pivots",
        n,
        "off diagonal",
        other,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for extra in ((3, 7, 9, 15, 21), (8, 14), (6,), ()):
        test(BASE + extra)
