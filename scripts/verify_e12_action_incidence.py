#!/usr/bin/env python3
"""Integral identities in the paired normal form. No geometric counts simulated."""
from collections import Counter
from fractions import Fraction
from random import Random


class Chain(Counter):
    def __add__(self, other):
        out = Chain(self)
        out.update(other)
        return Chain({w:c for w,c in out.items() if c})

    def __neg__(self):
        return Chain({w:-c for w,c in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        out = Chain()
        for w,c in self.items():
            for v,e in other.items():
                out[w+v] += c*e
        return out + Chain()


delta, deg = {}, {}


def gen(name, parity=0, boundary=None):
    assert name not in delta
    delta[name] = boundary or Chain()
    deg[name] = parity
    return Chain({(name,):1})


def d(expr):
    out = Chain()
    for word, coeff in expr.items():
        for j,letter in enumerate(word):
            out = out + (Chain({word[:j]:coeff}) * delta[letter]
                    * Chain({word[j+1:]:1}))
            coeff *= (-1)**deg[letter]
    return out


X,Y,Z,M = [gen(s) for s in ('X','Y','Z','M')]
tw = gen('T(W)',1,Z-M)
direct = gen('Pdir',1,X*Y-Z)
data = []
for i in '01':
    def new(name,der):
        return gen(name+i,1,der)

    def box(name,der):
        return gen(name+i,0,der)

    x,y,n,u,v,s = [gen(name+i) for name in ('x','y','n','u','v','s')]
    kx,ky,kz,km = new('kx',X-x),new('ky',Y-y),new('kz',Z-s),new('km',M-n)
    j,r = new('j',s-n),new('r',u-n)
    l1,l2 = new('l1',v-u),new('l2',s-v)
    p,p1 = new('p',x*y-u),new('p1',X*y-v)
    w1 = box('w1',p1-p-kx*y+l1)
    w2 = box('w2',direct+kz-p1-X*ky+l2)
    L = box('L',kz-km-tw+j)
    tau = box('tau',l1+l2-j+r)
    w = w1+w2-L-tau
    assert d(w) == direct+tw-(p+r)-kx*y-X*ky+km
    data.append((w,p+r,x,y,kx,ky,km))

for name,f in delta.items():
    assert not d(f),name
    assert all((sum(deg[x] for x in w)+deg[name])%2 for w in f)
(w0,p0,x0,y0,a0,b0,c0),(w1,p1,x1,y1,a1,b1,c1) = data
a,b,c = a0-a1,b0-b1,c0-c1
R = p1-p0-a*y0-x1*b+c
rev = p1-p0-a*y1-x0*b+c
primitive = w0-w1+a1*b
assert d(primitive) == R
assert d(primitive+a*b) == rev
assert set((R-d(w0-w1)).values()) == {-1,1}
assert set((rev-R).values()) == {-1,1}
print('d^2=0 on',len(delta),'generators. Both primitives OK. Both corrections necessary.')

n = 22
G = [[0]*n for _ in range(n)]
for i in (0,2,4):
    G[i][i+1] = G[i+1][i] = 1
for i in (6,14):
    for j in range(8):
        G[i+j][i+j] = -2
    for j,k in [(j,j+1) for j in range(6)] + [(2,7)]:
        G[i+j][i+k] = G[i+k][i+j] = 1
I = [[int(i==j) for i in range(n)] for j in range(n)]
T = [list(map(Fraction,g+h)) for g,h in zip(G,I)]
for i in range(n):
    k = next(k for k in range(i,n) if T[k][i])
    T[i],T[k] = T[k],T[i]
    T[i] = [x/T[i][i] for x in T[i]]
    for k in range(n):
        if k != i:
            T[k] = [x-T[k][i]*y for x,y in zip(T[k],T[i])]
assert all(x.denominator==1 for row in T for x in row)
dual = [[int(x) for x in row[n:]] for row in T]


def mul(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]


assert mul(G,dual)==I
assert all(G[i][i]%2==0 for i in range(n))
rng = Random(6201)
for m in (2,3,4,5,8,9):
    t = rng.randrange(m)
    L = [[0]*n for _ in range(n)]
    for i in range(n):
        L[i][i] = t*(G[i][i]//2) + rng.choice([x for x in range(m) if 2*x%m==0])
        for j in range(i):
            L[i][j] = rng.randrange(m)
            L[j][i] = t*G[i][j]-L[i][j]
    A = mul(dual,L)
    assert mul(G,A)==L
    assert all((L[i][j]+L[j][i]-t*G[i][j])%m==0
               for i in range(n) for j in range(n))
print('K3 dual integral. Square-zero tests mod 2,3,4,5,8,9 OK.')
