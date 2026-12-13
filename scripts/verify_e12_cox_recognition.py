"""Discrete checks for the twelve lines, the two trivalent arms and the finite grid."""
from itertools import combinations, product

arms = (7, 3, 2)
edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5),
         (5, 6), (0, 7), (7, 8), (0, 9)]
unit = [tuple(int(i == j) for i in range(10)) for j in range(10)]
zero = (0,) * 10


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v))


def intersection(u, v):
    return sum(u[i] * v[j] + v[i] * u[j] for i, j in edges) - 2 * sum(
        a * b for a, b in zip(u, v))


D = [zero] + unit + [(1, 1) + (0,) * 8]


def dim(i, j, degree):
    v = sub(D[j], D[i])
    return {0: int(min(v) >= 0), 2: int(max(v) <= 0),
            1: int(min(v) >= 0) + int(max(v) <= 0)
            - 2 - intersection(v, v) // 2}.get(degree, 0)


pairs = {(i + 1, j + 1) for i, j in edges} | {(3, 11), (8, 11), (10, 11)}
for i, j in product(range(12), repeat=2):
    assert dim(i, j, 1) == int((min(i, j), max(i, j)) in pairs)
    assert dim(i, j, 0) == int(i == j or not i or j == 11 and i in (1, 2))

# All composable basis triples with a nonzero target have scaling weight zero.
def weight(i, j, deg):
    def component(a):
        return int((i, j) == a) - int((j, i) == a) if deg == 1 else 0
    return [component((4, 5)), component((6, 7))]


for i, j, k in product(range(12), repeat=3):
    for x, y in product(range(3), repeat=2):
        if dim(i, j, x) and dim(j, k, y) and dim(i, k, x + y):
            assert [a + b for a, b in zip(weight(i, j, x), weight(j, k, y))] == weight(i, k, x + y)
for j in (8, 10):
    assert dim(1, 2, 1) == dim(2, 11, 0) == dim(11, j, 1) == dim(1, j, 1) == 1
    assert dim(1, 11, 1) == dim(2, j, 1) == dim(2, j, 0) == 0
print("Binary action and the two degree-three paths checked")


def boundary(m):
    return (m,) + tuple((n - i) * (m // n) + max(m % n - i, 0)
                        for n in arms for i in range(1, n))


def tree(m):
    return sub(boundary(m), boundary(m - 1))


def centre(m):
    return intersection(boundary(m), unit[0])


length = {}
for m in range(2, 14):
    assert all(not intersection(boundary(m), unit[i]) for i in range(1, 10) if tree(m)[i])
    assert centre(m) == (-1 if m % 6 else 0)
    if m <= 7:
        l = tuple((m - 1) % n for n in arms)
        length[m] = (2 if m % 6 else 6) + sum(2 + 4 * i for r in l for i in range(1, r + 1))
    if m > 7:
        assert sub(tree(m - 6), tree(m)) == unit[m - 7]
        assert centre(m - 6) == centre(m)
    # Negative internal degrees in the shifted w quotient, and its x submodule.
    degrees = sorted(6 * a + 14 * b + 21 * c for a, b, c in product(range(3), range(2), range(2))
                     if 6 * a + 14 * b + 21 * c < m)
    assert degrees == list(range(0, m, 6))

h = {1: 1, **{m: length[m] for m in range(3, 7)}, 7: length[7] + 1,
     **{7 + i: 2 + 4 * i for i in range(1, 7)}}
assert list(h.values()) == [1, 34, 38, 56, 98, 99, 6, 10, 14, 18, 22, 26]


def res(j):
    return (j - 1) % 21 + 1


for q, n, j in [(14, 3, 1), (14, 3, 4), (14, 3, 5), (6, 7, 15)]:
    for d in range(1, n - 1):
        matches = [t for k in range(5) for t in combinations((1, 6, 14, 21), k)
                   if sum(t) % 42 == d * q]
        assert matches == ([(q,)] if d == 1 else [])
    h[res(j - (n - 1) * q)] = sum(h[res(j - i * q)] for i in range(n - 1))
assert [h[j] for j in (15, 18, 19, 21)] == [7, 56, 78, 227]
grid = [[res(-18 - 6 * a - 14 * b) for a in range(6)] for b in range(2)]
assert grid == [[3, 18, 12, 6, 21, 15], [10, 4, 19, 13, 7, 1]]
assert sorted(set(h) - set(sum(grid, []))) == [5, 8, 9, 11]
assert h[21] * 2 + h[7] - 1 == 552
print("Grid, shifts, 13-step range, and arity bound checked")
