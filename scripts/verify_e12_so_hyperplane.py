"""Common lifts on a hyperplane, and the transfer obstruction on a test arc.

Run alongside verify_e12_so_ordinary.py and verify_e12_so_transfer.py.
All arithmetic is exact. Monomial slots have six bits (total degree <= 35).
"""
from functools import cache
from itertools import combinations
from math import comb

from verify_e12_so_transfer import rows


def multiply(p, q):
    answer = set()
    for x in p:
        answer ^= {x+y for y in q}
    return answer


def determinants():
    # Basis vectors are bit masks in V0,V1,H0,H1,H2,H3.
    basis = [1, 2, 4, 8+16, 32]
    L = [[set() for _ in range(6)] for _ in range(6)]
    M = [[set() for _ in range(6)] for _ in range(5)]
    for i, vector in enumerate(basis):
        for matrix, target in zip(rows(vector), (L, M)):
            for j, row in enumerate(matrix):
                for k in range(6):
                    if row >> k & 1:
                        target[j][k].add(64**i)

    def next_matrix(A):
        B = [[set() for _ in range(6)] for _ in range(5)]
        for j, row in enumerate(A):
            for a, entry in enumerate(row):
                squared = {2*x for x in entry}
                for k in range(6):
                    B[j][k] ^= multiply(squared, L[a][k])
        return B

    N = next_matrix(M)
    stacked = M + N + next_matrix(N)

    @cache
    def minors(selected):
        # Column 0 is omitted; the remaining five are indexed by masks.
        if not selected:
            return {0: {0}}
        answer = {}
        for mask, coeff in minors(selected[:-1]).items():
            for i, p in enumerate(stacked[selected[-1]][1:]):
                if mask >> i & 1 or not p:
                    continue
                new = answer.setdefault(mask | (1 << i), set())
                new.symmetric_difference_update(multiply(p, coeff))
        return answer

    output = {}
    for indices in combinations(range(15), 5):
        d = 2*sum(1 << (j//5) for j in indices)-6
        if d > 14:
            continue
        p = minors(indices).get(31, set())
        if p:
            assert all(x % 64 for x in p)
            output.setdefault(d, []).append({x-1 for x in p})
    return output


def monomials(d, n):
    if n == 1:
        yield d
        return
    for i in range(d+1):
        for x in monomials(d-i, n-1):
            yield i+64*x


def ranks(polys, d):
    index = {x: i for i, x in enumerate(monomials(d, 5))}
    assert len(index) == comb(d+4, 4)
    pivots = {}

    def insert(a):
        while a:
            i = a.bit_length()-1
            if i not in pivots:
                pivots[i] = a
                return
            a ^= pivots[i]

    sizes = []
    for k, terms in sorted(polys.items()):
        if d < k:
            continue
        for p in terms:
            for m in monomials(d-k, 5):
                insert(sum(1 << index[m+x] for x in p))
        sizes.append(len(pivots))
    if d == 12:
        insert(1 << index[12*64**4])
    assert len(pivots) == len(index)
    print("degree", d, "cumulative ranks", sizes, "final", len(pivots))
    return sizes


def arc():
    # Truncated check with symbolic e,f^{-1}, including the denominator f+X.
    # Tuples store exponents of t,e,f^{-1},q0,q1,q2,s0,s1. We need only t^0..t^15.
    @cache
    def reduce_monomial(i, j, h, a, b, c, u, v):
        if i > 15 or a >= 2:
            return frozenset()
        if v >= 2:
            return reduce_monomial(i+1, j, h+1, a, b, c+1, u, v-2)
        if u >= 2:
            return reduce_monomial(i+1, j, h+1, a+1, b, c, u-2, v)
        if c >= 2:
            out = set()
            for l in (0, 1):
                out ^= reduce_monomial(i+1+3*l, j, h+3*l, a+l, b+1, c-2, u, v)
                out ^= reduce_monomial(i+1+3*l, j+1, h+3*l+1, a+l, b, c-1, u, v)
            return frozenset(out)
        if b >= 2:
            return reduce_monomial(i+1, j+1, h+1, a+1, b-2, c, u, v)
        if a == b == c == u == v == 1:
            return frozenset({(i, j, h)})
        return frozenset()

    leading = []
    for i in range(4):
        for j in range(16):
            total = set()
            for k in range(i, 4):
                for a in range(j+1):
                    if comb(j, a) & 1:
                        total ^= reduce_monomial(k+j-a, 0, k-i+1, 0, 0, 0, k, j+3*a)
            if total:
                assert all(weight == 15 for weight, _, _ in total)
                leading.append((i, j, sorted(total)))
    assert leading == [(2, 7, [(15, 0, 6)]), (3, 7, [(15, 0, 5)])]
    print("arc, numerator through t^15", leading)


def weight_36():
    from verify_e12_so_ordinary import memo, g
    row = {3*g[6]}
    while row:
        assert max(row) in memo[36]
        row ^= memo[36][max(row)]
    print("weight 36 ordinary row g6^3: integral lift checked")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    arc()
    D = determinants()
    assert ranks(D, 12) == [495, 1615, 1792, 1794, 1819]
    assert ranks(D, 14) == [1001, 2810, 3032, 3034, 3059, 3060]
    weight_36()
