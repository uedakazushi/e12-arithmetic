#!/usr/bin/env python3
"""Exact certificates for the relative transfer algebra in f-degrees <= 6.

The manuscript proves evaluation identifies the degree-three through six
transfer components with ker(D_f) in characteristic seven. This script checks
integer lifts U58/V76, complete small differential kernels, their algebra
products, fifteen minimal generators, and all relations of f-degree <= 6.
It does not calculate the transfer algebra in higher f-degree or a presentation
of the full integral automorphic ring. Python 3 and SymPy suffice.
"""
from collections import defaultdict
from itertools import product
from math import comb
from functools import lru_cache
import sympy as sp

PRIME=7
a=sp.symbols('a0:5');b=sp.symbols('b0:7')
D=lambda p:sp.expand(sum((i+1)*a[i+1]*sp.diff(p,a[i]) for i in range(4)))
Fminus=lambda p:sp.expand(sum((5-i)*a[i-1]*sp.diff(p,a[i]) for i in range(1,5)))
K=3*a[3]**2-8*a[4]*a[2]
I=12*a[0]*a[4]-3*a[1]*a[3]+a[2]**2
Omega=a[3]**3-4*a[4]*a[3]*a[2]+8*a[4]**2*a[1]
J=72*a[0]*a[2]*a[4]+9*a[1]*a[2]*a[3]-27*a[0]*a[3]**2-27*a[1]**2*a[4]-2*a[2]**3
C=[a[4]*Omega]
for j in range(1,11):C.append(sp.expand(Fminus(C[-1])/j))
H=sp.Poly(sum(a[i]*sp.Symbol('x')**i for i in range(5))**4,sp.Symbol('x'))
H=[H.nth(16-j) for j in range(17)]
G=[1]+[b[7-i] for i in range(1,8)]
A16=sp.expand(sum(c*G[i]*H[7-i] for i,c in enumerate((21,-30,55,-132,429,-2002,15015,-240240)))/4)
A10=sp.expand(sum(c*G[i]*C[4-i] for i,c in enumerate((15,-15,20,-36,90)))/3)
U=sp.expand((A10-A16)/7)
V=sp.expand(sum(c*G[i]*C[7-i] for i,c in enumerate((21,-12,10,-12,21,-56,252,-2520)))/42)

def poly(p):return {e:int(c)%7 for e,c in sp.Poly(p,*a).terms() if int(c)%7}
def add(p,q,scale=1):
    r=p.copy()
    for e,c in q.items():
        x=(r.get(e,0)+scale*c)%7
        if x:r[e]=x
        else:r.pop(e,None)
    return r

def mul(p,q):
    r={}
    for e,c in p.items():
        for f,d in q.items():
            ef=tuple(x+y for x,y in zip(e,f));r[ef]=(r.get(ef,0)+c*d)%7
    return {e:c for e,c in r.items() if c}

def insert(basis,p):
    p=p.copy()
    while p:
        e=min(p)
        if e not in basis:
            z=pow(p[e],-1,7);basis[e]={f:c*z%7 for f,c in p.items()};return True
        p=add(p,basis[e],-p[e])
    return False

def null_relations(columns):
    echelon={};relations=[]
    for j,p in enumerate(columns):
        p=p.copy();r={j:1}
        while p:
            e=min(p)
            if e not in echelon:
                z=pow(p[e],-1,7)
                echelon[e]=({f:c*z%7 for f,c in p.items()},{i:c*z%7 for i,c in r.items()});break
            old,rel=echelon[e];z=p[e];p=add(p,old,-z);r=add(r,rel,-z)
        if not p:relations.append(r)
    return relations

@lru_cache(None)
def compositions(m,k=5):
    if k==1:return [(m,)]
    return [(i,)+v for i in range(m+1) for v in compositions(m-i,k-1)]

def deriv_mod(e):
    out={}
    for i in range(4):
        if not e[i]:continue
        f=list(e);f[i]-=1;f[i+1]+=1;f=tuple(f)
        out[f]=(out.get(f,0)+(i+1)*e[i])%7
    return {f:c for f,c in out.items() if c}

def root_degree(e):return sum((4-i)*v for i,v in enumerate(e))

def symmetric_kernel(m):
    rows=defaultdict(list)
    for e in compositions(m):rows[root_degree(e)].append(e)
    out={}
    for d,mons in sorted(rows.items()):
        rels=null_relations([deriv_mod(e) for e in mons])
        if rels:out[d]=[{mons[j]:c for j,c in r.items()} for r in rels]
    return out

KERNEL={m:symmetric_kernel(m) for m in range(7)}
PREFERRED=[(1,0,'a',poly(a[4])),(2,2,'k',poly(K)),(2,4,'i',poly(I)),(3,3,'o',poly(Omega)),(3,6,'j',poly(J)),(4,7,'u',poly(U.subs(dict.fromkeys(b,0)))),(4,10,'v',poly(V.subs(dict.fromkeys(b,0))))]

def expr(p,names=a):
    result=0
    for e,c in p.items():result+=((c+3)%7-3)*sp.prod(t**x for t,x in zip(names,e))
    return sp.expand(result)

def generator_monomials(gens,m,d=None):
    def go(j,left,root):
        if j==len(gens):
            if left==0 and (d is None or root==d):yield ()
            return
        fm,fd,_,_=gens[j]
        for e in range(left//fm+1):
            nr=root+e*fd
            if d is not None and nr>d:break
            for tail in go(j+1,left-e*fm,nr):yield (e,)+tail
    return list(go(0,m,0))

@lru_cache(None)
def power_items(items,n):
    p=dict(items);out={(0,)*5:1}
    for _ in range(n):out=mul(out,p)
    return out

def eval_mon(gens,e):
    out={(0,)*5:1}
    for gen,n in zip(gens,e):
        if n:out=mul(out,power_items(tuple(sorted(gen[3].items())),n))
    return out


EXPECTED_WEIGHTS = {
    0:{0:1}, 1:{4:1}, 2:{8:1,20:1,32:1},
    3:{12:1,24:1,30:1,36:1,48:1},
    4:{16:1,28:1,34:1,40:2,52:2,58:1,64:1,76:1},
    5:{20:1,32:1,38:1,44:2,50:1,56:2,62:2,68:2,74:1,80:2,86:1,92:1,104:1},
    6:{24:1,36:1,42:1,48:2,54:1,60:3,66:2,72:3,78:2,84:3,90:2,
       96:3,102:1,108:2,114:1,120:1,132:1},
}

def check_integer_lifts():
    variables=(*a,*b)
    for q in (A16,A10,U,V):
        assert all(c.is_Integer for _,c in sp.Poly(q,*variables).terms())
        total=D(q)+sum((i+1)*(b[i+1] if i<6 else 1)*sp.diff(q,b[i]) for i in range(7))
        assert sp.expand(total)==0
    assert len(sp.Poly(U,*variables).terms())==30
    assert len(sp.Poly(V,*variables).terms())==39
    for m,d,q in ((4,7,U),(4,10,V)):
        for e,c in sp.Poly(q,*variables).terms():
            assert sum(e[:5])==m
            assert sum((4-i)*e[i] for i in range(5))+sum((7-i)*e[5+i] for i in range(7))==d
    special_u=sp.Poly(U.subs(dict.fromkeys(b,0)),*a)
    special_v=sp.Poly(V.subs(dict.fromkeys(b,0)),*a)
    assert special_u.coeff_monomial(a[2]**3*a[3])==-3
    assert special_v.coeff_monomial(a[1]**2*a[2]**2)==-1
    # No characteristic-zero f-only representatives exist in these degrees.
    for d in (7,10):
        mons=[e for e in compositions(4) if root_degree(e)==d]
        rows=[e for e in compositions(4) if root_degree(e)==d-1]
        matrix=sp.zeros(len(rows),len(mons));index={e:i for i,e in enumerate(rows)}
        for j,e in enumerate(mons):
            for i in range(4):
                if e[i]:
                    f=list(e);f[i]-=1;f[i+1]+=1
                    matrix[index[tuple(f)],j]+=(i+1)*e[i]
        assert matrix.shape==(7,7) and matrix.det()==-20160
    print('PASS: integer invariance, division by seven, nonzero evaluation, and f-only obstruction.')

def main():
    check_integer_lifts()
    assert sum(sum(map(len,rows.values())) for rows in KERNEL.values())==68
    for m in range(7):
        assert {4*m+6*d:len(ps) for d,ps in KERNEL[m].items()}==EXPECTED_WEIGHTS[m]
    gens=[]
    for m in range(1,7):
        print('KERNEL',m,{4*m+6*d:len(ps) for d,ps in KERNEL[m].items()},flush=True)
        for d,ps in KERNEL[m].items():
            bas={}
            for e in generator_monomials(gens,m,d):insert(bas,eval_mon(gens,e))
            prefs=[x for x in PREFERRED if x[:2]==(m,d)]
            for fm,fd,n,p in prefs:
                assert not poly(D(expr(p)))
                assert insert(bas,p);gens.append((fm,fd,n,p))
                print('GEN',n,m,d,4*m+6*d,expr(p),flush=True)
            for p in ps:
                if insert(bas,p):
                    n='x'+str(4*m+6*d)
                    assert all(x[2]!=n for x in gens)
                    gens.append((m,d,n,p));print('GEN',n,m,d,4*m+6*d,expr(p),flush=True)
            assert len(bas)==len(ps)
    assert [sum(g[0]==m for g in gens) for m in range(1,7)]==[1,2,2,2,4,4]
    assert [(g[0],4*g[0]+6*g[1]) for g in gens]==[
        (1,4),(2,20),(2,32),(3,30),(3,48),(4,58),(4,76),
        (5,74),(5,86),(5,92),(5,104),(6,102),(6,114),(6,120),(6,132)]
    print('PASS: all kernel bases and fifteen minimal algebra generators through f-degree six.')
    # All relations through f-degree six, then quotient out products of earlier relations.
    relations=[]
    symbols=sp.symbols(' '.join(g[2] for g in gens))
    for m in range(1,7):
        bydegree=defaultdict(list)
        for e in generator_monomials(gens,m):bydegree[sum(x*g[1] for x,g in zip(e,gens))].append(e)
        for d,mons in sorted(bydegree.items()):
            rels=null_relations([eval_mon(gens,e) for e in mons])
            if not rels:continue
            inherited={}
            for fm,fd,r in relations:
                for e in generator_monomials(gens,m-fm,d-fd):
                    insert(inherited,{tuple(x+y for x,y in zip(e,f)):c for f,c in r.items()})
            for rel in rels:
                r={mons[j]:c for j,c in rel.items()}
                if insert(inherited,r):
                    relations.append((m,d,r))
                    print('REL',m,d,4*m+6*d,expr(r,symbols),flush=True)
    assert [(m,d) for m,d,r in relations]==[(6,6),(6,9),(6,12)]
    names=dict(zip((g[2] for g in gens),symbols))
    expected=[names['a']**3*names['j']-names['a']**2*names['i']*names['k']-names['k']**3-names['o']**2,
              names['a']*names['x74']-names['j']*names['o']+names['k']*names['u'],
              names['a']*names['x92']+names['i']**3-2*names['j']**2-3*names['k']*names['v']]
    for (_,_,r),q in zip(relations,expected):
        assert sp.expand(expr(r,symbols)-q)==0
    print('PASS: exactly three minimal relations in f-degree <= 6; all occur in f-degree 6.')
    extra=[(fm,4*fm+6*fd) for fm,fd,_,_ in gens if fm>0 and 4*fm+6*fd>84]
    assert extra==[(5,86),(5,92),(5,104),(6,102),(6,114),(6,120),(6,132)]
    assert 116+46-21+2+6+len(extra)==156
    print('PASS: seven new mixed indecomposables outside the old windows; total bounds 156 / 157.')
    print('Higher f-degrees are truncated; the integral lift existence for X is the evaluation theorem.')
    return gens,relations

if __name__=='__main__':main()
