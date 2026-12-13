"""Tests of the jet and p-curvature identities on a split quadratic module.

The tests do not compute a geometric connection. Coordinates in each pair
are dual, with e,f in slots 0,1. Index i in 2..11 is a middle direction.
"""
from itertools import product

BASIS = [tuple(int(i == j) for j in range(12)) for i in range(12)]
E, F = BASIS[:2]
MID = range(2, 12)


def q(a, b):
    return sum(x * b[i ^ 1] for i, x in enumerate(a))


def add(*terms):
    return tuple(map(sum, zip(*terms)))


def mul(s, v):
    return tuple(s * x for x in v)


def red(v, p):
    return tuple(x % p for x in v)


def recover(rows, rhs, p):
    a = [[v[i ^ 1] % p for i in range(12)] + [r % p]
         for v, r in zip(rows, rhs)]
    for i in range(12):
        k = next(k for k in range(i, 12) if a[k][i])
        a[i], a[k] = a[k], a[i]
        a[i] = red(mul(pow(a[i][i], -1, p), a[i]), p)
        for j in range(12):
            if j != i:
                a[j] = red(add(a[j], mul(-a[j][i], a[i])), p)
    return tuple(row[-1] for row in a)


def log_residue(i, v):
    return add(mul(v[0], BASIS[i]), mul(-v[i ^ 1], F))


def curvature(i, v, p):
    # Constant residue, X_i^[p] = X_i in a log chart.
    z = log_residue(i, v)
    w = log_residue(i, z)
    assert w == (0,) * 12
    return red(add(w, mul(-1, z)), p)


def run(p):
    count = 0
    for i, j in product(MID, repeat=2):
        for v in BASIS:
            lhs = curvature(i, curvature(j, v, p), p)
            assert lhs == red(mul(-q(BASIS[i], BASIS[j]) * q(F, v), F), p)
    # e(x)=(1+l.x+Q(x))(e+x-Q(x)f). Along s,t with s²=t²=0 the
    # p-th power of the unit is 1, also for p=2. Use a variable second
    # field (1+x_i) d_j so its derivative contributes d_j e.
    for i in MID:
        j = i ^ 1
        for scale in (0, 1, 3):
            l = [scale * (k + 1) for k in range(12)]
            first = [add(BASIS[k], mul(l[k], E)) for k in range(12)]
            xy = add(mul(-1, F), E, mul(l[i], BASIS[j]),
                     mul(l[j], BASIS[i]), first[j])
            rows = [E, *first[2:], xy]
            assert q(E, xy) == -1 and q(first[i], first[j]) == 1
            for w in [*BASIS, tuple(range(12))]:
                # H(x)=(1+l.x+Q(x))(w_f+x.w-Q(x)w_e) on this jet.
                h = w[1]
                dh = [w[k ^ 1] + h * l[k] for k in range(12)]
                xyh = h - w[0] + l[i]*w[j ^ 1] + l[j]*w[i ^ 1] + dh[j]
                assert recover(rows, [h, *dh[2:], xyh], p) == red(w, p)
                count += 1
    print(f"p={p}: {count} jets, 1200 curvature products OK")


if __name__ == "__main__":
    for prime in (2, 3, 5, 7, 37, 41, 43):
        run(prime)
