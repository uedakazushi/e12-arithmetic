"""A3 braid arrangement on S^2, with S(H) oriented outward-first.

Dual edges run from the descending to the ascending order in the tied
block. The coefficient of a dual edge in an oriented dual polygon is the
orientation of the sector from the wall barycentre towards its positive end.
No floating point arithmetic is used. Verifies incidence, not Fredholm signs.
"""
from itertools import permutations, product
from collections import Counter


def ordered_partitions(k):
    return tuple(a for a in product(range(k), repeat=4)
                 if set(a) == set(range(k)))


def ray(a):
    # First three coordinates in the ordered basis e_i-e_z of H.
    return tuple(4*x - sum(a) for x in a[:3])


def det(a, b, c):
    (x, y, z), (p, q, r), (s, t, u) = map(ray, (a, b, c))
    return x*(q*u-r*t)+y*(r*s-p*u)+z*(p*t-q*s)


def merge(a, j):
    """Merge two consecutive levels, j and j+1."""
    return tuple(x-int(x > j) for x in a)


def incidence(c, e):
    i, j = next((i, j) for i in range(4)
                for j in range(i+1, 4) if e[i] == e[j])
    return 1 if c[i] < c[j] else -1


def parity(c):
    return (-1)**sum(c[i] > c[j] for i in range(4) for j in range(i+1, 4))


def rank_mod_2(rows):
    pivots = {}
    for x in rows:
        while x:
            j = x.bit_length() - 1
            if j in pivots:
                x ^= pivots[j]
            else:
                pivots[j] = x
                break
    return len(pivots)


def main():
    chambers, edges, vertices = map(ordered_partitions, (4, 3, 2))
    assert (len(chambers), len(edges), len(vertices)) == (24, 36, 14)
    d1 = {(c, merge(c, j)): incidence(c, merge(c, j))
          for c in chambers for j in range(3)}
    d2 = {}
    for e in edges:
        ends = {sign: c for (c, edge), sign in d1.items() if edge == e}
        assert len(ends) == 2
        for j in (0, 1):
            v = merge(e, j)
            val = det(v, e, ends[1])
            assert val and val == -det(v, e, ends[-1])
            d2[e, v] = 1 if val > 0 else -1
        assert d2[e, merge(e, 0)] + d2[e, merge(e, 1)] == 0
    assert len(d1) == len(d2) == 72
    sectors = Counter()
    counts = Counter()
    for (c, e), d in d1.items():
        for j in (0, 1):
            v = merge(e, j)
            sectors[c, v] += d * d2[e, v]
            counts[c, v] += 1
    assert len(sectors) == 72
    assert set(sectors.values()) == {0}
    assert set(counts.values()) == {2}
    for c in chambers:
        left, right = merge(c, 0), merge(c, 2)
        v = merge(left, 1)
        assert v == merge(right, 0)
        assert d1[c, left] * d2[left, v] == -parity(c)
        assert d1[c, right] * d2[right, v] == parity(c)
        # In the second flag the collapsed pair is first in the
        # descending list. The next insertion passes the suspended pair
        # and receives a minus sign.
        assert d1[c, left] * d2[left, v] == -d1[c, right] * d2[right, v]
    c = tuple(range(4))
    e = merge(c, 0)
    v = merge(e, 1)
    assert (d1[c, e], d2[e, v]) == (1, -1)
    links = list(d1) + list(d2)
    all_faces = chambers + edges + vertices
    vertex_rows = [sum(1 << i for i, link in enumerate(links) if p in link)
                   for p in all_faces]
    square_rows = [sum(1 << links.index(link)
                       for edge in edges if (c, edge) in d1 and (edge, v) in d2
                       for link in ((c, edge), (edge, v)))
                   for (c, v) in sectors]
    assert all(x.bit_count() == 4 for x in square_rows)
    assert rank_mod_2(vertex_rows) == len(all_faces) - 1 == 73
    assert rank_mod_2(square_rows) == 71
    assert all((x & y).bit_count() % 2 == 0
               for x in vertex_rows for y in square_rows)
    assert len(links) == 73 + 71
    print("Signs: 144 links, 73 changes of basis, 71 independent square equations")
    print("24 chambers, 36 edges, 14 vertices")
    print("144 flags, 72 sectors, d^2=0, all 24 pair-pair sign checks passed")
    print("w<x<y<z, wx|y|z, wx|yz: cellular (+1,-1), (21) (-1,+1)")


if __name__ == "__main__":
    main()
