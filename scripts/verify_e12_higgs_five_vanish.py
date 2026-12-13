"""Exact F2 exterior calculation on the ordered triangle.

The four y's, four theta's and all eight independent one-forms square
to zero. The remaining three coefficients F,Y01,Y12 are polynomial.
"""
from itertools import combinations


class Poly(frozenset):
    def __add__(self, other):
        return Poly(self.symmetric_difference(other))

    def __mul__(self, other):
        out = set()
        for a,i,j,k in self:
            for b,l,m,n in other:
                if not a & b:
                    x = (a|b,i+l,j+m,k+n)
                    if x in out:
                        out.remove(x)
                    else:
                        out.add(x)
        return Poly(out)


def add(all_terms):
    return sum(all_terms,Poly())


def prod(all_terms):
    z = Poly([(0,0,0,0)])
    for p in all_terms:
        z = z*p
    return z


def d(p):
    return add(Poly([((a^(1<<b)) | (1<<(b+4)),i,j,k)])
               for a,i,j,k in p for b in range(4)
               if a & (1<<b) and not a & (1<<(b+4)))


def gamma(k, U):
    return add(prod(xs) for xs in combinations(U,k))


def check(n):
    y,t,u,v = [[Poly([(1<<(a+i),0,0,0)]) for i in range(4)]
               for a in (0,4,8,12)]
    F = Poly([(0,1,0,0)])
    Y = Poly([(0,0,1,0)])
    Z = Poly([(0,0,0,1)])
    pairs = range(0,2*n,2)
    Q = [y[i]*y[i+1] for i in pairs]
    H = add(q*t[i]*t[i+1] for q,i in zip(Q,pairs))
    S = add(a*d(b) for a,b in combinations(Q,2))
    A = add(Q)*F
    T = [y[i]*t[i^1]*F if i < 2*n else Poly() for i in range(4)]
    U = [y[i]*u[i] for i in range(4)]
    V = [y[i]*v[i] for i in range(4)]
    W = [a+b+c for a,b,c in zip(U,V,T)]
    assert d(A) == add(T)
    assert gamma(2,T) == (H+d(S))*F*F
    E = [U,V,W]
    R = [add(x) for x in E]
    Y02 = Y+Z+F*F
    B = [gamma(2,x)+H*h for x,h in zip(E,(Y,Z,Y02))]
    P = [gamma(4,x)+H*h*gamma(2,x) for x,h in zip(E,(Y,Z,Y02))]
    G = A*(R[0]+R[1])+S*F*F
    for p,b,x in zip(P,B,R):
        assert d(b) == x*d(x)
        assert d(p) == x*d(x)*b
    assert d(G)+add(B) == R[0]*R[1]+A*d(R[2])
    c = d(R[2])*G + R[0]*B[1] + B[0]*R[1]
    psi = B[0]*B[1] + R[2]*c + A*(d(R[0])*B[0]+d(R[1])*B[1])
    assert d(psi) == add(d(p) for p in P)
    answer = psi+add(P)
    assert answer == (Poly([(255,4,0,0)]) if n == 2 else Poly())
    print("complete pairs",n,"terms of psi, edge sum, remainder",
          len(psi),len(add(P)),len(answer))



def triangle():
    from verify_e12_higgs_five_six import (
        ZERO, ALPHA, CHI, PHI, cells, matrix, snf, reps, transforms, restrictions,
        compose, rk, rotations
    )
    A,B = map(cells,(3,4))
    D = {}
    for w in (ZERO, ALPHA):
        U,_ = snf(matrix(A[w],B[w]))
        D[w] = U, reps(U), B[w], {x:i for i,x in enumerate(B[w])}
    T = transforms(D)
    M = restrictions(A,D,3)
    N = {}
    for a,b in combinations(range(5),2):
        J = (2*a,2*a+1,2*b,2*b+1)
        targets = [J+(11,),J[:2]+(10,11,11),J[2:]+(10,11,11)]
        def value(z):
            return sum(c for i,c in z.items() for w,K in [B[ZERO][i]]
                       if K == J and tuple(sorted(w)) in targets) % 2
        N[a,b] = sum(value(z)<<i for i,z in enumerate(D[ZERO][1]))
    odd = M[ALPHA][0,1,3][0]
    assert odd == 9
    rows = []
    for i,c in [(0,4),(2,6),(4,4)]:
        a,m = T[ZERO][i,6,1]
        b,n = T[ALPHA][2,c,1]
        assert a == ALPHA == b
        rows.append(compose(compose(odd,n),m))
    print("triangle",rows)
    assert rows == [815124,533059,19091]
    assert N[3,4] == 1033
    assert CHI == PHI ^ rows[0] ^ rows[1] ^ rows[2] ^ 1033
    witness = 11265
    checks = list(N.values())
    checks.extend(M[ZERO][0,1,2])
    print("vanishing checks", checks)
    assert all((witness&row).bit_count()%2 == 0 for row in checks)
    assert (witness&CHI).bit_count()%2 == 1
    assert rk(checks+[CHI]) == rk(checks)+1



def four():
    from verify_e12_higgs_five_six import lowcells, active, matrix, snf, differential, column
    from verify_e12_higgs_shuffle import STAGE, weight, dominant
    from itertools import product
    from collections import defaultdict, Counter
    for a in range(1,5):
        A = lowcells(a,3,a)
        B = lowcells(a,4,a-1)
        total = 0
        for w,L in B.items():
            lo = [x for x in A[w] if active(x,2)]
            idx = {x:i for i,x in enumerate(x for x in L if active(x,2))}
            U,_ = snf([column(((y,c) for y,c in differential(*x) if y in idx),idx)
                        for x in lo])
            assert len(U) == len(idx) and all(k == 1 for k,i,v in U)
            total += len(idx)
        print("four mixed",a,total)

    def make(r):
        g = defaultdict(list)
        for x in product((0,1,2,3,10,11),repeat=5):
            if min(x[i:]+x[:i] for i in range(5)) != x:
                continue
            if sum(STAGE[k] for k in x) != 8-r:
                continue
            for J in combinations(range(4),r):
                w = tuple(j-k for j,k in zip(weight(x),weight(J)))
                if dominant(w):
                    g[w].append((x,J))
        return g

    A,B = make(3),make(4)
    for w,terms in sorted(B.items()):
        U,_ = snf(matrix(A[w],terms,4))
        print("four pure",w,len(A[w]),len(terms),Counter(j for j,k,v in U))
        assert len(U)==len(terms)
        assert [j for j,k,v in U if j!=1] == ([2] if not any(w) else [])


if __name__ == "__main__":
    for n in range(3):
        check(n)
    four()
    triangle()
