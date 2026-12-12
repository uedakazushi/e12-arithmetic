"""Integral Cartan identity for a suspended even nullary cochain.
Nested tuples are odd formal mu operations, () is curvature.
Compare the constant term to the full expansion of mu{mu}.
"""
from collections import Counter
from functools import lru_cache
from itertools import product

t, e = "t", "e"


def check(ds):
    @lru_cache(None)
    def parity(w):
        return sum((1 + parity(x)) if isinstance(x, tuple)
                   else 0 if x == t else 1 if x == e else ds[x] for x in w) % 2

    def rotate(w, k):
        return (-1)**(parity(w[:k])*parity(w[k:])), w[k:]+w[:k]

    def b(w):
        if w[0] == e:
            yield 1, w[1:]
            s, v = rotate(w[1:], len(w)-2)
            yield -s, v
        else:
            for k in range(len(w)):
                s, v = rotate(w, k)
                for r in range(1, len(w)+1):
                    if k and r <= len(w)-k:
                        continue
                    yield s, (v[:r],)+v[r:]
        for i in range(1, len(w)+1):
            for j in range(i, len(w)+1):
                yield (-1)**parity(w[:i]), w[:i]+(w[i:j],)+w[j:]

    def B(w):
        if w[0] != e:
            for k in range(len(w)):
                s, v = rotate(w, k)
                yield s, (e,)+v

    def L(w):
        for i in range(1, len(w)+1):
            yield 1, w[:i]+(t,)+w[i:]

    def cap(w, cut=False, delta=False):
        n = len(w)
        if w[0] == e:
            if cut:
                return
            if not delta:
                yield -1, (t,)+w[1:]
                return
            for i in range(1, n+1):
                s = (-1)**(parity(w[1:i])*parity(w[i:]))
                for j in range(i, n+1):
                    yield s, (w[i:j]+(t,)+w[j:],)+w[1:i]
            return
        for g in range(1, n+1):
            s, _ = rotate(w, g)
            for i in range(g, n+1):
                for j in range(i, n+1) if delta else (i,):
                    for k in range(i, j+1):
                        x = (w[i:k]+(t,)+w[k:j]) if delta else t
                        a = s*(-1)**parity(w[g:i]) if delta else s
                        v = w[g:i]+(x,)+w[j:]+w[:g]
                        if cut:
                            yield a, (e,)+v
                        else:
                            for r in range(len(v)-g+1, len(v)+1):
                                yield a, (v[:r],)+v[r:]

    def J(w):
        return cap(w, cut=True)

    count = 0
    for w in (tuple(range(len(ds))), (e,)+tuple(range(len(ds)))):
        for linear in (False, True):
            terms = Counter()
            compositions = [(b, J), (J, b), (B, cap), (cap, B)] if linear else [(b, cap), (cap, b)]
            for outer, inner in compositions:
                for s, v in inner(w):
                    for a, z in outer(v):
                        terms[z] += a*s
                        count += 1
            for s, v in cap(w, cut=linear, delta=True):
                terms[v] += s
            if linear:
                for s, v in L(w):
                    terms[v] += s
            elif w[0] != e:
                for s, v in cap(w):
                    args = v[0]
                    for i in range(len(args)+1):
                        for j in range(i, len(args)+1):
                            nested = args[:i]+(args[i:j],)+args[j:]
                            terms[(nested,)+v[1:]] -= s*(-1)**parity(args[:i])
            bad = [(k, v) for k, v in terms.items() if v]
            assert not bad, (ds, w, linear, bad[:4])
    return count


total = sum(check(d) for n in range(1, 7) for d in product((0, 1), repeat=n))
print("Cartan: 126 parity patterns x 2 inputs, compositions:", total)
