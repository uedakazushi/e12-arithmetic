"""Check the PD obstruction directly on the singular E12 chart, without Morse coordinates.

f = z^2 + x*y + a*x*y*z - y^3 - x^7 - t, e = dx dy dz / df.
P = (t^k)|_{f=0}. Divide P-P(0) by the gradient, then take -div.
The largest order of Taylor data that can reach the n-th obstruction is 2n.
"""
from collections import Counter
from math import prod

ZERO = (0, 0, 0)
TERMS = {(0, 0, 2): 1, (1, 1, 0): 1, (0, 3, 0): -1, (7, 0, 0): -1}


def plus(u, v):
    return tuple(a+b for a, b in zip(u, v))


def lower(u, i):
    return tuple(x-(i == j) for j, x in enumerate(u))


def power(h, k, p, limit):
    d = {ZERO: 1}
    for _ in range(k):
        out = Counter()
        for u, c in d.items():
            for v, b in h.items():
                if sum(u) + sum(v) <= limit:
                    out[plus(u, v)] += c*b
        d = {u: c % p for u, c in out.items() if c % p}
    return d


def gradient(h):
    return [{lower(u, i): c*u[i] for u, c in h.items() if u[i]} for i in range(3)]


def step(P, grad, p, order, rev):
    """Perform division by formal substitution, with two opposite choices of pivot."""
    rows = [Counter() for _ in range(order+1)]
    for u, c in P.items():
        rows[sum(u)][u] += c
    div = Counter()
    for degree in range(1, order+1):
        for u, c in rows[degree].items():
            if c % p == 0:
                continue
            i = next(j for j in rev if u[j])
            direction = (1, 0, 2)[i]
            v = lower(u, i)
            scalar = c * pow((1, 1, 2)[i], -1, p) % p
            if v[direction]:
                div[lower(v, direction)] -= scalar*v[direction]
            for w, b in grad[direction].items():
                if sum(w) > 1 and degree-1+sum(w) <= order:
                    rows[degree-1+sum(w)][plus(v, w)] -= scalar*b
    return {u: c % p for u, c in div.items() if c % p}


def find(p, k, nmax, a, rev):
    h = dict(TERMS)
    h[(1, 1, 1)] = a
    grad = gradient(h)
    P = power(h, k, p, 2*nmax)
    for n in range(nmax+1):
        if P.get(ZERO):
            return n, P[ZERO]
        if not P:
            return None
        P = step(P, grad, p, 2*(nmax-n), rev)
    return None


def coefficient(p, k, n, a):
    r = (p-1)//2
    start = n-k
    value = prod(2*j+1 for j in range(start+1, n+1)) * pow(2, -k, p)
    if start == r:
        # q=XY+Z^2. The formal moment on (XY)^i Z^(2r-2i) is
        # i! (2(r-i)-1)!! / 2^(r-i), hence Hasse divided by the
        # coefficient ratio for (XY)^r, equal to (-1)^r/r!.
        value *= prod(range(1, r+1)) * (-1)**r * pow(a, p-1, p)
    return (-1)**n * value % p


def check(p):
    r = (p-1)//2
    for a in (1, 0):
        for k in range(p+1):
            first = k if k < r else k+r
            limit = first if k < p else first+1
            value = coefficient(p, k, first, a)
            target = (first, value) if value else None
            for order in ((0, 1, 2), (2, 1, 0)):
                ans = find(p, k, limit, a, order)
                assert ans == target, (p, k, a, order, target, ans)
    print("p =", p, "exponents for N=0,...,p+r-1:",
          [min(n+1, max(r, n-r+1), p) for n in range(p+r)])


if __name__ == "__main__":
    for prime in (3, 5, 7, 11, 13, 17):
        check(prime)
    print("OK: direct gradient division, both pivot orders, a=0,1")

    # The chart has one nondegenerate critical point at the origin locally.
    # Use the same division over Z/p^s, without reducing the recursions mod p.
    def valuation(n, p):
        acc = 0
        for j in range(1, 2*n+2, 2):
            while j % p == 0:
                j //= p
                acc += 1
        return acc

    for prime, s, limit in ((3, 2, 14), (3, 3, 15), (3, 4, 18), (5, 2, 17), (7, 2, 20)):
        success = []
        for k in range(limit+1):
            b, bad = 0, None
            while k+(prime**b-1)//2 <= limit:
                n = k+(prime**b-1)//2
                if valuation(n, prime)-b < s:
                    bad = n
                    break
                b += 1
            actual = find(prime**s, k, limit, 1, (0, 1, 2))
            assert (None if actual is None else actual[0]) == bad, (prime, s, k, actual, bad)
            if bad is None:
                success.append(k)
        print("mod", prime**s, "through u^", limit, "minimum k =", min(success))
    print("OK: odd prime powers")
