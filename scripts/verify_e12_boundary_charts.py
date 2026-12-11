#!/usr/bin/env python3
"""Exact identities for the three simultaneous boundary-resolution charts."""
import sympy as sp

w,x,y,z,m,v,W,X,Y,Z,V=sp.symbols('w x y z m v W X Y Z V')
a=sp.symbols('a0:5'); b=sp.symbols('b0:7')
F=z**2+y**3+x**7+sum(a[i]*x**i*w**(28-6*i)*y for i in range(5))+sum(b[j]*x**j*w**(42-6*j) for j in range(7))
psi6=v+1+v**3*X+v**2*sum(a[i]*W**(4-i)*V**i for i in range(5))+v**3*sum(b[j]*W**(6-j)*V**j for j in range(7))
psi1=v+1+v**7*Z+sum(a[i]*W**(14-3*i)*v**(5-i) for i in range(5))+sum(b[j]*W**(21-3*j)*v**(7-j) for j in range(7))
psi2=v+1+v**7*Y+sum(a[i]*V*W**(9-2*i)*v**(7-i) for i in range(5))+sum(b[j]*W**(14-2*j)*v**(7-j) for j in range(7))

checks=[
 ('A6',psi6,{W:w**7/m,X:x**7/m**6,V:w*x/m},{y:m**2/v,z:m**3/v},v**3/m**6, [W,X,V]),
 ('A1',psi1,{W:w**2/m,Z:z**2/m**21,V:w*z/m**11},{x:m**3/v,y:m**7/v**2},v**7/m**21, [W,Z,V]),
 ('A2',psi2,{W:w**3/m,Y:y**3/m**14,V:w*y/m**5},{x:m**2/v,z:m**7/v**3},v**7/m**14, [W,Y,V]),
]
for name,psi,toric,sub,scale,origin in checks:
 assert sp.expand(psi.subs(toric,simultaneous=True)-scale*F.subs(sub,simultaneous=True))==0
 ev={u:0 for u in origin}; ev[v]=-1
 assert psi.subs(ev)==0
 assert sp.diff(psi,v).subs(ev)==1
 print(name,'identity and unit derivative verified')

assert sp.expand((W*X-V**7).subs(checks[0][2],simultaneous=True))==0
assert sp.expand((W*Z-V**2).subs(checks[1][2],simultaneous=True))==0
assert sp.expand((W*Y-V**3).subs(checks[2][2],simultaneous=True))==0

# On the z-chart of the blow-up of xy=z^(n+1), cancel the common square.
x1,y1,t=sp.symbols('x1 y1 t')
for n in [1,2,4,6]:
 assert sp.expand(((x*y-z**(n+1)).subs({x:t*x1,y:t*y1,z:t})/t**2)-(x1*y1-t**(n-1)))==0
print('Toric relations and A6 -> A4 -> A2 -> A0 blow-up chart identities verified.')

# The general Weierstrass equation over Z, including characteristics 2 and 3.
# These identities are polynomial identities over Z.  Smoothness of the
# resolved K3 family and the integral period comparison require the proofs.
a1 = sp.symbols('a10:12')
a2 = sp.symbols('a20:23')
a3 = sp.symbols('a30:34')
a4 = sp.symbols('a40:45')
a6 = sp.symbols('a60:67')
F_general = (z**2 - y**3 - x**7
    + sum(a1[j]*x**j*w**(7-6*j)*y*z for j in range(2))
    - sum(a2[j]*x**j*w**(14-6*j)*y**2 for j in range(3))
    + sum(a3[j]*x**j*w**(21-6*j)*z for j in range(4))
    - sum(a4[j]*x**j*w**(28-6*j)*y for j in range(5))
    - sum(a6[j]*x**j*w**(42-6*j) for j in range(7)))

general6 = (v - 1 - v**3*X
    + v*sum(a1[j]*W**(1-j)*V**j for j in range(2))
    - v*sum(a2[j]*W**(2-j)*V**j for j in range(3))
    + v**2*sum(a3[j]*W**(3-j)*V**j for j in range(4))
    - v**2*sum(a4[j]*W**(4-j)*V**j for j in range(5))
    - v**3*sum(a6[j]*W**(6-j)*V**j for j in range(7)))
general1 = (-v - 1 + v**7*Z
    + V*sum(a1[j]*W**(3-3*j)*v**(5-j) for j in range(2))
    - sum(a2[j]*W**(7-3*j)*v**(3-j) for j in range(3))
    + V*sum(a3[j]*W**(10-3*j)*v**(7-j) for j in range(4))
    - sum(a4[j]*W**(14-3*j)*v**(5-j) for j in range(5))
    - sum(a6[j]*W**(21-3*j)*v**(7-j) for j in range(7)))
general2 = (v - 1 - v**7*Y
    + V*sum(a1[j]*W**(2-2*j)*v**(4-j) for j in range(2))
    - V**2*sum(a2[j]*W**(4-2*j)*v**(7-j) for j in range(3))
    + sum(a3[j]*W**(7-2*j)*v**(4-j) for j in range(4))
    - V*sum(a4[j]*W**(9-2*j)*v**(7-j) for j in range(5))
    - sum(a6[j]*W**(14-2*j)*v**(7-j) for j in range(7)))

for data, psi, v0, derivative in zip(
        checks, [general6, general1, general2], [1, -1, 1], [1, -1, 1]):
    name, _, toric, sub, scale, origin = data
    assert sp.expand(psi.subs(toric, simultaneous=True)
                     - scale*F_general.subs(sub, simultaneous=True)) == 0
    ev = {q: 0 for q in origin}; ev[v] = v0
    assert psi.subs(ev) == 0
    assert sp.diff(psi, v).subs(ev) == derivative
    assert sp.Poly(psi, W, X, Y, Z, V, v).is_multivariate
    print(name, 'general Weierstrass chart and unit derivative verified over Z')

print('All chart checks passed; no prime has been inverted in the general identities.')
