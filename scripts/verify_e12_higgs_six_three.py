"""Arity six, p=3. Exact checks of the two finite combinatorial reductions.

The Cech exterior multiplication and the integer descent argument are given
in the text. Here we check the positions of all shorter signed orbits, and
all cut sets with their Koszul signs, independently of the choice of trace.
"""

from collections import Counter
from itertools import product


def period(a):
    return next(j for j in range(1, 7) if a[j:] + a[:j] == a)


def stages():
    # A word fixed by a nonidentity C3 rotation is built from at most
    # two letters. Their stages already determine all exceptional types.
    ans = Counter()
    for w in product(range(3), repeat=6):
        if sum(w) not in range(7, 11) or period(w) > 2:
            continue
        assert sum(w) == 9 and w in ((2, 1) * 3, (1, 2) * 3)
        ans[w] += 1
    assert len(ans) == 2
    print("C3-periodic stage words at stages 7 to 10", list(ans))


def partition(cuts):
    # cuts are the starts of blocks, indexed 0..5.
    j = 0 if 0 in cuts else max(cuts)
    parts = []
    for s in range(6):
        u = (j + s) % 6
        if u in cuts:
            parts.append([])
        parts[-1].append(u)
    assert 0 in parts[0]
    return parts, (-1) ** (j * (6 - j))


def rotate(cuts):
    return frozenset((i + 2) % 6 for i in cuts)


def test(cuts):
    parts, sign = partition(cuts)
    parts2, sign2 = partition(rotate(cuts))
    rparts = [[(j + 2) % 6 for j in v] for v in parts]
    k = rparts.index(parts2[0])
    assert rparts[k:] + rparts[:k] == parts2
    n = sum(map(len, rparts[:k]))
    # The input rotation by two has positive sign. A shifted output
    # has parity the length of the corresponding input block.
    assert sign2 == sign * (-1) ** (n * (6 - n))
    degree = [1 + sum(x % 2 == 0 for x in v) for v in parts]
    if max(degree) > 2:
        return "zero"
    assert all(a + b > 2 for a, b in zip(degree, degree[1:] + degree[:1]))
    if cuts == rotate(cuts):
        assert all(len(v) == len(parts[0]) for v in parts)
        assert len(parts) in (3, 6)
        return "fixed"
    return "free"


def check_partitions():
    counts = Counter()
    for z in range(1, 64):
        cuts = frozenset(i for i in range(6) if z >> i & 1)
        ans = test(cuts)
        assert ans == test(rotate(cuts))
        counts[ans] += 1
    assert counts["fixed"] == 3 and counts["free"] % 3 == 0
    print("63 nonempty cut sets", dict(counts))


if __name__ == "__main__":
    stages()
    check_partitions()
