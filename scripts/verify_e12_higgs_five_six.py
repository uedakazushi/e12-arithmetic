"""Restrictions of integral P5[2] to six and eight directions.

Use the same ordered integral pivots as verify_e12_higgs_five_line.
Rows and columns over F2 are stored with the first entry in the units bit.
"""
from collections import Counter
from itertools import combinations
from verify_e12_higgs_five_line import cells, matrix, read, reps, rk, rotations, sign, snf
from verify_e12_higgs_shuffle import weight, column, differential
from verify_e12_higgs_four_term import cells as lowcells

ZERO = (0,) * 5
ALPHA = (1, 1, 0, 0, 0)
CHI, PHI, OMEGA, DOUBLE = 1580235, 1835014, 1524735, 1 << 20


def active(x, n):
    return all(i < 2*n or i >= 10 for a in x for i in a)


def check_low():
    """Mixed words after restriction. Only d_minus is needed."""
    for n in (3, 4):
        dims = []
        for a in range(1, 5):
            A = lowcells(a, 3, a)
            B = lowcells(a, 4, a-1)
            total = rank = 0
            for w, L in B.items():
                lo = [x for x in A[w] if active(x, n)]
                idx = {x: i for i, x in enumerate(x for x in L if active(x, n))}
                U, _ = snf([
                    column(((y,c) for y,c in differential(*x) if y in idx), idx)
                    for x in lo
                ])
                total += len(idx)
                rank += len(U)
                assert all(k == 1 for k, i, v in U)
            dims.append((total, rank))
        print("mixed", 2*n, dims)
        assert dims == {
            3: [(4,4), (22,21), (261,235), (1356,1206)],
            4: [(9,9), (58,54), (942,821), (5552,4643)]
        }[n]


def transpose(M, size):
    return [sum(((v >> j) & 1) << i for i,v in enumerate(M)) for j in range(size)]


def compose(v, M):
    assert v < 1 << len(M)
    result = 0
    for i, r in enumerate(M):
        if (v >> i) & 1:
            result ^= r
    return result


def basis(M):
    piv = {}
    for v in M:
        while v:
            i = v.bit_length()-1
            if i not in piv:
                piv[i] = v
                break
            v ^= piv[i]
    return list(piv.values())


def restrictions(A, D, n):
    """Matrices of the restrictions to ordered coordinate subspaces."""
    out = {}
    for wt, (U,V,B,I) in D.items():
        a = [x for x in A[wt] if active(x,n)]
        b = [x for x in B if active(x,n)]
        idx = {x:j for j,x in enumerate(b)}
        small, _ = snf(matrix(a,b,2*n))
        factors = [k for k,i,v in small if k % 2 == 0]
        if sum(wt):
            assert all(k % 4 for k in factors)
        else:
            assert factors == {3: [2]*4 + [12], 4: [2]*10 + [6]*2 + [12]}[n]
        maps = {}
        for S in combinations(range(5), n):
            if any(wt[i] and i not in S for i in range(5)):
                continue
            f = {2*j+k:2*i+k for i,j in enumerate(S) for k in (0,1)}
            f.update({10:10, 11:11})
            def restrict(z):
                return {
                    idx[tuple(tuple(f[i] for i in y) for y in B[j])]:c
                    for j,c in z.items() if all(i in f for y in B[j] for i in y)
                }
            maps[S] = transpose([read(restrict(z),small) for z in V], len(factors))
        out[wt] = maps
    return out


def root(z, B, f, b, c, k):
    """Coefficient of t^k for a root subgroup followed by a Weyl element."""
    D = Counter()
    for j, c0 in z.items():
        w, J = B[j]
        ops = []
        for i, a in enumerate(w):
            if a == b:
                ops.append((i,c^1,1))
            if a == c:
                ops.append((i,b^1,-1))
        for i, a in enumerate(J,5):
            if a == (b^1):
                ops.append((i,c,1))
            if a == (c^1):
                ops.append((i,b,-1))
        for L in combinations(ops,k):
            a = list(w+J)
            cf = c0
            for i, h, e in L:
                a[i] = h
                cf *= e
            J1 = tuple(f[i] for i in a[5:])
            if len(set(J1)) < 4:
                continue
            w1 = tuple(f[i] for i in a[:5])
            D[min(rotations((w1,tuple(sorted(J1))),5))] += cf * sign(J1)
    return {j:c for j,c in D.items() if c}


def transforms(D):
    result = {}
    for wt, (_,V,B,_) in D.items():
        out = {}
        for b,c in combinations(range(10),2):
            if b//2 == c//2:
                continue
            for k in range(1,5):
                w = tuple(x-y*k for x,y in zip(wt,weight((b,c))))
                order = sorted(range(5), key=lambda j: -abs(w[j]))
                v = tuple(abs(w[j]) for j in order)
                if v not in D:
                    continue
                f = {2*j+a:2*order.index(j)+(a^(w[j]<0)) for a in (0,1) for j in order}
                f.update({10:10, 11:11})
                U1,V1,_,I1 = D[v]
                M = []
                for z in V:
                    d = root(z,B,f,b,c,k)
                    M.append(read({I1[x]:t for x,t in d.items()},U1))
                if any(M):
                    out[b,c,k] = v, transpose(M,len(V1))
        result[wt] = out
    return result


def closure(M, T, mod2):
    H = {w:basis([v for L in maps.values()
                  for v in (L[:-1] if w == ZERO and mod2 else L)]) for w,maps in M.items()}
    def ranks(H):
        return tuple(len(H[w]) for w in sorted(H))
    obs = [ranks(H)]
    for _ in range(2):
        H = {w:basis(H[w]+[compose(x,L) for a,L in T[w].values()
                            for x in H[a]]) for w in H}
        obs.append(ranks(H))
    print("mod", 2 if mod2 else 4, obs)
    assert all((x & OMEGA).bit_count()%2 == 0 for x in H[ZERO])
    if mod2:
        assert all((x & DOUBLE) == 0 for x in H[ZERO])
    r = 19 if mod2 else 20
    assert obs == [(13 if mod2 else 19,3,0,0,0,1),
                   (13 if mod2 else 19,7,2,0,1,1), (r,7,2,3,1,1)]



def cartier(D):
    """Coefficient of y_J theta_J after putting z in the five slots."""
    q = [(2*i, 2*i+1) for i in range(5)]

    def polynomial(word):
        terms = [()]
        for i in word:
            block = [()] if i == 11 else q if i == 10 else [(i^1,)]
            terms = [s+t for s in terms for t in block if len(set(s+t)) == len(s+t)]
        return [tuple(sorted(s)) for s in terms]

    for w, (_,V,B,_) in D.items():
        rows = Counter()
        for i,z in enumerate(V):
            for j,c in z.items():
                if c%2:
                    word,J = B[j]
                    if polynomial(word).count(J) % 2:
                        rows[J] ^= 1 << i
        rows = {x:r for x,r in sorted(rows.items()) if r}
        if w == ZERO:
            expected = [4162,14528,12353,13384,10370,8195,9226,2177,3208,1033]
            assert rows == dict(zip((a+b for a,b in combinations(q,2)), expected))
            assert rk(expected) == 4
            assert all(rows[a+b]^rows[a+c]^rows[b+c] == 0
                       for a,b,c in combinations(q,3))
        elif w == (2,2,0,0,0):
            assert rows == {(1,3)+s:1 for s in q[2:]}
        else:
            assert not rows
        print("diagonal", w, list(rows.values()))


def main():
    check_low()
    A,B = map(cells,(3,4))
    D = {}
    for w in sorted(B):
        if sum(w)>4 or w[0]>2:
            continue
        U,_ = snf(matrix(A[w],B[w]))
        D[w] = U, reps(U), B[w], {x:i for i,x in enumerate(B[w])}
    full = (21,7,2,3,1,1)
    assert tuple(len(V) for U,V,b,I in D.values()) == full
    cartier(D)
    T = transforms(D)
    M = restrictions(A,D,3)
    closure(M,T,False)
    closure(M,T,True)
    a,g = T[ZERO][0,3,1]
    b,h = T[ALPHA][2,5,1]
    assert a == b == ALPHA
    rows = [
        M[ZERO][0,1,2][2], M[ZERO][0,1,3][1], M[ZERO][0,3,4][2],
        compose(compose(M[ALPHA][0,1,3][0], h), g)
    ]
    print("correction", rows)
    assert rows == [10370,528,1033,275030]
    assert PHI ^ rows[0] ^ rows[1] ^ rows[2] ^ rows[3] == CHI
    N = restrictions(A,D,4)
    for mod2 in (False,True):
        ranks = tuple(rk([v for L in maps.values()
                          for v in (L[:-1] if mod2 and w == ZERO else L)])
                      for w,maps in N.items())
        print("eight", mod2, ranks)
        assert ranks == (21-int(mod2),) + full[1:]
    assert (N[ZERO][0,1,2,3][1] & OMEGA).bit_count() % 2


if __name__ == "__main__":
    main()
