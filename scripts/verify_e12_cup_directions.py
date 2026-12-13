#!/usr/bin/env python3
"""Raw integral equations on a nonsaturated triple, and a square-zero test.

Run python -B verify_e12_cup_directions.py next to verify_e12_cup_restriction.py.
"""
from itertools import combinations, product
from verify_e12_cup_restriction import consistent


def name(i, j, x, y):
    return ('A', i) + min((j, x, y), (x, y, j), (y, j, x))


def scaled(n):
    # W has ordered basis a,v,b,d and an orthogonal complementary summand.
    # No variables killed by a choice of B=0 here.
    def q(i,x):
        return int(x == i ^ 1)
    for (i, u), (j, v) in combinations([(0,1),(2,1),(1,2**n)],2):
        yield {(z,t,a): r for z in ('B','C') for t,a,r in ((i,j,v),(j,i,-u))}
        for x,y in product(range(10),repeat=2):
            z = q(i,y)*q(j,x) if i<j else -q(j,y)*q(i,x)
            yield {name(i,j,x,y):v, name(j,i,x,y):-u,
                   ('C',i,x):-v*q(j,y), ('C',j,x):u*q(i,y),
                   ('B',i,y):-v*q(j,x), ('B',j,y):u*q(i,x),
                   0:-u*v*z}


# Ring F2[x,y,z]/(x^2,y^2,z^2). Monomials are masks; elements
# are bit vectors in the ordered monomial basis.
def mul(*args):
    a = 1
    for b in args:
        c = 0
        for i,j in product(range(8),repeat=2):
            if i&j == 0 and (a>>i)&1 and (b>>j)&1:
                c ^= 1 << (i|j)
        a = c
    return a


def expand(row):
    out = [{} for _ in range(8)]
    for k,v in row.items():
        for i in range(8 if k else 1):
            t = mul(v % 256,1<<i)
            for j in range(8):
                if t>>j&1:
                    out[j][(k,i) if k else 0] = 1
    return out


def triad(symmetric, n=3):
    # u_i=a_i+sum_{j<i} Q_ij b_j in 3 orthogonal hyperbolic planes.
    basis = [[1,0,0,0,0,0],[0,2,1,0,0,0],[0,4,0,16,1,0]]
    for i in (1,3,5):
        basis.append([int(i==j) for j in range(6)])

    def q(i,j):
        out=0
        for r in range(6):
            out ^= mul(basis[i][r],basis[j][r^1])
        return out

    def delta(i,j,x,y):
        out=0
        for a,b in combinations(range(6),2):
            t = mul(basis[i][a],basis[j][b]) ^ mul(basis[i][b],basis[j][a])
            out ^= mul(t,basis[x][b^1],basis[y][a^1])
        return out

    def row(i,j,x,y):
        # A cyclic in the last three letters, B=0, C symmetric on U.
        # key C(i,x) stands for q(C_i,x).
        eq = {name(i,j,x,y):1, name(j,i,x,y):1, 0:delta(i,j,x,y)}
        for a,b,c,d in ((i,x,j,y),(j,y,i,x)):
            key = ('C',)+tuple(sorted((a,b)))
            eq[key] = eq.get(key,0)^q(c,d)
        return eq

    for i,j in combinations(range(n),2):
        for x,y in product(range(6),repeat=2):
            eq = row(i,j,x,y)
            if symmetric:
                # Look for symmetric representative, even with C=0.
                for key,val in row(i,j,y,x).items():
                    eq[key] = eq.get(key,0)^val
                eq = {k:v for k,v in eq.items() if not k or k[0]!='C'}
            yield from expand(eq)


if __name__ == '__main__':
    for n in range(1,8):
        for m in range(1,10):
            assert consistent(scaled(n), 2**m) == (m<=n), (n,m)
    print("Nonsaturated triples, 63 checks through modulus 512: first failure at 2^(n+1).")
    assert consistent(triad(False,2),2)
    assert not consistent(triad(False),2)
    assert consistent(triad(True),2)
    print("Three nilpotents: two directions vanish, three persist, symmetric representative exists.")
