#!/usr/bin/env python3
"""On labels 1..21, certify integrally that 2 mu^4 is a Hochschild boundary.
All arithmetic is exact. Only the normalized cochains are used."""
from fractions import Fraction
from verify_e12_sign_eight import four, binary, target, degree, parity

WINDOW = range(21)


def paths(j, n):
    if not n:
        yield ()
        return
    for a in range(1, 16):
        t = target(j, a)
        if t in WINDOW:
            for p in paths(t, n - 1):
                yield (a,) + p


def out(p):
    """Output loses precisely one copy of each exterior generator."""
    s = 0
    for i in range(4):
        n = sum((x >> i) & 1 for x in p)
        if n not in (1, 2):
            return None
        s |= (n - 1) << i
    return s


def terms(j, p):
    a, b, c, d = p
    q = out(p[1:])
    if q is not None:
        yield (target(j, a), p[1:]), binary(a, q)
    q = out(p[:-1])
    if q is not None:
        yield (j, p[:-1]), binary(q, d)
    sigma = -1
    for i, (s, t) in enumerate(zip(p, p[1:])):
        if not s & t and out(p[:i] + (s | t,) + p[i+2:]) is not None:
            yield (j, p[:i] + (s | t,) + p[i+2:]), sigma * binary(s, t)
        sigma *= parity(s.bit_count() - 1)


def equations():
    for j in WINDOW:
        for p in paths(j, 4):
            if out(p) is None:
                # Terms of the differential vanish individually here.
                assert four(p) == 0
                assert not any(k for _, k in terms(j, p))
                continue
            r = {}
            for i, k in terms(j, p):
                r[i] = r.get(i, 0) + k
            yield r, 2 * four(p)


def solve():
    pivots = {}
    for row, v in equations():
        while row:
            j = max(row)
            d = row[j]
            if not d:
                del row[j]
                continue
            if j not in pivots:
                u = Fraction(1, d)
                pivots[j] = ({i: u*k for i, k in row.items()}, u*v)
                break
            old, rhs = pivots[j]
            for i, k in old.items():
                row[i] = row.get(i, 0) - d*k
                if not row[i]:
                    del row[i]
            v -= d*rhs
        if not row:
            assert not v
    f = {}
    for j, (row, v) in sorted(pivots.items()):
        value = v - sum(k*f.get(i, 0) for i, k in row.items())
        if value:
            assert value.denominator == 1
            f[j] = int(value)
    return f


if __name__ == "__main__":
    f = solve()
    for (j, p), v in f.items():
        k, n = j, -2
        for a in p:
            n += degree(k, a)
            k = target(k, a)
        assert target(j, out(p)) == k and degree(j, out(p)) == n
    count = 0
    for row, v in equations():
        count += 1
        assert sum(k*f.get(i, 0) for i, k in row.items()) == v
    print(count, "equations")
    assert count == 6174 and len(f) == 939
    print("2 mu^4 = B_f integrally on the first 21 labels;", len(f), "nonzero entries")
