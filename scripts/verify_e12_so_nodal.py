"""Reproduce the twelve evaluations, inertia quadrics and forced coefficients.

Python 3, SymPy 1.14. Run with assertions enabled. The derivative check
uses the resultant as a multiplication determinant modulo a monic quadratic.
"""
from functools import reduce
from itertools import combinations
from operator import xor

from sympy import GF
from sympy.polys.rings import ring


def check_evaluations():
    # Bit i represents the coefficient of X^i over F_2.
    modulus = (1 << 12) | (1 << 7) | 1

    def mul(a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            a <<= 1
            if a & (1 << 12):
                a ^= modulus
            b >>= 1
        return result

    def power(a, n):
        result = 1
        while n:
            if n & 1:
                result = mul(result, a)
            n >>= 1
            a = mul(a, a)
        return result

    assert power(2, 4096) == 2
    for j in (4, 6):
        a = power(2, 2**j) ^ 2
        assert power(a, 4095) == 1
    inv = power(2, 4094)
    inverses = [power(inv, 2**j) for j in range(12)]
    assert len(set(inverses)) == 12
    assert all(power(z, 12) ^ power(z, 5) ^ 1 == 0 for z in inverses)
    sums = [reduce(xor, s) for s in combinations(inverses, 6)]
    assert len(sums) == 924 and 0 not in sums
    print("inverse orbit:", inverses)
    print("dependent subsets of six:", sums.count(0), "of", len(sums))


def check_quadrics():
    # w is the initial form of 2, h counts m-adic order.
    names = "h w d r p s q y V H B D C V1 H1 B1 D1 C1"
    R, h, w, d, r, p, s, q, y, V, H, B, D, C, V1, H1, B1, D1, C1 = ring(
        names, GF(2))
    Vp = h*(V + h**2*r*V1)
    Hp = h*(H + h**2*r*H1)
    Bp = B + h**2*r*B1
    Dp = D + h**2*r*D1
    Cp = C + h**2*r*C1
    a, b, c = h**2*p, h*s, h*q
    # Substitute (y+p,z+sy+q). Keep the integer 2 as wh whenever needed.
    delta = ((1+h*d)*(Vp+h*w*b)-h*V, (1+h*d)*(Hp+Vp*a+h*w*c)-h*H,
             Bp+a+b**2+Vp*b-B,
             Dp+h*w*Bp*a+a**2+h*w*b*c+Vp*c+(Hp+Vp*a)*b-D,
             Cp+Dp*a+Bp*a**2+a**3+c**2+(Hp+Vp*a)*c-C)
    assert all(not d.coeff_wrt(h, i) for d in delta for i in (0, 1))
    degrees = tuple(d.coeff_wrt(h, 2) for d in delta)
    assert degrees == (w*s+d*V, w*q+d*H, B1*r+p+s**2+V*s, D1*r+H*s+V*q,
                       C1*r+D*p+q**2+H*q)
    relation = D*degrees[2] + y*degrees[3] + degrees[4]
    relation = relation.compose([(C1, B1*D+D1*y), (D, y**2)]).compose(D, y**2)
    assert relation == (s*y+q)*((s+V)*y+q+H)
    print("mixed-characteristic initial fixed-pair equations: OK")


def check_coefficients():
    data = ring("x e t b1 d0 d1 d2 d3 d4 c1 c3 c5", GF(2))
    R, x, e, t, b1, d0, d1, d2, d3, d4, c1, c3, c5 = data
    D = d0+d1*x+d2*x**2+d3*x**3+d4*x**4
    K = (x**6+c5*x**4+c3*x**2+c1+b1*D)**2+(d1+d3*x**2)**2*D
    assert K.compose(x, x+e).coeff_wrt(e, 1) == (d1+d3*x**2)**3 and K.degree(x) == 12
    K0 = K.coeff_wrt(x, 0)
    for q, target in [(R.one, d1**6), (x, K0*d1**3)]:
        # t(x^2+e q) : the square of the derivative adds only O(e^2).
        # Multiplication by K on 1,x modulo x^2+e q.
        def reduce_mod(poly):
            while poly.degree(x) >= 2:
                n = poly.degree(x)
                poly += poly.coeff_wrt(x, n)*x**(n-2)*(x**2+e*q)
            return poly

        a, b = reduce_mod(K), reduce_mod(K*x)
        determinant = (a.coeff_wrt(x, 0)*b.coeff_wrt(x, 1)
                       + a.coeff_wrt(x, 1)*b.coeff_wrt(x, 0))
        assert determinant.coeff_wrt(e, 0) == K0**2
        assert determinant.coeff_wrt(e, 1) == target
    assert 2*4**4 == 512 and 2*4**5 == 2048
    assert 4*18 + 2*24 + 6*22 == 5*18 + 30 + 6*22 == 252
    print("H derivatives:", t**11*d1**6, t**11*K0*d1**3)
    print("forced residues: 512 mod 1024, 2048 mod 4096")


if __name__ == "__main__":
    assert __debug__
    check_evaluations()
    check_quadrics()
    check_coefficients()
