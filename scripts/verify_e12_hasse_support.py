"""Trace-normalized Hasse tests in the two-row spherical model.

read_hasse takes dictionaries (start, input_masks, output_mask) -> coefficient
in the chosen basis. Missing coefficients are zero. Bits 1,2,4,8 denote w,x,y,z.
Certificates use Z. Gauge tests use F_2 and F_3.
"""
from collections import Counter, defaultdict
from itertools import product
from random import Random


steps = {2: (1, 0), 4: (0, 1), 6: (1, 1), 9: (-1, -1),
         13: (-1, 0), 11: (0, -1), 15: (0, 0)}
minimal = {2: ("33", "132"), 3: ("333", "1332", "2331", "11322")}


def degree(x):
    return x.bit_count() - 2*(x & 1)


def sign(n):
    return 1 - 2*(n & 1)


def move(s, m):
    a, b = steps.get(m, (0, 0))
    return s[0] + a, s[1] + b


def multiply(a, b):
    if a & b & 7:
        return 0
    swaps = sum((a >> (j+1)).bit_count() for j in range(4) if (b >> j) & 1)
    return sign(swaps + int(bool(a & b & 8)))  # z^2 = -T


def binary(a, b):
    return sign(degree(a))*multiply(a, b)


def symbol(row):
    _, word, target = row
    partials = {4: (2, 1, 4, 8), 6: (1, 1, 2, 2, 4, 4)}
    t, c = 0, 1
    for x, j in zip(word, partials[len(word)]):
        if not x & j:
            return 0
        c *= sign((x & (j-1)).bit_count()) * multiply(t, x ^ j)
        t ^= x ^ j
    assert not c or t == target
    return c


def rows(pattern, length, drop):
    vertices = {(i, j) for i, v in enumerate(pattern) for j in range(2)
                if (int(v) >> j) & 1}

    def paths(s, u, path):
        if len(path) == length:
            d = sum(map(degree, path)) - drop
            for v in (0, *steps):
                if move(s, v) == u and degree(v) == d:
                    yield (s, path, v)
            return
        for m in steps:
            end = move(u, m)
            if end in vertices:
                yield from paths(s, end, path + (m,))

    for s in sorted(vertices):
        yield from paths(s, s, ())


def boundary(row):
    s, x, v = row
    a = defaultdict(int)
    a[move(s, x[0]), x[1:], v ^ x[0]] += binary(x[0], v ^ x[0])
    a[s, x[:-1], v ^ x[-1]] += binary(v ^ x[-1], x[-1])
    factor = -1
    for j in range(len(x)-1):
        t = x[:j] + (x[j] ^ x[j+1],) + x[j+2:]
        a[s, t, v] += factor * binary(x[j], x[j+1])
        factor *= sign(degree(x[j])-1)
    return {key: c for key, c in a.items() if c}


def axpy(out, src, scalar):
    for k, c in src.items():
        value = out.get(k, 0) + scalar*c
        if value:
            out[k] = value
        else:
            out.pop(k, None)


def dot(a, b):
    return sum(v*b.get(k, 0) for k, v in a.items())


def elimination(pattern, p, witness=False):
    n = 2*p
    equations = list(rows(pattern, n, n-2))
    columns = set(rows(pattern, n-1, n-2))
    matrix = {e: boundary(e) for e in equations}
    assert all(r.keys() <= columns for r in matrix.values())
    rhs = {e: symbol(e) for e in equations}
    pivots, later, residual = {}, [], []
    ordered = sorted(equations, key=lambda e: (bool(rhs[e]), len(matrix[e])))

    def reduce_row(a, b, c, postpone):
        while a:
            k = max(a)
            if k not in pivots:
                if abs(a[k]) == 1 and postpone:
                    pivots[k] = a, b, c
                    return
                if postpone:
                    later.append((a, b, c))
                    return
                break
            r, t, f = pivots[k]
            scalar = -a[k]*r[k]
            axpy(a, r, scalar)
            b += scalar*t
            axpy(c, f, scalar)
        if not postpone:
            for k in sorted(pivots, reverse=True):
                if k in a:
                    r, t, f = pivots[k]
                    scalar = -a[k]*r[k]
                    axpy(a, r, scalar)
                    b += scalar*t
                    axpy(c, f, scalar)
        if a or b:
            residual.append((a, b, c))

    for e in ordered:
        reduce_row(matrix[e].copy(), rhs[e], {e: 1} if witness else {}, True)
    for row in later:
        reduce_row(*row, False)
    # Solve d g = p * symbol over Z.
    solution = {}
    if residual:
        a, b, _ = residual[0]
        k = next(k for k, x in a.items() if abs(x) == p)
        assert all(v % p == 0 for r, _, _ in residual for v in r.values())
        solution[k] = b*(a[k]//p)
    for k in sorted(pivots):
        a, b, _ = pivots[k]
        solution[k] = (p*b-dot(a, solution))*a[k]
    assert all(dot(matrix[e], solution) == p*rhs[e] for e in equations)
    if not residual:
        assert all(c % p == 0 for c in solution.values())
        return None
    assert witness
    a, b, c = min(residual, key=lambda r: len(r[2]))
    assert abs(b) == 1
    cert = {e: b*x for e, x in c.items()}
    test = {}
    for e, x in cert.items():
        axpy(test, matrix[e], x)
    assert all(v % p == 0 for v in test.values())
    assert dot(cert, rhs) == 1
    print(pattern, p, "rows", len(equations), "unit pivots", len(pivots),
          "witness support", sum(bool(v % p) for v in cert.values()))
    return cert


def bracket(row, b4, g):
    # Suspended degree of g is zero and that of b4 is one.
    s, xs, v = row
    total = 0
    for size, inside, outside in [(3, g, b4), (4, b4, g)]:
        start, parity = s, 0
        for j in range(7-size):
            for u in steps:  # strict unit gives zero in the outer map
                x = inside.get((start, xs[j:j+size], u), 0)
                if x:
                    y = outside.get((s, xs[:j]+(u,)+xs[j+size:], v), 0)
                    total += (1 if size == 3 else -sign(parity))*x*y
            start = move(start, xs[j])
            parity += degree(xs[j])-1
    return total


def read_hasse(pattern, p, b4, b6, cert):
    if p == 2:
        return dot(cert, b4) % 2
    # Solve [b2,g]=-b4 modulo 3.
    assert p == 3
    pivots = {}
    for e in rows(pattern, 4, 2):
        a = {k: x % 3 for k, x in boundary(e).items() if x % 3}
        b = -b4.get(e, 0)
        while a:
            k = max(a)
            if k not in pivots:
                pivots[k] = a, b
                break
            r, t = pivots[k]
            scalar = (-a[k]*r[k]) % 3
            axpy(a, r, scalar)
            a = {l: x % 3 for l, x in a.items() if x % 3}
            b = (b + scalar*t) % 3
        if not a:
            assert b % 3 == 0
    g = {}
    for k in sorted(pivots):
        a, b = pivots[k]
        g[k] = (b-dot(a, g))*a[k] % 3
    assert all((dot(boundary(e), g) + b4.get(e, 0)) % 3 == 0
               for e in rows(pattern, 4, 2))
    return 2*sum(c*(b6.get(e, 0)+2*bracket(e, b4, g))
                 for e, c in cert.items()) % 3


def test_gauge(pattern, p, cert):
    rng = Random(11)
    g = {a: rng.randrange(p) for a in rows(pattern, 3, 2)}
    b4 = {e: -dot(boundary(e), g) for e in rows(pattern, 4, 2)}
    if p == 2:
        for e in b4:
            b4[e] += symbol(e)
        assert read_hasse(pattern, p, b4, {}, cert) == 1
        return
    f = {a: rng.randrange(3) for a in rows(pattern, 5, 4)}
    b6 = {e: symbol(e) - 2*bracket(e, b4, g) + dot(boundary(e), f)
          for e in rows(pattern, 6, 4)}
    assert read_hasse(pattern, p, b4, b6, cert) == 2


def classify(p):
    def covers(m, t):
        return any(all(m[j+i] & int(x) == int(x) for i, x in enumerate(t))
                   for j in range(7-len(t)))

    yes = Counter()
    bad = set()
    for m in product(range(4), repeat=6):
        if any(covers(m, t) for t in minimal[p]):
            yes[sum(v.bit_count() for v in m)] += 1
        else:
            bad.add(m)
    maximal = sorted(m for m in bad if not any(
        m[:j]+(m[j] | k,)+m[j+1:] in bad
        for j in range(6) for k in (1, 2) if not m[j] & k))
    print(p, "positive by size", sorted(yes.items()), "maximal failures", len(maximal))
    assert (sum(yes.values()), len(maximal)) == {2: (1224, 40), 3: (336, 16)}[p]
    for m in maximal:
        assert elimination("".join(map(str, m)), p) is None
    for pattern in (*minimal[p], "333333"):
        cert = elimination(pattern, p, witness=True)
        test_gauge(pattern, p, cert)


if __name__ == "__main__":
    classify(2)
    classify(3)
