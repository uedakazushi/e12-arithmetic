"""Check the polynomial identities used for the orientation cover at two.

Run python3 scripts/verify_e12_so_orientation.py with assertions enabled.
Uses SymPy only. The geometric arguments are in the main text.
"""
from sympy.polys.rings import ring
from sympy import GF, ZZ, Poly, symbols, resultant


def hessian():
    # Compute over ZZ before reduction. t spans the radical modulo 2.
    R, a, b, c, l, m, n = ring("a b c l m n", ZZ)
    H = [[2*l, c, b], [c, 2*m, a], [b, a, 2*n]]
    det = 8*l*m*n + 2*a*b*c - 2*(l*a**2 + m*b**2 + n*c**2)
    t = [a, b, c]
    quad = sum(t[i]*H[i][j]*t[j] for i in range(3) for j in range(3))
    assert all(v % 4 == 0 for v in (det-quad).values())
    # Jacobian minors of the last two rows, reduced modulo 2.
    for i in range(3):
        j, k = (i+1) % 3, (i+2) % 3
        z = H[1][j]*H[2][k] - H[1][k]*H[2][j] - a*t[i]
        assert all(v % 2 == 0 for v in z.values())
    print("half determinant and complementary minors OK")


def stabilizers():
    data = ring("x v s0 b0 b1 b2 q0 q1 q2 q3 d0 d2 d4", GF(2))
    R, x, v, s0, b0, b1, b2, q0, q1, q2, q3, d0, d2, d4 = data

    def delta(f):
        return f.compose(x, x+1) + f

    def coeff(f, i):
        return f.coeff_wrt(x, i)

    # Translation by 1. Compute the fixed family over the polynomial
    # ring in the free parameters, without specializing to rational points.
    s = v*x + s0
    B = b0 + b1*x + b2*x**2
    q = q0 + q1*x + q2*x**2 + q3*x**3
    p = delta(B) + s**2 + v*s
    H = delta(q) + (s+v)*p
    assert delta(p) == 0 and delta(H) == v*p
    diffD = p**2 + H*s + v*q
    assert delta(diffD) == 0 and diffD.degree(x) <= 2
    D = d0 + d2*x**2 + d4*x**4 + x*(diffD + d2 + d4)
    assert delta(D) == diffD
    diffC = p**3 + (B + delta(B))*p**2 + (D + diffD)*p + q**2 + H*q
    assert delta(diffC) == 0 and diffC.degree(x) <= 6
    assert coeff(diffC, 6) == v**2*d4 + q3**2 + v**3*q3 + v**6 + b2*v**4
    print("translation fixed family OK")

    # No translation and V=0.
    l = q0 + q1*x + q2*x**2
    p, H, q = s**2, s**3, s*l
    D = l**2 + s**2*l + s**4 + B*s**2
    assert p**2 + H*s == 0
    assert p**3 + B*p**2 + D*p + q**2 + H*q == 0
    print("vertical fixed family OK")


def half(poly, x):
    return Poly(poly, x, domain=ZZ).exquo_ground(2).as_expr()


def check_resultants():
    # Use the monic degree-12 argument first. This also allows a degree
    # drop of H at 2; the sign is irrelevant in characteristic 2.
    x, t, s = symbols("x t s")

    def g(H, C):
        K = H.diff(x)**2*C + C.diff(x)**2
        return resultant(K, H, x)

    def first(z):
        return tuple(int(z.diff(t, i).subs(t, 0)) % 2 for i in range(2))

    # Single degenerate tangent cone, then a second singular point at s=0.
    assert first(g(x, x**7 + t)) == (0, 1)
    z = g(x**2+x, x**7 + s*x**2 + t)
    assert Poly(z.subs(t, 0), s, modulus=2).is_zero
    assert Poly(z.diff(t).subs(t, 0)-s, s, modulus=2).is_zero
    print("two incidence tests OK")

    # Integral change of variables before division by 2. In the
    # determinant one works over F2[t]/(t^2), so constant and linear
    # coefficients of the ZZ[t] resultant suffice.
    q, H, C = x**3+x, x**2+x, x**7+x**3+1
    Hplus, Cplus = H.subs(x, x+1), C.subs(x, x+1)
    h1 = half(Hplus-H+2*q, x)
    c1 = half(Cplus-C-q**2-Hplus*q, x)
    assert first(g(H+t*h1, C+t*c1)) == (1, 0)
    print("orientation cocycle at the translation test point OK")


if __name__ == "__main__":
    hessian()
    stabilizers()
    check_resultants()
