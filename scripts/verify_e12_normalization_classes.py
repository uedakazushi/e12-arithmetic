#!/usr/bin/env python3
"""Exact identities for the weight-34 normalization class and its thickness.

This verifies the displayed polynomial identities, not a full description of
the normalization or of coarse Proj. Nonlifting is proved by specialization
and by the universal coefficient relation in the manuscript.
"""
from math import comb
import sympy as s

x,t=s.symbols('x t')
a,c,b,d,e,E,r,v,u,w,z,k=s.symbols('a c b d e E r v u w z k')
variables=(a,c,b,d,e,E,r,v,u,w,z,k)
weights=(4,6,10,12,16,18,22,24,28,30,36,42)
f=a*x**4+b*x**3+e*x**2+r*x+u
g=x**7+c*x**6+d*x**5+E*x**4+v*x**3+w*x**2+z*x+k
df=(0,7,4*a,6*c,3*b,5*d,2*e,4*E,r,3*v,2*w,z)

def derivative(P):
    return s.expand(sum(s.diff(P,var)*dv for var,dv in zip(variables,df)))

H=u*c+r*d+e*E+b*v+a*w
assert s.Poly(f*g,x).nth(6)==H
assert all(comb(j,6)%7==0 for j in range(7,12))
assert derivative(H)==7*(u+r*c+e*d+b*E+a*v)

L40=(E*c*e+s.Rational(21,2)*E*r+a*c*w-21*a*z-s.Rational(3,4)*b*c*v
     +s.Rational(35,4)*b*w+15*c**2*u-s.Rational(5,2)*c*d*r-35*d*u-7*e*v)
L42=(8*a**2*e*E+s.Rational(21,2)*a*b**2*E+36*a**3*w-27*a**2*b*v
     -6*a**2*c*u-6*a**2*d*r+s.Rational(21,2)*a*b*c*r-7*a*b*d*e
     +s.Rational(21,2)*a*b*u-s.Rational(7,2)*a*c*e**2+14*a*e*r
     -s.Rational(21,8)*b**3*d+s.Rational(21,4)*b**2*c*e
     -s.Rational(63,4)*b**2*r-s.Rational(7,8)*b*e**2)
for P,mod,weight in [(L40,c*H,40),(L42,a*a*H,42)]:
    assert derivative(P)==0
    assert all(int(q.p)%7==0 and int(q.q)%7 for q in s.Poly(P-mod,*variables).coeffs())
    assert {sum(i*w for i,w in zip(m,weights)) for m in s.Poly(P,*variables).monoms()}=={weight}
print('PASS: H34 modular invariance and explicit integral lifts of c*H34 and a4^2*H34.')

def monomials(weight,i=0):
    if i==len(variables):
        if weight==0:yield s.Integer(1)
        return
    for n in range(weight//weights[i]+1):
        for m in monomials(weight-n*weights[i],i+1):
            yield variables[i]**n*m

def coeff(P,m):return s.Poly(P,*variables).coeff_monomial(m)
def obstruction(P):
    return 7*coeff(P,a*c*c*r)+3*coeff(P,a*d*r)+4*coeff(P,c*b*r)-3*coeff(P,c*e*e)

for m in monomials(38):
    Dm=derivative(m)
    assert 14*obstruction(m)==7*coeff(Dm,a*c*r)+4*coeff(Dm,b*r)-coeff(Dm,a*u)-6*coeff(Dm,e*e)
assert obstruction(a*H)==3
print('PASS: universal integral coefficient obstruction to lifting a4*H34 in weight 38.')
