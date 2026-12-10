"""Exact certificates for the third complete 7-saturation kernel.

The complete-kernel proof uses the normal forms and the contraction of one
hypersurface equation, recorded in papers/e12-arithmetic.tex, Section 8. No inference of kernel
completeness is made from a finite-degree search.
"""
from pathlib import Path
import contextlib,io,runpy,sys
import sympy as sp

with contextlib.redirect_stdout(io.StringIO()):
    baseline=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('verify_e12_saturation.py')
    m=runpy.run_path(str(baseline))
coeff=m['coeff']; aa=m['aa']; bb=m['bb']
def mod7(q):
    terms={}
    for mon,v in sp.Poly(sp.expand(q),*coeff,domain=sp.QQ).terms():
        value=int(v.p)*pow(int(v.q),-1,7)%7
        if value:terms[mon]=value
    return sp.Poly.from_dict(terms,coeff,modulus=7).as_expr()
a,b,c,d=aa[4],aa[3],bb[6],bb[5]; e,E=aa[2],bb[4]
stage1=m['stage1']; lift2=m['lift2']
X,Y,Z,W,H,V=m['X'],m['Y'],m['Z'],m['W'],m['H'],m['V']
K,T,N,KC,TC,NC=sp.symbols('K T N KC TC NC')
newcoords={v:stage1[v] for v in (X,H,Y,V,Z,W)}
newcoords[K]=sp.expand((3*lift2['U20']-5*newcoords[X]*newcoords[H]+2*newcoords[X]**2*newcoords[Z])/4)
newcoords[T]=sp.expand(lift2['U22']+newcoords[V]+newcoords[X]*newcoords[W])
newcoords[N]=sp.expand(lift2['U24']-newcoords[Z]**2)
newcoords[KC]=sp.expand(-(lift2['U26']-3*newcoords[X]**2*newcoords[W]+newcoords[X]*newcoords[V]+newcoords[X]*newcoords[T])/2)
newcoords[TC]=sp.expand((lift2['U28a']-3*newcoords[X]*newcoords[Z]**2+newcoords[X]*newcoords[N]-3*newcoords[Z]*newcoords[H])/3)
newcoords[NC]=sp.expand(-(lift2['U30']+newcoords[Z]*newcoords[W])/2)
avec=(X,H,K,T,N); bvec=(Y,V,KC,TC,NC)
basevec=avec+bvec+(Z,W)
h=-3*b*c+2*a*d; k=3*b*b-a*e; t=e*c+3*b*d-a*E; n=3*d*d+4*c*E
ai=(a,h,k,t,n)
imagecoords=dict(zip(basevec, ai+tuple(c*x for x in ai)+(c*c,c**3)))
for q in newcoords.values():
    for v in sp.Poly(q,*coeff,domain=sp.QQ).coeffs():
        den=int(v.q)
        while den%2==0: den//=2
        while den%3==0: den//=3
        assert den==1
for v,q in newcoords.items():assert mod7(q-imagecoords[v])==0

expressions={
 'U28b':3*X*Z**2-3*X*N+3*Z*H-3*TC,
 'U36a':-3*Z**3+3*Z*N,
 'U42':-3*W*N,
 'U32':3*X**2*Z**2+2*X*Z*H-X*TC-2*Z*K-H**2,
 'U44':-X*Z**2*H+X*H*N+Z*H**2+2*H*TC,
 'U34':3*X*Z*W-3*X*NC+2*W*H+Z*T,
 'U40':3*X*Z**3-3*X*Z*N-Z**2*H+W*T,
 'U36b':-3*Z**3-Z*N,
}
toric={}
for i in range(5):
    for j in range(i,5):toric[f'BB{i}{j}']=bvec[i]*bvec[j]-avec[i]*avec[j]*Z
    for j in range(i+1,5):toric[f'AB{i}{j}']=avec[i]*bvec[j]-avec[j]*bvec[i]
    toric[f'BZ{i}']=bvec[i]*Z-avec[i]*W
    toric[f'BW{i}']=bvec[i]*W-avec[i]*Z**2
toric['WW']=W**2-Z**3
F=H**2+X**2*N-3*K*Z-3*T*Y
Fc=H*V+X*N*Y-3*K*W-3*X*T*Z
assert len(toric)==36
assert mod7(F.xreplace(newcoords))==0
assert mod7(Fc.xreplace(newcoords))==0

def divide(q):
    q=sp.expand(q)
    for v in sp.Poly(q,*coeff,domain=sp.QQ).coeffs():
        assert v.q%7 and v.p%7==0
    return sp.expand(q/7)

newlifts={name:divide(lift2[name]-expr.xreplace(newcoords)) for name,expr in expressions.items()}
newlifts.update({name:divide(expr.xreplace(newcoords)) for name,expr in toric.items()})
newlifts['F']=divide(F.xreplace(newcoords))
newlifts['Fc']=divide(Fc.xreplace(newcoords))
assert len(newlifts)==46
allowed={aa[1],aa[2],aa[3],aa[4],bb[3],bb[4],bb[5],bb[6]}
for q in newlifts.values():assert mod7(q).free_symbols <= allowed
quartic=sp.expand(b**3-4*a*b*e+8*a*a*aa[1])
gamma=sp.expand(c*c*bb[3]-3*c*d*E+2*d**3)
Omega=sp.expand(-newlifts['AB02']-newcoords[Y]*newcoords[K])
Gamma=sp.expand(newlifts['U36a']-2*newcoords[Z]*newcoords[N]-newcoords[Z]**3)
assert mod7(Omega-quartic)==0
assert mod7(Gamma-gamma)==0
known={'BB00':m['lift1']['T20'],'BB01':lift2['U32'],'BB11':lift2['U44'],
       'AB01':lift2['U26'],'BZ0':m['lift1']['T22'],'BW0':m['lift1']['T28'],
       'BZ1':lift2['U34'],'BW1':lift2['U40'],'WW':m['lift1']['T36']}
for name,q in known.items():assert sp.expand(newlifts[name]-q)==0
assert len(newcoords)+len(newlifts)-len(known)==49

# This uniform 49-divisibility proves the eight-coefficient upper bound.
low_indices=[coeff.index(v) for v in (aa[0],bb[0],bb[1],bb[2])]
for q in list(newcoords.values())+[lift2[name] for name in expressions]:
    for mon,v in sp.Poly(q,*coeff,domain=sp.QQ).terms():
        if any(mon[i] for i in low_indices):assert v.p%49==0 and v.q%7

# Independent elimination of the monomial map, not a low-degree search.
parameters=sp.symbols('p0:5'); pc=sp.Symbol('pc')
assert m['check_toric_kernel'](basevec,
        parameters+tuple(pc*x for x in parameters)+(pc**2,pc**3),
        parameters+(pc,),list(toric.values()))==36

if __name__=='__main__':
    print('PASS: twelve base coordinates have the claimed mod-7 images.')
    print('PASS: eight eliminated coordinates have the stated expressions.')
    print('PASS: 36 toric and two hypersurface relations vanish.')
    print('PASS: all 46 divided lifts belong to S over Z[1/6].')
    print('PASS: nine divided lifts are already in A2; 49 explicit generators suffice for A3.')
    print('PASS: the 36 monomial relations equal an independently eliminated map kernel.')
    print('PASS: a0, b0, b1, b2 occur in A2 coordinates only with coefficients divisible by 49.')
    print('PASS: all A3 reductions involve only eight top coefficients.')
    print('PASS: Omega30 and Gamma36 reduce to the two stated independent cubic invariants.')
    print('The written normal-form and contraction arguments prove the complete kernel K2.')
    print('The written inverse-coordinate argument proves transcendence degree 7 and A3 != R.')
    print('The complete next kernel K3 is not computed.')
