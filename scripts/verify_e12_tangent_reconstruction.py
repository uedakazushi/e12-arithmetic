#!/usr/bin/env python3
"""Finite checks for the tangent reconstruction proof (not a proof of the MF/derived arguments)."""
import sympy as s
from itertools import product
x,y,z,t=s.symbols('x y z t')
f=z**2-y**3-x**7
mons=[x**j*y*z for j in range(2)]+[x**j*y**2 for j in range(3)]+[x**j*z for j in range(4)]+[x**j*y for j in range(5)]+[x**j for j in range(7)]
for p in [None,2,3,5,7,11]:
    G=s.groebner([f,s.diff(f,x),s.diff(f,y),s.diff(f,z)],x,y,z,**({'modulus':p} if p else {'domain':s.QQ}))
    nz=[G.reduce(m)[1] for m in mons if G.reduce(m)[1]!=0]
    assert len(nz)=={2:17,3:14,7:12}.get(p,11) and len(set(nz))==len(nz)
    assert all(len(s.Poly(m,x,y,z).terms())==1 for m in nz)
    print(p, len(nz), G)
assert len({(6*a+14*b+21*c)%42 for a,b,c in product(range(7),range(3),range(2))})==42
for n in (2,3,7):
    for i in range(1,n):
        for sig in (-1,1):
            a=s.Matrix([[t**i,1],[0,-sig*t**(n-i-1)]])
            b=s.Matrix([[sig*t**(n-i),t],[0,-t**(i+1)]])
            assert a*b==b*a==sig*t**n*s.eye(2)
            L=s.Matrix([[1,0],[sig*t**(n-i-1),1]])
            R=s.Matrix([[0,1],[1,0]])*s.Matrix([[1,-t**i],[0,1]])
            assert s.simplify(L*a*R)==s.diag(1,sig*t**(n-1))
            assert s.simplify(R.inv()*b*L.inv())==s.diag(sig*t**n,t)
print('PASS: CRT, all 18 signed one-variable cones, all exceptional characteristic tangent monomial tests.')
