"""Checks of the Cartier recursion and the Rees surface criterion.

These are algebraic models, not assertions that arbitrary test modules
are geometric Gauss--Manin systems.  Only the Python standard library is used.
"""
from itertools import combinations, product


def cartier(p):
    # A = F_p[t]/(t^(p+2)), relative coordinate x, formal parameter T.
    # Compare powers of T in d_x log(prod(1-c T^n)) by ordinary expansion.
    # A coefficient of x^(pj+p-1) dx goes to x'^j dx', with t unchanged.
    bound = p**3
    factors = [(1, {(0, 1): 1, (1, 2): 1, (0, 3): 1}),
               (p, {(1, 1): -1, (0, 2): 2}), (2, {(2, 1): 1})]

    def mul(a, b):
        out = {}
        for (i, j), u in a.items():
            for (k, l), v in b.items():
                if i + k < p + 2:
                    key = i+k, j+l
                    out[key] = (out.get(key, 0) + u*v) % p
        return {m: z for m, z in out.items() if z}

    for n, c in factors:
        dc = {(i, j-1): -j*u % p for (i, j), u in c.items()}
        h = {}
        for q in range(n, bound+1, n):
            h[q] = {m: z for m, z in dc.items() if z}
            dc = mul(dc, c)
        for q in range(1, bound//p+1):
            actual = {(i, j//p): z for (i, j), z in h.get(p*q, {}).items()
                      if (j+1) % p == 0}
            expected = {(p*i, j): z for (i, j), z in h.get(q, {}).items()
                        if p*i < p+2}
            assert actual == expected


def flags(p):
    # e_j,f_j are paired, e_0 is the Hodge generator.
    # Frobenius of graded pieces cycles the pairs, with an optional last swap.
    def pair(v, w):
        return sum(v[i]*w[i ^ 1] for i in range(12)) % p

    def unit(j):
        return [int(i == j) for i in range(12)]

    for h, swap in product(range(1, 7), (0, 1)):
        def image(i):
            j, d = divmod(i, 2)
            if j >= h:
                return i
            return 2*((j+1) % h) + (d ^ int(swap and j+1 == h))

        w, b = unit(image(1)), unit(image(0))
        # psi_i kills w and lowers the conjugate filtration, with minus
        # inverse Cartier as prescribed by the sign of Kodaira--Spencer.
        def psi(x, v):
            c = [0]*12
            for i in range(2, 12):
                c[image(i)] = x[i]
            return [(pair(c, v)*a - pair(w, v)*d) % p for a, d in zip(w, c)]

        for i, j in product(range(2, 12), repeat=2):
            got = psi(unit(i), psi(unit(j), b))
            assert got == [(-v*int(i ^ 1 == j)) % p for v in w]
        for shift in range(p):
            other = [(a+shift) % p for a in b]
            other[image(0)] = 1
            v = w
            for i in range(1, 8):
                ans = v[1]
                if ans:
                    assert (i, ans, swap) == (h, 1, 0)
                    break
                v = [(-z) % p for z in psi(v, other)]
            else:
                assert swap


def surface(a, b):
    # R = F2[s,t]/(s^2,t^2).  Encode 1,s,t,st as 0,1,2,3.
    # Moving symplectic frame e,x,y,v,w,n,... with e-v, x-y, w-n paired.
    # Constant frame has connection d+s P ds+t Q dt, where P,Q are the
    # infinitesimal orthogonal transformations w^a and w^b.
    e, x, y, v, w, n = range(6)
    dual = [v, y, x, e, n, w, 7, 6, 9, 8, 11, 10]
    weight = [2, 1, 1, 0] + [1]*8
    frame = [[(i, 0)] for i in range(12)]
    frame[e] += [(x, 1), (y, 2), (v, 3)]
    frame[x] += [(v, 2)]
    frame[y] += [(v, 1)]
    # The transition matrix is its own inverse.
    def transform(terms):
        for j, m in terms:
            for i, l in frame[j]:
                if not l & m:
                    yield i, l | m

    def diff(terms, d):
        z = a if d == 1 else b
        for i, m in terms:
            if m & d:
                yield i, m ^ d
            elif dual[i] == w:
                yield z, m | d
            elif dual[i] == z:
                yield w, m | d

    def parity(terms):
        out = set()
        for t in terms:
            out.symmetric_difference_update([t])
        return out

    def nabla(terms, d):
        return parity(transform(diff(transform(terms), d)))

    for i in range(12):
        t = [(i, 0)]
        assert parity(transform(transform(t))) == set(t)
        assert nabla(nabla(t, 1), 2) == nabla(nabla(t, 2), 1)
    for d, z in [(1, a), (2, b)]:
        curvature = nabla(nabla([(e, 0)], d), d)
        assert ((w, 0) in curvature) == (z == v)
        assert all(j == w for j, _ in curvature)

    tri = list(combinations(range(12), 3))
    def stage(t):
        return sum(weight[i] for i in t)
    rows = {t: i for i, t in enumerate(t for t in tri if stage(t) in (2, 3))}
    def bit(t, m):
        t = tuple(sorted(t))
        return 0 if t not in rows else 1 << (4*rows[t]+m)
    mat = {}
    def reduce_col(z):
        while z and z.bit_length() in mat:
            z ^= mat[z.bit_length()]
        return z
    for t in tri:
        if stage(t) not in (3, 4):
            continue
        for m, d in product(range(4), (1, 2)):
            col = bit(t, m ^ d) if m & d else 0
            for j, u in enumerate(t):
                for i, l in nabla([(u, 0)], d):
                    if not l & m:
                        col ^= bit(t[:j]+(i,)+t[j+1:], m | l)
            col = reduce_col(col)
            if col:
                mat[col.bit_length()] = col
    # The full filtered exterior differential, not just its linear symbol.
    nonzero = bool(reduce_col(bit((x, y, w), 0)))
    assert nonzero == (a != v and b != v)
    print("P,Q indices, rank, obstruction:", a, b, len(mat), int(nonzero))


if __name__ == "__main__":
    for prime in (2, 3, 5, 7):
        cartier(prime)
        flags(prime)
        print("Cartier and graded recursion OK:", prime)
    for i, j in [(1, 2), (2, 1), (6, 7), (3, 0), (0, 3)]:
        surface(i, j)
