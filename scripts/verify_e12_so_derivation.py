"""Characteristic-two normal form at the critical point of a Weierstrass surface."""
from sympy import symbols, Poly, diff

x, y, z, u, v = symbols("x y z u v")
X = [x, y, z]
A = {1: u*x+v}
for i in (2, 3, 4, 6):
    A[i] = sum(c*x**j for j, c in enumerate(symbols("a%d_0:%d" % (i, i+1))))
A[6] += x**7
f = z**2+A[1]*y*z+A[3]*z-y**3-A[2]*y**2-A[4]*y-A[6]
coeff = sorted(f.free_symbols, key=str)
def zero(h):
    return Poly(h, *coeff, modulus=2).is_zero
V = [v, diff(A[3], x), diff(A[4], x)]
t = [u*w+r for w, r in zip(X, V)]
def D(h):
    return sum(diff(h, w)*r for w, r in zip(X, t))
for i in range(3):
    assert zero(diff(f, X[(i+1) % 3], X[(i+2) % 3])-t[i])
    assert zero(D(V[i]))
    assert zero(D(t[i])-u*t[i])
    assert zero(D(diff(f, X[i])))
a = [D(p)+u*p for p in (y*z, x*z, x*y)]
b = D(x*y*z)+u*x*y*z
assert all(zero(D(h)) for h in a+[b])
assert zero(u*b+sum(p*q for p, q in zip(a, V)))
assert zero(b-(V[0]*y*z+V[1]*x*z+V[2]*x*y))
r = V[1]*z+V[2]*y
for p, q in zip(a+[b], [r, V[2]*x, V[1]*x, r*x]):
    assert zero(p.subs({u: 0, v: 0})-q)
print("Hessian, degree-two action, five generators, relation and A1=0 images OK")
