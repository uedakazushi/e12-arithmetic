#!/usr/bin/env python3
"""Six successive height equations after characteristic-two normalization.

Use only the standard library.  Variables U,V,B,A,H,K denote the coefficients
of xyz,x^3 z,yz,xz,x^2 z,z, respectively. All computations are on monomials;
in particular this checks identities, not just values at rational points.
"""
from collections import Counter
from math import factorial, prod

terms = {"U": (1, 1, 1), "V": (3, 0, 1), "B": (0, 1, 1),
         "A": (1, 0, 1), "H": (2, 0, 1), "K": (0, 0, 1)}
terms.update({f"f{i}": (i, 1, 0) for i in range(5)})
terms.update({f"g{i}": (i, 0, 0) for i in range(6)})


def enumerate_terms(k, keys):
    # Use nonnegative multiplicities, constrained first by the w-exponent.
    def rec(i, left, x, y, z, word, den):
        if left == 0:
            if x % 7 or y % 3 or z % 2:
                return
            a, b, c = x//7, y//3, z//2
            assert a+b+c+len(word) == k
            coef, rem = divmod(factorial(k), den*prod(map(factorial, (a, b, c))))
            assert rem == 0
            yield tuple(sorted(word)), (-1)**(k+a+b)*coef
            return
        if i == len(keys):
            return
        key = keys[i]
        u, v, d = terms[key]
        weight = 42-6*u-14*v-21*d
        for j in range(left//weight+1):
            if min(x-j*u, y-j*v, z-j*d) < 0:
                break
            yield from rec(i+1, left-j*weight, x-j*u, y-j*v, z-j*d,
                           word+[key]*j, den*factorial(j))
    yield from rec(0, k, k, k, k, [], 1)


def polynomial(words):
    return {tuple(sorted(w.split())) for w in words}


expected = [polynomial([k]) for k in "UVBA"]
expected.append(polynomial(["H f1", "K f3"]))
last = polynomial(["K K K", "H K K g5", "H H K g3", "H H H g1"])
for u in expected[-1]:
    for v in polynomial(["f4 "*8, "f2 f2", "f1 f3"]):
        last.add(tuple(sorted(u+v)))
expected.append(last)
for s, target in enumerate(expected, 1):
    keys = [v for v in terms if v not in "UVBA"[:s-1]]
    residues = Counter()
    for monomial, value in enumerate_terms(2**s-1, keys):
        residues[monomial] += value
    nonzero = {w: v % 2**s for w, v in residues.items() if v % 2**s}
    assert nonzero == {w: 2**(s-1) for w in target}
    print(f"s={s}: {len(nonzero)} surviving monomials modulo 2^{s}")
