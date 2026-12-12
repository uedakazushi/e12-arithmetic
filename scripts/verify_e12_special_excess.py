#!/usr/bin/env python3
"""Exact Koszul homology on the Artin-invariant-five transverse algebra.

After extending scalars, two independent rational linear forms can be chosen
as x+y and x-y up to nonzero scalars. In the basis below only signs occur.
This tests the local equations. It does not evaluate a Chow class.
"""
from itertools import combinations
from math import comb, gcd


def rank(columns, p):
    pivots = {}
    for v in columns:
        while v:
            i = max(v)
            a = v[i]
            if i not in pivots:
                u = pow(a, -1, p)
                pivots[i] = {j: u*b % p for j, b in v.items()}
                break
            for j, b in pivots[i].items():
                c = (v.get(j, 0)-a*b) % p
                if c:
                    v[j] = c
                else:
                    v.pop(j, None)
    return len(pivots)


def homology(p, forms):
    # 0 labels the unit, i>0 labels x^i, -i labels y^i.
    # Relations: xy=0, y^(p+1)=-x^(p+1), x^(p+2)=y^(p+2)=0.
    basis = range(-p, p+2)
    n = len(forms)

    def columns(i):
        for I in combinations(range(n), i):
            for t in basis:
                col = {}
                for j, index in enumerate(I):
                    J = I[:j]+I[j+1:]
                    a, b = forms[index]
                    if j % 2:
                        a, b = -a, -b
                    if 0 <= t < p+1 and a % p:
                        col[J, t+1] = a % p
                    if t <= 0 and b % p:
                        if t == -p:
                            col[J, p+1] = -b % p
                        else:
                            col[J, t-1] = b % p
                yield col

    ranks = [0] + [rank(columns(i), p) for i in range(1, n+1)] + [0]
    return [comb(n, i)*len(basis) - ranks[i] - ranks[i+1]
            for i in range(n+1)]


def check_filtration():
    # Every admissible numerical type of T in dimensions 2r <= 10.
    checked = 0
    for r in range(1, 6):
        for n in range(1, 2*r+1):
            for delta in range(min(n, 2*r-n)+1):
                d = n-delta
                for e in range(3):
                    m = 2*r-n-delta
                    if e > m or (m-e) % 2 or (d == 0 and e != 2):
                        continue
                    w = (m-e)//2
                    h = 5-r+w+e
                    assert h == 5-n+(d+e)//2 and 0 <= h < 6
                    assert 10-n-h == 5-r+delta+w
                    checked += 1
    # Last weight and annihilator depend only on the residue modulo 504.
    for p in range(1, 504, 2):
        if gcd(p, 504) == 1:
            assert pow(p, 6, 504) == 1
    assert [504//gcd(504, p**6-1) for p in (3, 7)] == [9, 7]
    print("numerical types checked:", checked)


if __name__ == "__main__":
    check_filtration()
    a, b, zero = (1, 1), (1, -1), (0, 0)
    for p in [3, 5, 7]:
        for n in [1, 2, 3, 4]:
            for t in range(min(2, n)+1):
                forms = [a, b][:t] + [zero]*(n-t)
                lengths = homology(p, forms)
                m = [2*(p+1), 2, 1][t]
                assert lengths == [m*comb(n, i) for i in range(n+1)]
                if p == 7 and n <= 2:
                    print(f"p={p}, n={n}, t={t}, lengths={lengths}")
        # A repeated equation, unchanged by invertible row operations.
        assert homology(p, [a, a, a]) == [2, 6, 6, 2]
