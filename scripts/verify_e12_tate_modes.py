"""Finite checks for the exterior-algebra linear algebra in §§TC at primes 2,3,7."""
from itertools import combinations
from math import comb


def rank(columns, p):
    basis = {}
    for entries in columns:
        col = {key: val % p for key, val in entries.items() if val % p}
        while col:
            pivot = min(col)
            if pivot not in basis:
                inv = pow(col[pivot], -1, p)
                basis[pivot] = {j: inv * v % p for j, v in col.items()}
                break
            factor = col[pivot]
            for j, v in basis[pivot].items():
                val = (col.get(j, 0) - factor * v) % p
                if val:
                    col[j] = val
                else:
                    col.pop(j, None)
    return len(basis)


def left(i, xs, w):
    if i >= w or i in xs:
        return None
    return tuple(sorted((i, *xs))), (-1) ** sum(j < i for j in xs)


def kernel21(w):
    for i in range(10):
        for j in range(w):
            if i >= w or i == j:
                yield [(i, j)]
            elif i < j:
                yield [(i, j), (j, i)]


def lift_relations(w):
    for pair in kernel21(w):
        for z in range(w):
            col = {}
            for i, j in pair:
                v = left(z, (j,), w)
                if v:
                    key, sign = v
                    col[i, key] = sign
            yield col


def count(w, r, p):
    # For rank only one may act on the ambient 10-fold factor by G_X.
    right = []
    leftcols = []
    for xs in combinations(range(w), r):
        for i in range(10):
            v = left(i, xs, w)
            if v:
                key, sign = v
                right.append({key: sign})
    if r:
        for xs in combinations(range(w), r - 1):
            col = {}
            for i in range(10):
                v = left(i, xs, w)
                if v:
                    key, sign = v
                    col[i, key] = sign
            leftcols.append(col)
    return 10 * comb(w,r) - rank(right,p) - rank(leftcols,p)


for p in (2,3,7):
    for w in (9,10):
        measured = rank(lift_relations(w), p)
        expected = 10 * comb(w,2) - comb(w,3)
        assert measured == expected
        dims = [count(w,r,p) for r in range(w+1)]
        assert dims == [10*comb(w,r)-comb(w,r+1)-(comb(w,r-1) if r else 0) for r in range(w+1)]
        assert dims[1] == (53 if w == 9 else 54)
        print(f"p={p}, rank(W)={w}, generated={measured}, dims={dims}")
