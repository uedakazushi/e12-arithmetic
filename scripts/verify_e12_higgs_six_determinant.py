"""Exact checks for the determinant test at six letters.

A tuple of simplex faces represents an elementary tensor over F2.
Use the transpose of cup-one and construct a three-input operation
independently by a tensor product of cones. Check cyclic signs after
reduction, loop degrees, and the rank of the symplectic ideal.
"""

from functools import cache
from itertools import combinations, product


def xor(it):
    s = set()
    for x in it:
        s.symmetric_difference_update([x])
    return s


def bd(a):
    if len(a) > 1:
        for j in range(len(a)):
            yield a[:j] + a[j + 1 :]


def boundary(v):
    return xor(
        t[:i] + (b,) + t[i + 1 :] for t in v for i, a in enumerate(t) for b in bd(a)
    )


def cone(v, apex):
    s = set()
    for t in v:
        for i, a in enumerate(t):
            if a[0] != apex:
                x = ((apex,),) * i + ((apex,) + a,) + t[i + 1 :]
                s.symmetric_difference_update([x])
            if len(a) > 1:
                break
    return s


def aw(a):
    for j in range(len(a)):
        yield a[: j + 1], a[j:]


def two(a):
    return {
        (a[i : j + 1], a[: i + 1] + a[j:]) for i, j in combinations(range(len(a)), 2)
    }


def cyclic_merge(t):
    # Dual to multiplying two neighbours with the product on the
    # first and last inputs inserted at the distinguished position.
    for i, a in enumerate(t):
        for x, y in aw(a):
            yield t[:i] + (x, y) + t[i + 1 :]
            if i == 0:
                yield (y,) + t[1:] + (x,)


@cache
def three(a):
    assert boundary(two(a)) == xor(z for x in bd(a) for z in two(x)) ^ xor(
        cyclic_merge((a,))
    )
    target = xor(z for b in bd(a) for z in three(b)) ^ xor(
        z for t in two(a) for z in cyclic_merge(t)
    )
    v = cone(target, a[0])
    assert boundary(v) == target
    return v


def evaluate(op, args):
    return sum(all(c in A for c, A in zip(t, args)) for t in op) % 2


def simplex():
    a = (0, 1, 2)
    T = three(a)
    F = {a}
    e = {(0,), (1,), (2,)}
    assert evaluate(T, (F, e, F)) == evaluate(T, (F, F, e)) == 0

    def edge(x, y):
        return {u for u, b in zip([(0, 1), (1, 2), (0, 2)], [x, y, x ^ y]) if b}

    for r, s, t, u in product(range(2), repeat=4):
        v, w = edge(r, s), edge(t, u)
        g = (r ^ s) * (t ^ u)
        assert evaluate(T, (F, v, w)) == g
        assert evaluate(T, (v, F, w)) == g ^ (t * s)
        assert evaluate(T, (v, w, F)) == g ^ (r * u)
    print("two-simplex identities: 16 pairs of closed edges; two even cases")


def stages():
    cases = set()
    for X, Y in [
        ([2, 1, 1, 1, 1, 1], [0, 1, 1, 1, 1, 1]),
        ([0, 1, 1, 1, 1, 1], [2, 1, 1, 1, 1, 1]),
        ([1], [1]),
    ]:
        for i, j, k in product(range(len(X)), repeat=3):
            t = (X[i], Y[i], 1, X[j], Y[j], 1, X[k], Y[k], 1)
            for r in range(3):
                closed = (t[:6] + t[:6])[r : r + 6]
                o = sum(closed[:4]) - 4
                if o >= 0:
                    cases.add((o,) + closed[4:])
                for ell in range(4, 7):
                    deg = sum(t[r : r + ell]) - 4
                    assert deg <= ell - 3  # Cech degree at least one
    assert cases == {(0, 1, 1), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 0, 2)}
    print("marked triples by stage", sorted(cases))


def rank(vectors):
    p = {}
    for x in vectors:
        while x:
            h = max(x, key=lambda t: tuple(sorted(t)))
            if h not in p:
                p[h] = x
                break
            x = x ^ p[h]
    return len(p)


def symplectic():
    basis = [frozenset(x) for x in combinations(range(10), 2)]
    q = [frozenset([i, i + 1]) for i in range(0, 10, 2)]
    vec = [{a | b for a in q if a.isdisjoint(b)} for b in basis]
    assert rank(vec) == 44
    vec.append({a | b for a, b in combinations(q, 2)})
    assert rank(vec) == 45
    # Coordinate isotropic tests, one pair of sums and two pairs of sums.
    tests = []
    for p in combinations(range(5), 4):
        for b in product(range(2), repeat=4):
            tests.append({frozenset(2 * i + j for i, j in zip(p, b))})
    for i, j in combinations(range(5), 2):
        for u, v in combinations(sorted(set(range(5)) - {i, j}), 2):
            for x, y in product(range(2), repeat=2):
                tests.append(
                    {
                        frozenset([2 * h, 2 * k + 1, 2 * u + x, 2 * v + y])
                        for h, k in product((i, j), repeat=2)
                    }
                )
            tests.append(
                {
                    frozenset([2 * h, 2 * k + 1, 2 * a, 2 * b + 1])
                    for h, k in product((i, j), repeat=2)
                    for a, b in product((u, v), repeat=2)
                }
            )
    assert rank(tests) == 165
    assert all(len(v & t) % 2 == 0 for v, t in product(vec, tests))
    print("isotropic tests", len(tests), "rank", rank(tests), "annihilator", rank(vec))


if __name__ == "__main__":
    simplex()
    stages()
    symplectic()
