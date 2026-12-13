"""Finite checks of the tame end and of the integral Hochschild comparison.

Arrows have source, target, word of original arrow labels, and degree.
The isomorphism to the other copy and its inverse have empty word.
These checks concern signs and the linear example, not analytic regularity.
"""
from collections import Counter
from itertools import product
from math import atanh, pi
import cmath


def sign(e):
    return (-1) ** (e % 2)


def shifted(ds):
    n = len(ds) - 1
    return n + sum((n - i) * d for i, d in enumerate(ds))


def check_shift(ds):
    n = len(ds) - 1
    for i in range(n):
        merged = ds[:i] + (ds[i] + ds[i + 1],) + ds[i + 2:]
        old = 1 + i + sum(ds[:i + 1])
        assert sign(old + shifted(ds) - shifted(merged)) == sign(i)
    if n:
        merged = (ds[-1] + ds[0],) + ds[1:-1]
        old = 1 + ds[-1] + (ds[-1] - 1) * sum(d - 1 for d in ds[:-1])
        assert sign(old + shifted(ds) - shifted(merged)) == sign(n + ds[-1] * sum(ds[:-1]))


def compose(x, y):
    assert x[1] == y[0]
    return (x[0], y[1], x[2] + y[2], x[3] + y[3])


def change(x):
    return (-x[0], -x[1], x[2], x[3])


def boundary(w):
    n = len(w) - 1
    for i in range(n):
        yield sign(i), w[:i] + (compose(w[i], w[i+1]),) + w[i+2:]
    if n:
        s = sign(n + w[-1][3] * sum(a[3] for a in w[:-1]))
        yield s, (compose(w[-1], w[0]),) + w[1:-1]


def prism(w):
    start = w[0][0]
    first = compose((-start, start, (), 0), w[0])
    for k, arrow in enumerate(w):
        y = arrow[1]
        yield sign(k), (first,) + w[1:k+1] + ((y, -y, (), 0),) + tuple(map(change, w[k+1:]))


def check_prism(ds):
    w = tuple((i+1, (i+1) % len(ds)+1, (i,), d) for i, d in enumerate(ds))
    out = Counter()
    for f, g in [(boundary, prism), (prism, boundary)]:
        for s, u in f(w):
            for v, z in g(u):
                out[z] += s * v
    out[w] += 1
    out[tuple(map(change, w))] -= 1
    assert not any(out.values())


def term(kind, labels):
    end = (('t',),) if kind == 'S' else (('p', labels[-1]),)
    middle = labels[1:] if kind == 'S' else labels[1:-1]
    return end + tuple(('h', i) for i in reversed(middle)) + (('i', labels[0]),)


def differential(expr):
    result = Counter()
    for word, coefficient in expr.items():
        c = coefficient
        for j, (x, *idx) in enumerate(word):
            if x == 'h':
                result[word[:j] + word[j+1:]] += c
                result[word[:j] + (('i', *idx), ('p', *idx)) + word[j+1:]] -= c
                c *= -1
    return result


def check_higher(kind, m):
    labels = list(range(m + 1))
    value = differential({term(kind, labels): 1})
    rhs = Counter()
    last = m - int(kind == 'T')
    for r in range(1, last + 1):
        rhs[term(kind, labels[:r] + labels[r+1:])] += sign(last - r)
        rhs[term(kind, labels[r:]) + term('T', labels[:r+1])] -= sign(last - r)
    assert value == rhs
    assert not any(differential(value).values())


def check_tame(a):
    lam = pi/2 + 1j * atanh(a)
    assert abs(1 / cmath.tan(lam) + 1j*a) < 1e-12
    b = (1, -1j)
    q = tuple(cmath.cos(lam)*z for z in b)
    p = tuple(-cmath.sin(lam)*z for z in b)
    assert abs(q[0] + a*p[1]) + abs(q[1] - a*p[0]) < 1e-12
    assert lam.imag > 0


def main():
    for a in (0.001, 1/3, 0.5, 0.99):
        check_tame(a)
    for m in range(1, 10):
        for ds in product(range(2), repeat=m):
            check_shift(ds)
            if m <= 7:
                check_prism(ds)
    for m in range(13):
        check_higher('S', m)
        if m:
            check_higher('T', m)
    print("tame eigenvalues 4, suspension 1022, prism 254, T/S and d^2 25: OK")


if __name__ == "__main__":
    main()
