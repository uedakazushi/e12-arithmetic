#!/usr/bin/env python3
"""Exact certificates for the all-root, low-f-degree defect.

Checks the f-degree-two splitting and full coaction windows for f-degrees
3, 4, 5.  The accompanying Tate/Koszul proof supplies the all-weight bound;
finite computation alone does not.  An independent integral tilting proof now
proves vanishing for all m=3,...,6; see verify_e12_tilting.py for its character
identities.  Default max-f=5 takes several minutes;
--max-f=4 omits the f-degree-five verification.  --linear-only checks the
polarization, splitting, and representative certificates without the coaction
windows.  No claim for f>=7 is made.
"""
import sympy as s
x,y,X,Y=s.symbols('x y X Y')
v=[x**(4-i)*y**i for i in range(5)]
e6=[x**(6-i)*y**i for i in range(7)]
source=[(i,j) for i in range(5) for j in range(i,5)]
target=[x**(6-i)*y**i*X**(2-j)*Y**j for i in range(7) for j in range(3)]
def phi(f,g):
    return s.expand(s.diff(f,x)*s.diff(g,x)*X**2+(s.diff(f,x)*s.diff(g,y)+s.diff(f,y)*s.diff(g,x))*X*Y+s.diff(f,y)*s.diff(g,y)*Y**2)
def psi(p):
    return s.expand((s.diff(p,x,Y)-s.diff(p,y,X)).subs({X:x,Y:y},simultaneous=True))
def iota(f):
    return s.expand(-y*s.diff(f,x)*X**2+(x*s.diff(f,x)-y*s.diff(f,y))*X*Y+x*s.diff(f,y)*Y**2)
mat=s.Matrix([[s.Poly(phi(v[i],v[j]),x,y,X,Y).coeff_monomial(t) for i,j in source] for t in target])
assert all(psi(phi(v[i],v[j]))==0 for i,j in source)
assert all(s.expand(psi(iota(f))-48*f)==0 for f in e6)
assert s.expand(phi(v[0],v[4])-4*phi(v[1],v[3])+3*phi(v[2],v[2]))==0
# A modular elimination gives a unit minor, independently of rational rank.
a=[[int(mat[i,j])%7 for j in range(mat.cols)] for i in range(mat.rows)]
rowids=list(range(mat.rows));pivrows=[];pivcols=[];r=0
for c in range(mat.cols):
    p=next((i for i in range(r,len(a)) if a[i][c]),None)
    if p is None:continue
    a[r],a[p]=a[p],a[r];rowids[r],rowids[p]=rowids[p],rowids[r]
    z=pow(a[r][c],-1,7);a[r]=[z*b%7 for b in a[r]]
    for i in range(r+1,len(a)):
        z=a[i][c]
        if z:a[i]=[(u-z*v)%7 for u,v in zip(a[i],a[r])]
    pivrows.append(rowids[r]);pivcols.append(c);r+=1
assert r==14 and mat.rank()==14
minor=mat.extract(pivrows,pivcols).det();assert int(minor)%7
assert s.Rational(1)+(-4)*s.Rational(-1,4)+3*s.Rational(1,6)==s.Rational(5,2)
print('PASS: polarization has kernel rank one; unit minor =',minor)
print('PASS: psi(phi)=0 and psi(iota)=48 id; invariant splitting scalar=5/2')

# Affine representatives 1,t,t^2 in E6 tensor E2, homogenized.
T=x**6*X*Y-x**5*y*X**2
T2=x**6*Y**2-2*x**5*y*X*Y+x**4*y**2*X**2
assert psi(x**6*X**2)==0 and s.expand(psi(T)-8*x**6)==0 and psi(T2)==0
assert phi(v[0],v[0])==16*x**6*X**2
assert s.expand(48*(phi(v[1],v[1])-phi(v[0],v[2]))-48*T2)==0
print('PASS: low-f transfer classes a4^2 and K20')

z=s.symbols('z0:5');t=s.symbols('t')
I=12*z[0]*z[4]-3*z[1]*z[3]+z[2]**2
tr={z[i]:sum(s.binomial(j,i)*z[j]*t**(j-i) for j in range(i,5)) for i in range(5)}
assert s.expand(I.subs(tr,simultaneous=True)-I)==0
q1=sum(pow(i+1,-1,7)*z[i] for i in range(5));q2=z[4]*q1
def ell(p):
    p=s.Poly(p,*z)
    return int(-p.coeff_monomial(z[2]**2)+3*p.coeff_monomial(z[1]*z[3])+p.coeff_monomial(z[0]*z[4]))%7
assert ell(I)==2 and ell(q2)==1
print('PASS: quartic invariant and coefficient I[c]=2[a4 H34]')


from functools import lru_cache
import sys,time
import explore_e12_modular_dimensions as b
fids={0,2,4,6,8}
@lru_cache(None)
def mons(w,m,i=0):
    if w<0 or m<0:return ()
    if i==12:return ((),) if w==0 and m==0 else ()
    return tuple((e,)+tail for e in range(w//b.weights[i]+1) for tail in mons(w-e*b.weights[i],m-e*(i in fids),i+1))
@lru_cache(None)
def count(w,m,i=0):
    ws=(4,10,12,16,18,22,24,28,30,36,42)
    fs=(1,1,0,1,0,1,0,1,0,0,0)
    if w<0 or m<0:return 0
    if i==len(ws):return int(w==0 and m==0)
    return sum(count(w-e*ws[i],m-e*fs[i],i+1) for e in range(w//ws[i]+1))
def run(m,lo=0):
    bound=40*m-36
    assert 3<=m<=6 and bound<294
    for w in range(max(4*m,lo),bound+1):
        if (w-4*m)%6:continue
        src=mons(w,m)
        cols=({k:c for k,c in b.coact(mon).items() if k[0] in (1,7)} for mon in src)
        t=time.monotonic(); dimc=len(src)-b.rank(cols); dima=count(w,m)
        if w>140:print('f-degree',m,'weight',w,'columns',len(src),'defect',dimc-dima,flush=True)
        assert dimc==dima,(m,w,dimc,dima)
    print('PASS all weights in proved bound, f-degree',m,flush=True)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-f',type=int,choices=(3,4,5),default=5)
    parser.add_argument('--linear-only',action='store_true')
    args=parser.parse_args()
    for m in (() if args.linear_only else range(3,args.max_f+1)):
        run(m)
        b.coact.cache_clear(); mons.cache_clear(); count.cache_clear()
