#!/usr/bin/env python3
"""Exact bounded dimensions of the characteristic-seven normalization defect.

For weight < 294, the divided coactions D^[1] and D^[7] suffice: D^[49]
and all higher operators vanish by weight, and the divided-power identities
generate the intervening operators. Characteristic-zero ranks are obtained
from the known 11-variable polynomial ring after inverting 7. This computes
bounded dimensions only; it does not prove a full Hilbert-series formula or
normality of any Veronese ring.
"""
from functools import lru_cache
from math import comb
import sys

weights=(4,6,10,12,16,18,22,24,28,30,36,42)
names=('a','c','b','d','e','E','f1','g3','f0','g2','g1','g0')
n=len(weights)
zero=(0,)*n

@lru_cache(None)
def mons(w,i=0):
    if w<0:return ()
    if i==n:return ((),) if w==0 else ()
    return tuple((k,)+tail for k in range(w//weights[i]+1) for tail in mons(w-k*weights[i],i+1))

def unit(i):
    e=list(zero);e[i]=1;return tuple(e)

trans=[]
f={4:0,3:2,2:4,1:6,0:8}
g={6:1,5:3,4:5,3:7,2:9,1:10,0:11}
for i in range(n):
    fam=f if i in f.values() else g
    j=next(j for j,k in fam.items() if k==i)
    poly={(k-j,unit(idx)):comb(k,j)%7 for k,idx in fam.items() if k>=j and comb(k,j)%7}
    if fam is g and comb(7,j)%7:poly[(7-j,zero)]=comb(7,j)%7
    trans.append(poly)

def mul(P,Q):
    out={}
    for (i,a),c in P.items():
        for (j,b),d in Q.items():
            if i+j>7:continue
            key=(i+j,tuple(x+y for x,y in zip(a,b)))
            out[key]=(out.get(key,0)+c*d)%7
    return {k:v for k,v in out.items() if v}

@lru_cache(None)
def coact(m):
    if not any(m):return {(0,zero):1}
    i=next(i for i,v in enumerate(m) if v)
    rem=list(m);rem[i]-=1
    return mul(coact(tuple(rem)),trans[i])

def columns(w):
    for m in mons(w):
        yield {k:c for k,c in coact(m).items() if k[0] in (1,7)}

def rank(columns):
    pivots={}
    for col in columns:
        col=dict(col)
        while col:
            lead=min(col)
            if lead in pivots:
                v=col[lead]
                for j,b in pivots[lead].items():
                    val=(col.get(j,0)-v*b)%7
                    if val:col[j]=val
                    elif j in col:del col[j]
            else:
                v=pow(col[lead],-1,7)
                pivots[lead]={j:b*v%7 for j,b in col.items()}
                break
    return len(pivots)

qw=(4,10,12,16,18,22,24,28,30,36,42)
@lru_cache(None)
def qdim(w,i=0):
    if i==len(qw):return int(w==0)
    return sum(qdim(w-j*qw[i],i+1) for j in range(w//qw[i]+1))

if __name__=='__main__':
    upto=int(sys.argv[1]) if len(sys.argv)>1 else 84
    if not 0<=upto<294:raise ValueError('This implementation requires 0 <= bound < 294.')
    print('weight monomials dim_A dim_C defect',flush=True)
    for w in range(0,upto+1,2):
        N=len(mons(w));C=N-rank(columns(w));Q=qdim(w)
        assert C>=Q
        if w<=140:assert C-Q==int(w in (6,34,38))
        print(w,N,Q,C,C-Q,flush=True)
