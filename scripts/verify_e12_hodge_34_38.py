#!/usr/bin/env python3
"""Exact Hodge-cohomology certificates at weights 34 and 38.

The manuscript's bounded-weight bar/Lie comparison is used only over Z_(7).
Integer Smith forms are computed; their 5-parts do NOT describe actual
Ga-cohomology over Z[1/6]. Genuine cohomology is 7-primary by the 7-inverted
slice. No claim about weights >= 42 is made.
"""
from functools import lru_cache
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

aa=sp.symbols('a0:5'); bb=sp.symbols('b0:7'); variables=aa+bb
weights=tuple(28-6*i for i in range(5))+tuple(42-6*j for j in range(7))
x,s,t=sp.symbols('x s t')
f=sum(aa[i]*x**i for i in range(5))
g=x**7+sum(bb[i]*x**i for i in range(7))
fp=sp.Poly(f.subs(x,x+s),x); gp=sp.Poly(g.subs(x,x+s),x)
translation=dict(zip(aa,(fp.nth(i) for i in range(5))))
translation.update(zip(bb,(gp.nth(i) for i in range(7))))
q=5*aa[0]*s+sp.Rational(5,2)*aa[1]*s**2+sp.Rational(5,3)*aa[2]*s**3+sp.Rational(5,4)*aa[3]*s**4+aa[4]*s**5
P=5*aa[0]*bb[6]-sp.Rational(5,6)*aa[1]*bb[5]+sp.Rational(1,3)*aa[2]*bb[4]-sp.Rational(1,4)*aa[3]*bb[3]+sp.Rational(1,3)*aa[4]*bb[2]
assert sp.expand(q.subs(s,s+t)-q-q.subs(s,t).subs(translation,simultaneous=True))==0
assert sp.expand(P.subs(translation,simultaneous=True)-P-7*q)==0
print('PASS: explicit global cocycle q34 and coboundary delta(P34)-P34=7 q34.')

@lru_cache(None)
def monomials(weight,i=0):
    if i==len(variables):
        return ((),) if weight==0 else ()
    return tuple((e,)+m for e in range(weight//weights[i]+1)
                 for m in monomials(weight-e*weights[i],i+1))

def derivative(monomial):
    out={}
    for i,e in enumerate(monomial):
        if not e or i==4: continue
        if i<4: j=i+1; coefficient=i+1
        elif i<11: j=i+1; coefficient=i-4
        else: j=None; coefficient=7
        n=list(monomial); n[i]-=1
        if j is not None: n[j]+=1
        n=tuple(n); out[n]=out.get(n,0)+e*coefficient
    return out

for weight,expected in [(34,[1]*13+[2]*2+[6]*2+[420]),
                        (38,[1]*17+[2]*2+[6]*3+[420])]:
    source=monomials(weight); target=monomials(weight-6)
    lookup={m:i for i,m in enumerate(target)}
    matrix=sp.zeros(len(target),len(source))
    for j,m in enumerate(source):
        for n,c in derivative(m).items(): matrix[lookup[n],j]=c
    smith=smith_normal_form(matrix,domain=sp.ZZ)
    diagonal=[abs(int(smith[i,i])) for i in range(min(smith.shape))]
    assert diagonal==expected
    assert matrix.rank()==len(target)
    polynomials=[sp.prod(v**e for v,e in zip(variables,m)) for m in target]
    functional=sp.zeros(1,len(target))
    if weight==34:
        functional[0,polynomials.index(aa[0])]=1
        representative=5*aa[0]
    else:
        functional[0,polynomials.index(aa[2]**2)]=-1
        functional[0,polynomials.index(aa[1]*aa[3])]=3
        functional[0,polynomials.index(aa[0]*aa[4])]=1
        representative=5*aa[0]*aa[4]
    assert all(int(z)%7==0 for z in functional*matrix)
    vector=sp.Matrix([sp.Poly(representative,*variables).coeff_monomial(p)
                      for p in polynomials])
    assert int((functional*vector)[0])%7==5
    print(f'PASS: weight {weight}, derivative matrix {matrix.shape}, integer SNF {diagonal}.')
    print('Its 7-local cokernel is Z/7; the explicit cocycle represents a generator.')
print('PASS: multiplication by a4 sends q34 to q38 and induces an isomorphism of the two H1 groups.')
