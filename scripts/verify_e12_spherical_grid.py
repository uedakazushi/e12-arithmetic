"""Finite certificates for the tree, binary Hasse sum and arity witnesses."""

from collections import Counter
from itertools import combinations
from math import isqrt


def cycles(missing):
    components = list(range(10))
    rank = 0
    for j in missing:
        i, k = components[j % 7], components[7 + j % 3]
        if i == k:
            rank += 1
        else:
            components = [i if v == k else v for v in components]
    return rank


def tree_check():
    edges = set(range(21))
    assert all((j % 7, j % 3) == (a, b)
               for a in range(7) for b in range(3) for j in [-6*a - 14*b])
    count = sum(cycles(h) == 0 for h in combinations(range(21), 9))
    assert count == 7**2 * 3**6
    assert not cycles(range(12, 21))
    h = edges - {j % 21 for j in (1, 2, 7, 8, 15, 16, 21, 22)}
    assert cycles(h) == 6
    h -= {3, 4, 5, 6, 10, 11}
    for j in (14, 9, 17, 18, 12, 19, 13, 20):
        assert any(sum((k-j) % m == 0 for k in h) == 1 for m in (3, 7))
        h.remove(j)
    assert not h
    print("tree complements", count, "six additional labels verified")


def binary():
    # w,x,y,z have masks 1,2,4,8. Vertices numbered i+2j.
    boundary = Counter()
    hits = []
    terms = 0
    for vertices, words in [((0, 2, 0, 1), (4, 11, 2, 13)),
                            ((0, 2, 3, 0), (4, 2, 9, 15)),
                            ((0, 1, 3, 0), (2, 4, 9, 15))]:
        for r in range(4):
            v, u = vertices[r:] + vertices[:r], words[r:] + words[:r]
            terms += 1
            # End compositions are coefficients of complementary outputs.
            boundary[v[1], u[1:]] += 1
            boundary[v[0], u[:-1]] += 1
            for k in range(3):
                if not u[k] & u[k+1]:
                    combined = (u[k] | u[k+1],)
                    boundary[v[0], u[:k] + combined + u[k+2:]] += 1
            derivatives = (2, 1, 4, 8)
            if all(i & j for i, j in zip(u, derivatives)):
                result = 0
                for i, j in zip(u, derivatives):
                    residual = i ^ j
                    if result & residual & 7:
                        break
                    result ^= residual  # z squared is the period
                else:
                    if result == 15:
                        hits.append((v[0], u))
    assert not any(n % 2 for n in boundary.values())
    assert hits == [(0, (2, 13, 4, 11))]
    print("terms", terms, "boundary keys", len(boundary), "hits", hits)


def witnesses():
    tested = 0
    for p in range(2, 1001):
        if any(p % t == 0 for t in range(2, isqrt(p) + 1)):
            continue
        n = p - 1
        if p <= 37:
            w, a, b, c, t = n, n % 7, n % 3, n % 2, 0
        elif p == 41:
            w, a, b, c, t = 36, 1, 0, 0, 4
        else:
            w, a, b, c, t = 42, 0, 0, 0, p - 43
        assert w + 6*a + 14*b + 21*c == 42 and w + t == n
        counts = [1, t]
        for exponent, degree in zip((a, b, c), (7, 3, 2)):
            q, r = divmod(n - exponent - t, degree)
            assert not r and 0 <= q < p
            counts.append(q)
        assert sum(counts) == n
        tested += 1
    print("arity witnesses for primes through 1000", tested)


if __name__ == "__main__":
    tree_check()
    binary()
    witnesses()
