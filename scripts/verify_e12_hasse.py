#!/usr/bin/env python3
"""Exact coefficient and change-of-variable checks for Hasse invariants at 2, 3, 7.

This checks identities; the Cech and integral non-lifting proofs are in
papers/e12-research-volume.tex. Uses SymPy; no floating point or finite sampling.
"""
import sympy as sp

w, x, y, z = sp.symbols('w x y z')
coeff = {}
A = {}
for i, top in [(1,1),(2,2),(3,3),(4,4),(6,6)]:
    for j in range(top+1):
        coeff[i,j] = sp.Symbol(f'u{i}_{j}')
    A[i] = sum(coeff[i,j]*x**j*w**(7*i-6*j) for j in range(top+1))
A[6] += x**7
assert len(coeff) == 21
F = z**2+A[1]*y*z+A[3]*z-y**3-A[2]*y**2-A[4]*y-A[6]
H2 = sp.Poly(F,w,x,y,z).coeff_monomial(w*x*y*z)
H3raw = sp.Poly(sp.expand(F**2),w,x,y,z).coeff_monomial(w**2*x**2*y**2*z**2)
u = coeff[1,1]
v = coeff[2,2]
assert sp.expand(H2-u) == 0
assert sp.expand(H3raw-(u**2-2*v)) == 0

r, s0, s1, q0, q1, q2 = sp.symbols('r s0 s1 q0 q1 q2')
rho = q0+q1*x+q2*x**2
sigma = s0+s1*x
A1 = A[1].subs(w,1)
A2 = A[2].subs(w,1)
A1t = A1.subs(x,x+r)
A2t = A2.subs(x,x+r)
A1new = sp.expand(A1t+2*sigma)
A2new = sp.expand(A2t+3*rho-A1t*sigma-sigma**2)
b2 = A1**2+4*A2
b2new = sp.expand(A1new**2+4*A2new)
assert sp.expand(b2new-(b2.subs(x,x+r)+12*rho)) == 0
assert sp.expand(A1new.coeff(x,1)-(u+2*s1)) == 0
assert sp.expand(b2new.coeff(x,2)-(u**2+4*v+12*q2)) == 0

# Exact raw reduction identities; no probabilistic evaluations.
assert sp.Poly(sp.expand(H3raw-(u**2+4*v)), *coeff.values()).is_zero is False
assert all(int(c)%3==0 for c in sp.Poly(sp.expand(H3raw-(u**2+4*v)), *coeff.values()).coeffs())
print('H2 = u1_1 (mod 2), H3 = u1_1^2 + u2_2 (mod 3).')
print('A1_new = A1(x+r) + 2 sigma; b2_new = b2(x+r) + 12 rho: exact identities verified.')

def coefficient_of_power(poly, power, target):
    """Multiply with exact exponent truncation, independent of the closed formula."""
    terms = sp.Poly(poly, w, x, y, z).terms()
    states = {(0, 0, 0, 0): sp.Integer(1)}
    for _ in range(power):
        nxt = {}
        for exponents, value in states.items():
            for monomial, coeff_value in terms:
                new_exp = tuple(a+b for a, b in zip(exponents, monomial))
                if all(a <= b for a, b in zip(new_exp, target)):
                    nxt[new_exp] = nxt.get(new_exp, 0) + value*coeff_value
        states = {m: sp.expand(value) for m, value in nxt.items()}
    return sp.expand(states.get(target, 0))

aa = sp.symbols('a0:5')
bb = sp.symbols('b0:7')
f = sum(aa[i]*x**i*w**(28-6*i) for i in range(5))
g = x**7 + sum(bb[j]*x**j*w**(42-6*j) for j in range(7))
Fplus = z**2 + y**3 + f*y + g
H7raw = coefficient_of_power(Fplus, 6, (6, 6, 6, 6))
assert sp.expand(H7raw-60*bb[6]) == 0
assert 60 % 7 == 4
print('H7 = 4 b6 (mod 7), sign convention F = z^2 + y^3 + f y + g.')

# A wild translation stabilizer away from the vertex of the affine cone.
t = sp.Symbol('t')
g_wild = x**7+x
delta_g = sp.Poly(g_wild.subs(x, x+t)-g_wild, x, t, modulus=7)
assert delta_g.as_expr() == t**7+t
assert sp.resultant(sp.Integer(1), g_wild, x) == 1
assert int(sp.discriminant(g_wild, x)) % 7 == 6
assert sp.Poly(sp.diff(g_wild, x), x, modulus=7).as_expr() == 1
print('Wild point f=1, g=x^7+x: translation, resultant, and discriminant checks passed.')

# General Weierstrass invariants, including their integral change identities.
def weierstrass_invariants(a1, a2, a3, a4, a6):
    b2 = a1*a1 + 4*a2
    b4 = a1*a3 + 2*a4
    b6 = a3*a3 + 4*a6
    b8 = a1*a1*a6 + 4*a2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4
    c4 = b2*b2 - 24*b4
    c6 = -b2**3 + 36*b2*b4 - 216*b6
    delta = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
    return c4, c6, delta

a1, a2, a3, a4, a6, R, S, T = sp.symbols('a1 a2 a3 a4 a6 R S T')
changed = (
    a1 + 2*S,
    a2 + 3*R - a1*S - S*S,
    a3 + a1*R + 2*T,
    a4 + 2*a2*R + 3*R*R - 2*S*T - a1*T - a1*S*R - a3*S,
    a6 + a4*R + a2*R*R + R**3 - T*T - a1*R*T - a3*T,
)
old_inv = weierstrass_invariants(a1, a2, a3, a4, a6)
new_inv = weierstrass_invariants(*changed)
for before, after in zip(old_inv, new_inv):
    assert sp.expand(after-before) == 0

affine_A = [A[i].subs(w, 1) for i in (1, 2, 3, 4, 6)]
c4, c6, delta = (sp.expand(q) for q in weierstrass_invariants(*affine_A))
U = c4.coeff(x, 4)
V = c4.coeff(x, 3)
D = c6.coeff(x, 6)
h, q = coeff[3, 3], coeff[4, 4]
assert sp.expand(U-((u*u+4*v)**2-24*(u*h+2*q))) == 0
assert sp.Poly(c4, x).degree() <= 4
assert c6.coeff(x, 7) == -864
I10 = sp.expand(U*D+1512*V)
assert sp.expand(c4.subs(x,x+r).expand().coeff(x,3)-(V+4*U*r)) == 0
assert sp.expand(c6.subs(x,x+r).expand().coeff(x,6)-(D-6048*r)) == 0
assert sp.expand(U*(D-6048*r)+1512*(V+4*U*r)-I10) == 0

def reduce_coefficients(expr, p):
    return sp.Poly(expr, x, *coeff.values(), modulus=p)

for p, hp in ((2, u), (3, u*u+v)):
    assert reduce_coefficients(U-hp**(4//(p-1)), p).is_zero
    expected_I = u**10 if p == 2 else -hp**5
    assert reduce_coefficients(I10-expected_I, p).is_zero
    dp = reduce_coefficients(delta, p).as_expr()
    assert sp.Poly(dp, x).degree() == 13
    top = hp**6 if p == 2 else -hp**3
    assert reduce_coefficients(dp.coeff(x,13)-top, p).is_zero
print('C4 lifts Ha2^4 and Ha3^2; I10 gives the localized Hasse lift at 3.')
print('General small-characteristic discriminant: degree 13 and leading Ha2^6 / -Ha3^3.')

examples = [
    (2, [x, 0, 1, 0, x**7], x**13+x**3+1),
    (3, [0, x**2, 0, 1, x**7], -x**13+x**4-1),
]
for p, values, expected in examples:
    ec4, ec6, edelta = weierstrass_invariants(*values)
    ep = sp.Poly(edelta, x, modulus=p)
    assert ep == sp.Poly(expected, x, modulus=p)
    assert sp.gcd(ep, ep.diff()).degree() == 0
    assert ep.degree() == 13
    assert sp.Poly(ec4-x**4, x, modulus=p).is_zero
    assert (ep-ep.diff()*sp.Poly(x,x,modulus=p)).degree() == 0
    lower_orders = [1, 2, 3, 4, 5]
    for i, value, lower in zip((1,2,3,4,6), values, lower_orders):
        if value != 0:
            assert 2*i-sp.Poly(value,x).degree() >= lower
    assert 12-sp.Poly(values[-1], x).degree() == 5
    rel_hasse = values[0] if p == 2 else values[0]**2-2*values[1]
    assert int(sp.expand(rel_hasse).coeff(x,p-1)) % p == 1
    print(f'Characteristic {p}: discriminant, squarefreeness, II* valuation input, and Hasse=1 checked.')

# Residual characteristic-two involution, over every coefficient ring.
uu, hh, ss, tt = sp.symbols('uu hh ss tt')
assert sp.Poly((tt+hh)**2+hh*(tt+hh)-(tt**2+hh*tt), tt,hh,modulus=2).is_zero
assert sp.Poly((ss+uu)**2+uu*(ss+uu)-(ss**2+uu*ss), ss,uu,modulus=2).is_zero
print('All checks passed; slice descent, K3 geometry, and cohomology use the written proofs.')
