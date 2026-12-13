#!/usr/bin/env python3
"""Compare two generators of the Higgs obstruction at 3 and check jet valuations.
Run with python -B next to verify_e12_higgs_shuffle.py. No extra packages.
"""
from itertools import combinations, combinations_with_replacement
from collections import Counter
from verify_e12_higgs_shuffle import E, F, pieces, column, differential, divide, eliminate


def parity(lst):
    return (-1)**sum(x>y for x,y in combinations(lst,2))


def phi(coordinate):
    # Orthogonal directions v_i = w_{2i}+w_{2i+1}, q(v_i,v_i)=2.
    word, form = coordinate
    planes = tuple(x//2 for x in form)
    if len(set(planes))!=3 or word.count(F)!=1 or E in word:
        return 0
    letters = tuple(5 if i==F else i//2 for i in word)
    if sorted(letters)!=list(planes)+[5]:
        return 0
    return parity(letters)*pow(8,-1,3)%3


def phi_sum(col,current):
    return sum(phi(current[i])*v for i,v in col.items())%3


def compare():
    v=(0,)*5
    left=pieces(4,2,4)[v]
    mid=pieces(4,3,3)[v]
    idx={x:i for i,x in enumerate(mid)}
    cols=[column(differential(*x),idx) for x in left]
    pivots={}
    leftover,_=eliminate(cols,pivots)
    residual,_=eliminate(divide(leftover,2),pivots)
    assert len(residual)==34 and len(pivots)==4824
    assert all(phi_sum(w,mid)==0 for w in pivots.values())
    old=divide(residual,3)[0]
    new={idx[(tri+(F,),tri)]:1 for tri in combinations(range(10),3)}
    assert len(old)==34 and len(new)==120
    norm=phi_sum(old,mid)
    assert norm in (1,2) and phi_sum(new,mid)==1
    dz=Counter()
    vec=Counter(old)
    for i in new:
        vec[i]-=norm
        for y,c in differential(*mid[i]):
            dz[y]+=c
    assert not any(dz.values())
    for j,w in pivots.items():
        a=vec[j]%3
        for i,b in w.items():
            vec[i]-=a*b
    assert all(v%3==0 for v in vec.values())
    print("Phi(old) =",norm, "mod 3, Phi(new) = 1, saved columns =",len(pivots))
    print("Old minus Phi(old)*new reduces to zero mod 3; d(new) = 0 integrally.")


def soluble(vals,m,k):
    # Equations over F_3[pi]/pi^m with a_i=pi^vals[i] and lambda=pi^k.
    # Gaussian elimination over F_3 on coefficients of pi^h.
    pivots={}
    for triple in combinations(range(len(vals)),3):
        for h in range(m):
            b=int(sum(vals[i] for i in triple)+k==h)
            a={(tuple(j for j in triple if j!=i),h-vals[i]):1
               for i in triple if vals[i]<=h}
            while a:
                j=min(a)
                if j not in pivots:
                    c=a[j]
                    pivots[j]=({i:c*r%3 for i,r in a.items()},b*c%3)
                    break
                row,z=pivots[j]; c=a[j]
                for i,r in row.items():
                    a[i]=(a.get(i,0)-c*r)%3
                    if not a[i]:
                        del a[i]
                b=(b-c*z)%3
            if not a and b:
                return False
    return True


def jets():
    count=0
    for m in range(1,5):
        for n in (4,5,6,7):
            for vals in combinations_with_replacement(range(m+1),n):
                for k in range(m):
                    assert soluble(vals,m,k)==(n<5 or k+sum(vals[2:5])>=m), (m,n,vals,k)
                    count+=1
    print("Jet equations verified:",count)


def supports():
    # All F3-valued detection functionals of the orthogonal incidence
    # quotient on six letters, normalized by sum c=1. Solve the ten
    # unknown triples containing 5 by the pair equations first.
    tri=list(combinations(range(5),3))
    pairs=list(combinations(range(5),2))
    counts=Counter()
    for a in range(3**9):
        values=[]
        for _ in range(9):
            values.append(a%3)
            a//=3
        values.append((1-sum(values))%3)
        edge={p:-sum(values[i] for i,t in enumerate(tri) if set(p)<=set(t))%3
              for p in pairs}
        if all(sum(c for p,c in edge.items() if i in p)%3==0 for i in range(5)):
            assert (sum(edge.values())+sum(values))%3==1
            counts[sum(v!=0 for v in values+list(edge.values()))]+=1
    assert sum(counts.values())==3**5 and min(counts)==10
    print("Support sizes on six orthogonal directions:",dict(sorted(counts.items())))


if __name__=='__main__':
    compare()
    jets()
    supports()
