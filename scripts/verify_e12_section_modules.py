#!/usr/bin/env python3
"""MW basis, six radical classes and actual obstruction orders in char. 3.

Only Python's standard library is used. Coordinates are low-degree first.
The six radical classes are checked in N/3N, not only in its dual.
"""
from math import gcd, lcm


def frobenius_bound():
    costs = {1: 0}
    for n in range(1, 289):
        phi = sum(gcd(j, n) == 1 for j in range(n))
        for m, c in list(costs.items()):
            k = lcm(m, n)
            if c + phi <= 12:
                costs[k] = min(c + phi, costs.get(k, 13))
    assert max(costs) == 210


# F_729 = F_3[u]/(1+u+...+u^6). The integer code is sum a_i 3^i.
def digits(i):
    return [(i // 3**j) % 3 for j in range(6)]


def pack(a):
    return sum(3**j * (v % 3) for j, v in enumerate(a))


def slow_mul(i, j):
    c = [0] * 7
    for h, x in enumerate(digits(i)):
        for k, y in enumerate(digits(j)):
            c[(h+k) % 7] += x*y
    return pack([x - c[6] for x in c[:6]])


exp = [1]
for _ in range(727):
    exp.append(slow_mul(exp[-1], 14))
log = {a: i for i, a in enumerate(exp)}
assert set(log) == set(range(1, 729)) and slow_mul(exp[-1], 14) == 1


def mul(i, j):
    return exp[(log[i]+log[j]) % 728] if i and j else 0


def power(i, n):
    if not i:
        assert n > 0
        return 0
    return exp[n*log[i] % 728]


neg = [mul(2, i) for i in range(729)]
inc = [pack([digits(i)[0]+1] + digits(i)[1:]) for i in range(729)]


def add(i, j):
    return mul(i, inc[mul(j, power(i, -1))]) if i else j


def sub(i, j):
    return add(i, neg[j])


def plus(*polys):
    c = [0] * max(map(len, polys))
    for poly in polys:
        for i, x in enumerate(poly):
            c[i] = add(c[i], x)
    return c


def minus(a):
    return [neg[x] for x in a]


def times(a, b):
    if not a or not b:
        return []
    c = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    c[i+j] = add(c[i+j], mul(x, y))
    return c


def cube(a):
    c = [0] * (3*len(a)-2)
    for i, x in enumerate(a):
        c[3*i] = power(x, 3)
    return c


def check_section(a, b):
    # C=1 in the affine coordinate. Its zeros, if any, are at infinity.
    assert a[-1] and b[-1] and 3*(len(a)-1) == 2*(len(b)-1)
    assert not any(plus(times(b, b), minus(cube(a)), a, [0]*7+[2]))


def section(t, c):
    assert power(t, 252) == add(add(power(t, 224), power(t, 168)), 1)
    z = [add(power(t, 7), power(t, -21)), neg[power(t, -3)],
         0, neg[power(t, 5)], 0, 0, power(t, 3)]
    y = [c, mul(z[0], z[1]), neg[power(t, -6)],
         power(t, 8*243), power(t, 2)]
    check_section(y, z)
    return y, z


def trim(a):
    while a and not a[-1]:
        a.pop()


def inner(s, t):
    if s == t:
        return 4
    # For distinct norm-four sections the intersection length is the
    # finite gcd degree plus the minimum vanishing order at infinity.
    a, b = [plus(x, minus(y)) for x, y in zip(s, t)]
    trim(a)
    trim(b)
    infinity = min(5-len(a) if a else 100, 7-len(b) if b else 100)
    while b:
        while len(a) >= len(b):
            k = mul(a[-1], power(b[-1], -1))
            for j, c in enumerate(b):
                a[j-len(b)] = sub(a[j-len(b)], mul(c, k))
            trim(a)
        a, b = b, a
    return 2 - (len(a)-1 + infinity)


def det(matrix):
    a = [row[:] for row in matrix]
    n, old, sign = len(a), 1, 1
    for i in range(n):
        j = next((j for j in range(i, n) if a[j][i]), None)
        if j is None:
            return 0
        if j != i:
            a[i], a[j] = a[j], a[i]
            sign *= -1
        pivot = a[i][i]
        for j in range(i+1, n):
            for k in range(i+1, n):
                v = pivot*a[j][k] - a[j][i]*a[i][k]
                assert v % old == 0
                a[j][k] = v // old
        old = pivot
    return sign*old


def rank_mod_three(matrix):
    a = [row[:] for row in matrix]
    r = 0
    for i in range(len(a[0])):
        j = next((j for j in range(r, len(a)) if a[j][i] % 3), None)
        if j is None:
            continue
        a[r], a[j] = a[j], a[r]
        for j in range(r+1, len(a)):
            a[j] = [(a[r][i]*x - a[j][i]*y) % 3
                    for x, y in zip(a[j], a[r])]
        r += 1
    return r


def jacobian_reduction(a, b):
    # At C=1 the Jacobian is da - B db + A dc, with dc_0 = 0.
    columns = [[0]*i + [1] for i in range(13)]
    columns += [[0]*i + minus(b) for i in range(19)]
    columns += [[0]*i + a for i in range(1, 5)]
    assert len(columns) == 36
    rows = [[col[i] if i < len(col) else 0 for col in columns]
            + [int(i == j) for j in range(37)] for i in range(37)]
    for j in range(36):
        h = next(h for h in range(j, 37) if rows[h][j])
        rows[h], rows[j] = rows[j], rows[h]
        k = power(rows[j][j], -1)
        rows[j] = [mul(x, k) for x in rows[j]]
        for h, row in enumerate(rows):
            if h != j and row[j]:
                rows[h] = [sub(x, mul(row[j], y)) for x, y in zip(row, rows[j])]
    assert all(row[:36] == [int(i == j) for j in range(36)]
               for i, row in enumerate(rows))
    return [row[36:] for row in rows]


def series_product(a, b, i):
    return plus(*(times(a[j], b[i-j]) for j in range(i+1)))


def obstruction_order(matrix, A, B, i, j, cutoff=28):
    # Lift B^2-A^3+AC^4-x^7 C^6 + u x^i A^j C^(6-2j).
    # A missing coefficient is zero until solved by the Jacobian.
    a, b, c = [A], [B], [[1]]
    c2, c3, c4, c6 = [[1]], [[1]], [[1]], [[1]]
    a2 = [times(A, A)]
    for k in range(1, cutoff+1):
        a.append([])
        b.append([])
        c.append([])
        c2.append(series_product(c, c, k))
        c3.append(cube(c[k//3]) if k % 3 == 0 else [])
        c4.append(series_product(c3, c, k))
        c6.append(series_product(c3, c3, k))
        extra = (c6[k-1] if j == 0 else series_product(a, c4, k-1)
                 if j == 1 else series_product(a2, c2, k-1))
        error = plus(series_product(b, b, k),
                     minus(cube(a[k//3])) if k % 3 == 0 else [],
                     series_product(a, c4, k), [0]*7 + minus(c6[k]),
                     [0]*i + extra)
        assert len(error) <= 37
        correction = []
        for row in matrix:
            x = 0
            for v, z in zip(row, error):
                x = sub(x, mul(v, z))
            correction.append(x)
        if correction[-1]:
            return k
        a[k] = correction[:13]
        b[k] = correction[13:32]
        c[k] = [0] + correction[32:36]
        c2[k] = series_product(c, c, k)
        c4[k] = series_product(c3, c, k)
        a2.append(series_product(a, a, k))
    return None


def main():
    frobenius_bound()
    roots = [t for t in range(1, 729)
             if power(t, 252) == add(add(power(t, 224), power(t, 168)), 1)]
    assert len(roots) == 252
    count = 0
    for t in roots:
        rhs = power(add(power(t, 7), power(t, -21)), 2)
        for c in range(729):
            if sub(power(c, 3), c) == rhs:
                section(t, c)
                count += 1
    assert count == 756
    pairs = [(103, 546), (143, 273), (140, 468), (71, 655),
             (119, 656), (143, 275), (131, 78), (145, 80),
             (142, 614), (49, 656), (43, 328), (104, 273)]
    basis = [section(*p) for p in pairs]
    gram = [[inner(s, t) for t in basis] for s in basis]
    assert det(gram) == 729 and rank_mod_three(gram) == 6
    directions = [(3, 0), (4, 0), (5, 0), (1, 1), (2, 1),
                  (3, 1), (4, 1), (0, 2), (1, 2), (2, 2)]
    vectors = []
    for j in (0, 1, 2, 3, 4, 7):
        t, c = pairs[j]
        s = basis[j]
        q = section(t, add(c, 1))
        row = [inner(s, r)-inner(q, r) for r in basis]
        assert all(x % 3 == 0 for x in row)
        nums = [det(gram[:i]+[row]+gram[i+1:]) for i in range(12)]
        assert all(x % 729 == 0 for x in nums)
        vector = [n // 729 for n in nums]
        assert sum(x*y for x, y in zip(vector, row)) == 12
        vectors.append(vector)
        y, z = s
        a, b = plus(times(z, z), y, [2]), minus(cube(z))
        check_section(a, b)
        matrix = jacobian_reduction(a, b)
        orders = [obstruction_order(matrix, a, b, i, h) for i, h in directions]
        assert orders == [None, None, 28, 11, 5, 13, 2, 28, 1, 1]
    assert rank_mod_three(vectors) == 6
    print("e <= 210, norm-four sections =", count, "det(-N) =", det(gram))
    print("six independent radical sections, order through 28 =", orders)


if __name__ == "__main__":
    main()
