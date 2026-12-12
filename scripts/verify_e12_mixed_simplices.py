"""Signed, integral word tests for the two- and three-simplex formulae.

Every leaf has a different name.  A vertex is (label, ordered children).
v and l denote the second and third products, p and q are F and G
derivatives, x and y are derivatives of m and v.  The budget counts
nullary vertices, including curved products.  No division is used.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from argparse import ArgumentParser

E = "e"                            # suspended auxiliary unit
C = lambda g, f: ("sub", g, f)
R = lambda g, f, p: ("replace", g, f, p)
I = lambda f, x: ("insert", f, x)
odd = frozenset("mvlxy")


def test(ds, limit):
    def degree(a):
        if isinstance(a, tuple):
            return degree(a[1]) ^ degree(a[-1])
        return int(a in odd)

    @lru_cache(None)
    def deg(w):
        return sum((degree(a[0]) ^ deg(a[1]))
                   if isinstance(a, tuple) else (1 if a == E else ds[a])
                   for a in w) % 2

    @lru_cache(None)
    def cost(w):
        return sum((cost(ws) if ws else 1) for a in w if isinstance(a, tuple)
                   for ws in (a[1],))

    def rotate(w, i):
        return (-1)**(deg(w[:i])*deg(w[i:])), w[i:]+w[:i]

    def node(op, w, n):
        """A single operation, possibly a substituted or marked operation."""
        if op == "id":
            if len(w) == 1:
                yield 1, w[0]
            return
        if not isinstance(op, tuple):
            if E in w:
                if op in "FGH" and len(w) == 1:
                    yield 1, E
                if op in "mvl" and len(w) == 2:
                    if w[0] == E:
                        yield 1, w[1]
                    else:
                        yield -(-1)**deg(w[:1]), w[0]
                return
            if w or n > 0:
                yield 1, (op, w)
            return
        k, a, f, *t = op
        if k == "sub":
            inner = lin(f, w, n)
        elif k == "replace":
            inner = mark(f, t[0], w, len(w), n)
        else:
            assert k == "insert"
            inner = insert(f, w, n)
        for s, b in inner:
            for r, c in node(a, b, n-cost(b)+cost(w)):
                yield r*s, c

    def insert(op, w, n):
        for i in range(len(w)+1):
            s = (-1)**(degree(op)*deg(w[:i]))
            for j in range(i, len(w)+1):
                for r, b in node(op, w[i:j], n):
                    yield s*r, w[:i]+(b,)+w[j:]

    def lin(op, w, n):
        if not w:
            yield 1, ()
        for j in range(len(w)+1):
            for s, a in node(op, w[:j], n):
                rem = n-cost((a,))+cost(w[:j])
                assert rem >= 0 and (j > 0 or rem < n)
                for r, b in lin(op, w[j:], rem):
                    yield r*s, (a,)+b

    def mark(f, p, w, end, n):
        """A p block must end before the letter at index end."""
        for i in range(end+1):
            s = (-1)**(degree(p)*deg(w[:i]))
            for j in range(i, end+1):
                for t, b in node(p, w[i:j], n):
                    m = n-cost((b,))+cost(w[i:j])
                    for r, a in lin(f, w[:i], m):
                        rem = m-cost(a)+cost(w[:i])
                        for u, c in lin(f, w[j:], rem):
                            yield s*t*r*u, a+(b,)+c

    def cyclic(w, outer, top=None, inner=None, mark_op=None):
        """If top is set, the heading output consumes both marked blocks."""
        n = limit-cost(w)
        for k in range(len(w)):
            s, v = rotate(w, k)
            i = (-k) % len(w)
            for j in range(i+1, len(w)+1):
                prefix = v[:j]
                if top is None:
                    a = node(outer, prefix, n)
                else:
                    a = ((r*t, b) for t, z in mark(inner, mark_op, prefix, i, n)
                         for r, b in node(top, z, n-cost(z)+cost(prefix)))
                for r, b in a:
                    rem = n-cost((b,))+cost(prefix)
                    for u, c in lin(outer, v[j:], rem):
                        yield s*r*u, (b,)+c

    def P(g, f, p):
        return lambda w: cyclic(w, C(g, f), g, f, p)

    def U(v, f, p, linear):
        if not linear:
            return lambda w: cyclic(w, f, v, f, p)

        def cut(w):
            if w[0] == E:
                return
            for k in range(len(w)):
                s, z = rotate(w, k)
                for t, v in mark(f, p, z, (-k) % len(w), limit-cost(w)):
                    yield s*t, (E,)+v
        return cut

    def star(f):
        return lambda w: cyclic(w, f)

    def differential(op, linear):
        def b(w):
            n = limit-cost(w)
            for k in range(len(w)):
                s, v = rotate(w, k)
                if linear:
                    if w[0] != E:
                        yield s, (E,)+v
                    continue
                for j in range((-k) % len(w)+1, len(w)+1):
                    for t, x in node(op, v[:j], n):
                        yield s*t, (x,)+v[j:]
            if not linear:
                for s, v in insert(op, w[1:], n):
                    yield s*(-1)**deg(w[:1]), w[:1]+v
        return b

    def subrelation(x):
        """Orient l G = G{v}, v F = F{m} at one canonical tree per word.
        On an empty input use the nullary product as canonical tree.
        All competing trees have at least as many nullary vertices.
        """
        if not isinstance(x, tuple):
            return None
        a, args = x
        if a in ("l", "v"):
            f, m = ("G", "v") if a == "l" else ("F", "m")
            if not args:
                return a, f, m, ()
            if (len(args) == 1 and isinstance(args[0], tuple)
                    and args[0][0] == f and args[0][1]):
                return a, f, m, args[0][1]
        return None

    def reduction(w, bound):
        for i, x in enumerate(w):
            if not isinstance(x, tuple):
                continue
            n = bound-cost(w)+cost((x,))
            rel = subrelation(x)
            if rel is not None:
                v, f, m, z = rel
                out = []
                for op, sign in ((I(f, m), 1), (C(v, f), -1)):
                    for s, b in node(op, z, n-cost(z)):
                        if sign == -1 and b == x:
                            continue
                        assert cost((b,)) >= cost((x,))
                        out.append((s*sign, w[:i]+(b,)+w[i+1:]))
                return out
            a, args = x
            out = reduction(args, n)
            if out is not None:
                return [(s, w[:i]+((a, z),)+w[i+1:]) for s, z in out]
        return None

    def identity(label, w, parts, reduce=False):
        acc = Counter()
        raw = 0
        for sign, outer, *inner in parts:
            for s, v in inner[0](w) if inner else [(1, w)]:
                for r, z in outer(v):
                    assert cost(z) <= limit, (w, z)
                    acc[z] += s*r*sign
                    raw += 1
        if reduce:
            work = acc
            acc = Counter()
            while work:
                word, val = work.popitem()
                if not val:
                    continue
                new = reduction(word, limit)
                if new is None:
                    acc[word] += val
                else:
                    for s, z in new:
                        work[z] += s*val
        bad = next(((key, v) for key, v in acc.items() if v), None)
        if bad:
            raise AssertionError((label, ds, limit, w, bad))
        return raw

    f, g, h = "F", "G", "H"
    p, q, x, y = "p", "q", "x", "y"
    gf, gp = C(g, f), R(g, f, p)
    total = Counter()
    for w in (tuple(range(len(ds))), (E,)+tuple(range(len(ds)))):
        for linear in (False, True):
            name = "relative-u" if linear else "relative-b"
            parts = [(1, differential("l", linear), P(g, f, p)),
                     (-1, P(g, f, p), differential("m", linear)),
                     (-1, star(g), U("v", f, p, linear)),
                     (1, U("l", gf, gp, linear))]
            if not linear:
                parts += [(-1, P(g, f, R("v", f, p))),
                          (1, P(g, f, I(p, "m")))]
            total[name] += identity(name, w, parts, not linear)
            total["U-sub"] += identity("U-sub", w, [
                (1, U("l", g, q, linear), star(f)),
                (-1, U("l", gf, C(q, f), linear))])
        total["R-split"] += identity("R-split", w, [
            (1, P(gf, "id", x)), (-1, star(g), P(f, "id", x)),
            (-1, P(g, f, I(f, x)))])
        total["R-sub"] += identity("R-sub", w, [
            (1, P(g, "id", y), star(f)), (-1, P(g, f, C(y, f)))])
        total["tetrahedron"] += identity("tetrahedron", w, [
            (1, star(h), P(g, f, p)), (-1, P(C(h, g), f, p)),
            (1, P(h, gf, gp)), (1, P(h, gf, C(q, f))),
            (-1, P(h, g, q), star(f))])
    return total


def run(max_n, max_b):
    counts = Counter()
    for n in range(1, max_n+1):
        for b in range(max_b+1):
            per = Counter()
            for d in product(range(2), repeat=n):
                per.update(test(d, b))
            counts.update(per)
            print("length", n, "budget", b, "terms", sum(per.values()), flush=True)
    print(dict(counts), "total", sum(counts.values()))


def check_cylinder(max_dim):
    """Free noncommuting L,Y,A,dA symbols. Check d^2 and the output correction."""
    def parity(symbol):
        kind, sequence = symbol
        return {"L": len(sequence), "Y": len(sequence)-1,
                "A": 1, "dA": 0}[kind] % 2

    def faces(symbol):
        kind, sequence = symbol
        if kind == "dA":
            return
        if kind == "A":
            yield 1, (("dA", sequence),)
            return
        start = 1 if kind == "L" else 0
        for j in range(start, len(sequence)-1):
            sign = (-1)**(j-start)
            yield sign, ((kind, sequence[:j]+sequence[j+1:]),)
            yield -sign, ((kind, sequence[:j+1]), ("L", sequence[j:]))

    def differentiate(expansion):
        for s, word in expansion:
            for i, symbol in enumerate(word):
                for t, part in faces(symbol):
                    yield s*t, word[:i]+part+word[i+1:]
                s *= (-1)**parity(symbol)

    def correction(expansion):
        for s, word in expansion:
            (kind, v), tail = word[0], word[1:]
            assert kind == "Y"
            if len(v) == 1:
                yield s, (("dA", v),)+tail
            else:
                if len(v) == 2:
                    yield s, (("A", v[1:]),)+tail
                yield -s, (("A", v[:1]), ("L", v))+tail

    def evaluate(expansion):
        result = Counter()
        for sign, word in expansion:
            result[word] += sign
        return result

    for n in range(1, max_dim+1):
        v = tuple(range(n, -1, -1))
        for kind in ("L", "Y"):
            generator = [(1, ((kind, v),))]
            square = evaluate(differentiate(differentiate(generator)))
            assert not any(square.values()), (n, kind)
        result = evaluate(differentiate(correction(generator)))
        result.subtract(evaluate(correction(differentiate(generator))))
        assert not any(result.values()), (n, result)
    print("cylinder identities through dimension", max_dim)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--length", type=int, default=3)
    parser.add_argument("--budget", type=int, default=1)
    a = parser.parse_args()
    run(a.length, a.budget)
    check_cylinder(16)
