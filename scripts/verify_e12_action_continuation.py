#!/usr/bin/env python3
"""Finite sign and filtration checks.  Pure Python with integral matrices."""
from itertools import product
from random import Random


def weight(vertices):
    if not any(vertices):
        return (0, 0)
    return sum(vertices), len(vertices)-1-vertices.index(1)


def relative_filtration():
    tested = 0
    for n in range(11):
        for v in product((0, 1), repeat=n+1):
            if not any(v):
                continue
            a, w = v.index(1), weight(v)
            for i in range(n+1):
                for j in range(i,n+1):
                    # Consume the prefix and suffix into the coefficient.
                    new = weight(v[i:j+1])
                    assert new <= w
                    assert (new == w) == (j==n and i<=a)
                    tested += 1
                    if i==j:
                        continue
                    # Multiply arrows x_{i+1},...,x_j.
                    new = weight(v[:i+1]+v[j:])
                    assert new <= w
                    assert (new == w) == (j==i+1 or j<=a)
                    tested += 1
    print(tested, "relative filtration comparisons")


def zero(n,m):
    return [[0]*m for _ in range(n)]


def identity(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def add(*ms):
    return [[sum(c) for c in zip(*rows)] for rows in zip(*ms)]


def neg(m):
    return [[-v for v in row] for row in m]


def mul(a,b,*rest):
    assert len(a[0])==len(b)
    c=zero(len(a),len(b[0]))
    for i, row in enumerate(a):
        for j, val in enumerate(row):
            if val:
                for k, v in enumerate(b[j]):
                    c[i][k]+=val*v
    return mul(c,*rest) if rest else c


def inv3(a):
    assert mul(a,a,a)==zero(len(a),len(a))
    return add(identity(len(a)),neg(a),mul(a,a))


def prefix_faces():
    rng=Random(60771)
    u,v=[[1,2],[1,3]],[[3,-2],[-1,1]]
    assert mul(u,v)==mul(v,u)==identity(2)
    def h(word):
        return word[:-1]+[mul(u,word[-1]),v]
    def face(word,j):
        return word[:j]+[mul(word[j+1],word[j])]+word[j+2:]
    steps=0
    for a in range(12):
        for trial in range(10):
            word=[[[rng.randrange(-5,6) for _ in range(2)]
                    for _ in range(2)] for j in range(a+1)]
            assert face(h(word),a)==word
            for j in range(a):
                assert face(h(word),j)==h(face(word,j))
                assert (-1)**(a+j)+(-1)**(a+j-1)==0
                steps+=1
    print(steps,"prefix faces identified, 120 last faces cancelled")


# A[2], (B+B'+A)[1], (E+E).  Every slot has a survivor, plus
# Z[-(-1)] -> Z[0] and Z[0] -> Z[-1] with the identity differential.
shift=(2,1,1,1,0,0)
degree=(0,-1,0,0,1)
N=30
I=identity(N)
Z=zero(N,N)
J=zero(N,6)
P=zero(6,N)
h=zero(N,N)
d=zero(N,N)
small=zero(6,6)
for i,sh in enumerate(shift):
    P[i][5*i]=J[5*i][i]=1
    for a,b in ((1,2),(3,4)):
        d[5*i+b][5*i+a]=h[5*i+a][5*i+b]=(-1)**sh
for a,b,val in ((0,1,1),(0,2,1),(0,3,1),
                (3,4,1),(2,4,-1),(1,5,1),(3,5,-1)):
    small[b][a]=val
base=add(d,mul(J,small,P))
assert mul(base,base)==Z
assert add(mul(d,h),mul(h,d),mul(J,P))==I


def test_contraction(seed,strict_inclusion):
    rng=Random(seed)
    g=zero(N,N)
    for i,j in product(range(N),repeat=2):
        a,x=divmod(i,5)
        b,y=divmod(j,5)
        if shift[a]>=shift[b] or degree[x]-shift[a]!=degree[y]-shift[b]:
            continue
        if (strict_inclusion and not y) or (not strict_inclusion and not x):
            continue
        g[i][j]=rng.randrange(-3,4)
    total=mul(add(I,g),base,inv3(g))
    delta=add(total,neg(d))
    jh=mul(inv3(mul(h,delta)),J)
    ph=mul(P,inv3(mul(delta,h)))
    hh=mul(h,inv3(mul(delta,h)))
    assert (jh==J if strict_inclusion else ph==P)
    assert mul(total,total)==Z
    assert mul(total,jh)==mul(jh,small)
    assert mul(small,ph)==mul(ph,total)
    assert mul(ph,jh)==identity(6)
    assert add(mul(total,hh),mul(hh,total),mul(jh,ph))==I
    assert mul(hh,hh)==Z
    assert mul(hh,jh)==zero(N,6) and mul(ph,hh)==zero(6,N)
    return max(abs(x) for m in (jh,ph,hh) for row in m for x in row)


def corner():
    g=zero(N,N)
    k=zero(N,N)
    g[5][4]=1
    k[21][5]=-1
    total=mul(add(I,k),add(I,g),base,inv3(g),inv3(k))
    comparison=mul(add(I,k),add(I,g))
    assert mul(comparison,base)==mul(total,comparison)
    wrong=add(I,k,g)
    defect=add(mul(wrong,base),neg(mul(total,wrong)))
    witness=[(a,b,z) for a,row in enumerate(defect)
              for b,z in enumerate(row) if z]
    assert witness and max(abs(z) for _,_,z in witness)==1
    print("omitting second-order corner gives",witness)


if __name__=="__main__":
    relative_filtration()
    prefix_faces()
    bound=max(test_contraction(seed,strict) for seed in range(80)
              for strict in (False, True))
    print("160 triangular contractions over Z; max entry",bound)
    corner()
