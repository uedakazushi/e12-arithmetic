#!/usr/bin/env python3
"""Test restricted Hasse detection by the original cyclic tensor equations.

Use W=U+U* with Gram matrix ((Q,I),(I,0)), plus a constant orthogonal
summand up to rank ten. Eliminate all A_i and t(i,a)=q(i,a)+2s(i,a)
in the lifting equation over Z/2^(m+1); no four-letter reduction used.
Only the standard library is needed.
"""
from itertools import combinations, combinations_with_replacement, product


def consistent(rows, mod):
    """Sparse elimination, key zero stores the constant term."""
    while mod > 1:
        pivots, even = {}, []

        def reduce_row(row):
            while True:
                row = {k: v % mod for k, v in row.items() if v % mod}
                key = next((j for j in row if j in pivots), None)
                if key is None:
                    return row
                c = row[key]
                for j, v in pivots[key].items():
                    row[j] = row.get(j, 0) - c*v

        for row in rows:
            row = reduce_row(row)
            k = next((j for j, v in row.items() if j and v % 2), None)
            if k is None:
                if row.get(0, 0) % 2:
                    return False
                if row:
                    even.append(row)
            else:
                inv = pow(row[k], -1, mod)
                pivots[k] = {j: v*inv % mod for j, v in row.items()}
        # An even equation may contain a variable pivoted by a later row.
        rows = [{j: v//2 for j, v in reduce_row(row).items()} for row in even]
        mod //= 2
    return True


def equations(Q):
    n = len(Q)
    # Only q(i,.) for i in U is used.
    q = [row + [int(a == i+n) for a in range(n, 10)]
         for i, row in enumerate(Q)]

    def A(i, j, a, l):
        return (i,) + min((j, a, l), (a, l, j), (l, j, a))

    def s(i, a):
        return min(i, a), max(i, a)

    for i, j in combinations(range(n), 2):
        for a, l in product(range(10), repeat=2):
            yield {A(i, j, a, l): 1, A(j, i, a, l): -1,
                   s(i, a): -2*q[j][l], s(j, a): 2*q[i][l],
                   0: -q[j][l]*q[i][a] + q[i][l]*q[j][a]}


def minor(Q, I, J):
    a, b, c = [[Q[i][j] for j in J] for i in I]
    return sum(a[i-2]*(b[i-1]*c[i]-b[i]*c[i-1]) for i in range(3))


def criterion(Q, m):
    if all(a % 2 == 0 for row in Q for a in row):
        return True
    if all(Q[i][i] % 2 == 0 for i in range(len(Q))):
        return False
    triples = list(combinations(range(len(Q)), 3))
    return all(not minor(Q, I, J) % 2**m for I in triples for J in triples)


def check(Q, m):
    result = consistent(equations(Q), 2**(m+1))
    assert result == criterion(Q, m), (Q, m, result)
    return result


def verify():
    for n in (2, 3, 4):
        entries = list(combinations_with_replacement(range(n), 2))
        vanish = 0
        for x in product(range(2), repeat=len(entries)):
            Q = [[0]*n for _ in range(n)]
            for (i, j), v in zip(entries, x):
                Q[i][j] = Q[j][i] = v
            vanish += check(Q, 1)
        print(f"F2 rank-{n} directions: {vanish}/{2**len(entries)} vanish")
    for r in (1, 2, 3):
        a = 2**r
        for m in range(1, 8):
            assert check([[1, 0, 0], [0, 1, 0], [0, 0, a]], m) == (m <= r)
            assert check([[1, 0, 0], [0, 0, a], [0, a, 0]], m) == (m <= 2*r)
            assert check([[2, 0, 0], [0, 2, 0], [0, 0, a]], m)
    print("Mixed lifts: diagonal and alternating blocks through 2^7 verified.")


if __name__ == '__main__':
    verify()
