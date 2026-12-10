#!/usr/bin/env python3
"""Exact recentering certificates for seven-stage saturation on two slices.

Python 3 and SymPy. Run beside verify_e12_saturation.py, or pass that file
as the sole argument. This does not compute the complete kernel K3.

The written proof establishes an intrinsic coefficient-valuation induction,
the exact transcendence degrees of all images A_n for n=0,...,7, and
A7[a4^-1] = R[a4^-1], A7[J12^-1] = R[J12^-1]. It does not assert A7=R.
"""
from pathlib import Path
from math import comb
import contextlib,io,runpy,sys
import sympy as sp

baseline=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('verify_e12_saturation.py')
with contextlib.redirect_stdout(io.StringIO()):
    old=runpy.run_path(str(baseline))
aa,bb=old['aa'],old['bb']
coeff=aa+bb
F,G=old['F'],old['G']  # G[0]=G0, G[j]=widehat G_j for 1<=j<=5.
a,b,c,d,E=aa[4],aa[3],bb[6],bb[5],bb[4]
J,I=G[5],G[4]
U=-42*E+31*c*d-9*c**3
source_weights=old['weights']

def deriv(q):
    return sp.expand(sum((i+1)*aa[i+1]*sp.diff(q,aa[i]) for i in range(4))
                     +sum((j+1)*(bb[j+1] if j<6 else 1)*sp.diff(q,bb[j]) for j in range(7)))

def homogeneous(q,expected):
    if q==0:return
    assert all(sum(e*w for e,w in zip(mon,source_weights))==expected
               for mon,v in sp.Poly(q,*coeff,domain=sp.QQ).terms())

budgets={aa[i]:4-i for i in range(5)}
budgets.update({bb[0]:7})
budgets.update({bb[j]:6-j for j in range(1,7)})
for q in old['initial'].values():
    for mon,v in sp.Poly(q,*coeff,domain=sp.QQ).terms():
        for i,e in enumerate(mon):
            if e:
                exponent=budgets[coeff[i]]
                assert v.q%7 and v.p%(7**exponent)==0
counts=[sum(e<=n for e in budgets.values()) for n in range(8)]
assert counts==[2,4,6,8,10,11,11,12]
assert [counts[0]]+[m-1 for m in counts[1:]]==[2,3,5,7,9,10,10,11]

assert sp.expand(J-(7*d-3*c*c))==0
assert sp.expand(I-(49*E-35*c*d+10*c**3))==0
assert sp.expand(c*J-7*U-6*I)==0
charts={}
for name,ell,w,expected_Q,ell_weight in [('a4',4*a,b,-F[3],4),('J12',J,U,6*I,12)]:
    Q=sp.expand(ell*c-7*w)
    assert sp.expand(Q-expected_Q)==0
    assert deriv(ell)==0 and sp.expand(deriv(w)-ell)==0
    phi=[sp.expand(sum(comb(k,i)*aa[k]*(-w)**(k-i)*ell**(4-k) for k in range(i,5))) for i in range(5)]
    theta=[sp.expand(sum(comb(k,j)*(bb[k] if k<7 else 1)*(-w)**(k-j)*ell**(7-k)
                         for k in range(j,8))) for j in range(8)]
    for i in range(5):
        rhs=sum(comb(k,i)*F[k]*ell**(4-k)*Q**(k-i) for k in range(i,5))
        assert sp.expand(7**(4-i)*phi[i]-rhs)==0
        assert deriv(phi[i])==0
        homogeneous(phi[i],(4-i)*ell_weight+28-6*i)
    for j in range(1,6):
        assert comb(7,j)%7==0
        rhs=sum(comb(k,j)*G[k]*ell**(7-k)*Q**(k-j) for k in range(j,6))
        rhs+=comb(7,j)//7*Q**(7-j)
        assert sp.expand(7**(6-j)*theta[j]-rhs)==0
    rhs0=ell**7*G[0]+7*sum(G[k]*ell**(7-k)*Q**k for k in range(1,6))+Q**7
    assert sp.expand(7**7*theta[0]-rhs0)==0
    assert sp.expand(theta[6]-Q)==0
    assert theta[7]==1
    for j in range(8):
        assert deriv(theta[j])==0
        homogeneous(theta[j],(7-j)*ell_weight+42-6*j)
    assert sp.expand(sp.diff(theta[0],bb[0])-ell**7)==0
    charts[name]=(phi,theta)

phi,theta=charts['a4']
assert phi[3]==0 and phi[4]==a
for i in (0,1,2):
    assert sp.expand(sp.diff(phi[i],aa[i])-(4*a)**(4-i))==0
    assert not (set(aa[:i]) & phi[i].free_symbols)
for j in range(7):
    assert sp.expand(sp.diff(theta[j],bb[j])-(4*a)**(7-j))==0
    assert not (set(bb[:j]) & theta[j].free_symbols)

if __name__=='__main__':
    print('PASS: all initial generators satisfy the intrinsic coefficient-valuation budgets.')
    print('PASS: both slice pairs satisfy ell*c-7*w in A0 and D(w)=ell.')
    print('PASS: all exact recentering identities in the a4 and J12 charts.')
    print('PASS: all cleared coefficients are integral invariant homogeneous polynomials.')
    print('PASS: the new fourth-stage coefficients detect a0 and b2 independently.')
    print('PASS: the fifth-stage coefficient detects b1; the seventh detects b0.')
    print('Written slice argument: image transcendence degrees are 2,3,5,7,9,10,10,11.')
    print('Written filtration argument: A_n != R for every n<=6.')
    print('Written localization argument: A7[a4^-1]=R[a4^-1] and A7[J12^-1]=R[J12^-1].')
    print('The complete K3 and global equality A7=R are not asserted.')
