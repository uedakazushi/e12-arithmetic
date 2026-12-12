#!/usr/bin/env python3
"""Exact checks for the GP evaluation and the elliptic boundary.

2026-12-12 / v0.21. Requires SymPy.
Run: python scripts/verify_e12_mirror_boundary.py

The script checks the polynomial coordinate inverse over Z[1/42],
the exact Picard--Fuchs-to-Ramanujan identities, the small coefficient
certificate used for the complete weight-18 lattice, and its boundary
matrix of index 5. Fourier series are checked only through degree 4;
the all-degree statements and integrality proof are in the manuscript.
No assertion about the full K3 cusp or a specialization of the closed
mirror map is inferred from these finite series.
"""

import json
from math import factorial, gcd
from time import perf_counter

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


x, t, q = sp.symbols("x t q")


def zero(expr):
    assert sp.expand(expr) == 0, expr


def normalize(g_coefficients, d0, e0, h0):
    """GP coordinates -> short equation -> centered short equation."""
    a6 = x**7 - sum((-1)**j * g_coefficients[j] * x**j for j in range(7))
    b2 = x**2 - 4*e0
    b4 = 2*d0 - x*h0
    f_raw = sp.Poly(b4/2 - b2**2/48, x)
    g_raw = sp.Poly(a6 + h0**2/4 - b2*b4/24 + b2**3/864, x)
    f_raw, g_raw = f_raw.unify(g_raw)
    displacement = -g_raw.nth(6)/7
    return f_raw.shift(displacement), g_raw.shift(displacement), displacement


def recover(f_centered, g_centered):
    """Inverse on the slice f4=-1/48, g6=0."""
    f_centered, g_centered = f_centered.unify(g_centered)
    displacement = -12*f_centered.nth(3)
    f_raw = f_centered.shift(-displacement)
    g_raw = g_centered.shift(-displacement)
    e0 = 6*f_raw.nth(2)
    h0 = -2*f_raw.nth(1)
    d0 = f_raw.nth(0) + e0**2/3
    b2 = x**2 - 4*e0
    b4 = 2*d0 - x*h0
    a6 = sp.Poly(g_raw.as_expr() - h0**2/4 + b2*b4/24 - b2**3/864, x)
    zero(a6.nth(7) - 1)
    g_coefficients = tuple((-1)**(j+1)*a6.nth(j) for j in range(7))
    return g_coefficients, d0, e0, h0


def check_theta_inverse():
    gs = sp.symbols("G0:7")
    d0, e0, h0 = sp.symbols("D0 E0 H0")
    fc, gc, displacement = normalize(gs, d0, e0, h0)
    zero(fc.nth(4) + sp.Rational(1, 48))
    zero(fc.nth(3) + displacement/12)
    zero(gc.nth(6))
    zero(gs[6] - sp.Rational(1, 864) + 84*fc.nth(3))
    recovered = recover(fc, gc)
    for actual, expected in zip(recovered[0] + recovered[1:], gs + (d0, e0, h0)):
        zero(actual - expected)

    # Verify the opposite composition on independent centered coefficients.
    fs = sp.symbols("fc0:4")
    cs = sp.symbols("gc0:6")
    generic_f = sp.Poly(-x**4/sp.Integer(48) + sum(fs[j]*x**j for j in range(4)), x)
    generic_g = sp.Poly(x**7 + sum(cs[j]*x**j for j in range(6)), x)
    parameters = recover(generic_f, generic_g)
    round_f, round_g, _ = normalize(*parameters)
    zero(round_f.as_expr() - generic_f.as_expr())
    zero(round_g.as_expr() - generic_g.as_expr())
    return {"both_polynomial_compositions": True, "base": "Z[1/42]"}


def check_ramanujan():
    y, yp = sp.symbols("y yp")
    d = t*(1-432*t)
    a = 1-864*t
    # Picard--Fuchs: d*y'' + a*y' - 60*y = 0.
    ypp = (60*y-a*yp)/d

    def differentiate(value):
        return sp.diff(value, t) + sp.diff(value, y)*yp + sp.diff(value, yp)*ypp

    aa, bb = y**4, a*y**6
    pp = a*y**2 + 12*d*y*yp
    residuals = [
        sp.factor(d*y**2*differentiate(pp) - (pp**2-aa)/12),
        sp.factor(d*y**2*differentiate(aa) - (pp*aa-bb)/3),
        sp.factor(d*y**2*differentiate(bb) - (pp*bb-aa**2)/2),
    ]
    assert residuals == [0, 0, 0]
    zero(aa**3-bb**2-1728*d*y**12)
    jacobian = sp.Matrix([
        [sp.Rational(1, 6), -sp.Rational(1, 12), 0],
        [sp.Rational(1, 3), sp.Rational(1, 3), -sp.Rational(1, 3)],
        [sp.Rational(1, 2), -1, sp.Rational(1, 2)],
    ])
    lam = sp.symbols("lambda")
    zero(jacobian.charpoly(lam).as_expr() - lam**2*(lam-1))
    return {"symbolic_residuals": [0, 0, 0],
            "jacobian_characteristic_polynomial": "lambda^2*(lambda-1)"}


def check_weight18():
    # A small restriction isolates the coefficients in the manuscript's
    # saturation certificate; the full integral formulas are checked by
    # verify_e12_integral_z.py.
    u, v0, ss = sp.symbols("u v0 ss")
    a1, a2, a6 = u*x, v0, x**7+ss*x**6
    b2, b4, b6 = a1**2+4*a2, sp.Integer(0), 4*a6
    c4 = sp.Poly(b2**2-24*b4, x)
    c6 = sp.Poly(-b2**3+36*b2*b4-216*b6, x)
    uu, vv = c4.nth(4), c4.nth(3)
    dd, ee, tt = c6.nth(6), c6.nth(5), c6.nth(4)
    i10 = uu*dd+1512*vv
    k18 = (6048**2*tt+30240*dd*ee+10*dd**3-10*uu**2*i10)/3456
    first = sp.Poly(uu**2*i10, u, v0, ss)
    last = sp.Poly(k18, u, v0, ss)
    assert first.coeff_monomial(u**18) == -1
    assert last.coeff_monomial(u**18) == 0
    assert last.coeff_monomial(u**12*ss) == -5
    assert last.coeff_monomial(u**4*v0) == -127008
    assert gcd(5, 127008) == 1

    # On G6=t: U=1, D=-1+864t, V=E=T=0.
    boundary_d = -1+864*t
    boundary_k12 = (boundary_d**2-1)/1728
    boundary_k18 = (10*boundary_d**3-10*boundary_d)/3456
    zero(boundary_k12+t*(1-432*t))
    zero(boundary_k18-5*boundary_d*boundary_k12)
    period = sp.symbols("period")
    e4 = period**4
    e6 = (1-864*t)*period**6
    delta = t*(1-432*t)*period**12
    zero(period**18*boundary_d+e4**3*e6)
    zero(period**18*boundary_k18-5*e6*delta)
    image_matrix = sp.diag(-1, 5)
    smith = smith_normal_form(image_matrix, domain=sp.ZZ)
    assert [abs(int(smith[j, j])) for j in range(2)] == [1, 5]
    return {"source_saturation_coefficients": [-1, 0, -5, -127008],
            "image_matrix": [[-1, 0], [0, 5]], "cokernel": "Z/5Z"}


def truncate(expr, variable, order):
    return sp.series(expr, variable, 0, order).removeO().expand()


def check_primitive_q():
    order = 5  # coefficients through q^4 / t^4
    coefficients = [
        factorial(6*n)//(factorial(3*n)*factorial(2*n)*factorial(n))
        for n in range(order)
    ]
    period = sum(coefficients[n]*t**n for n in range(order))
    d = t*(1-432*t)
    integrand = truncate(1/(d*period**2)-1/t, t, order-1)
    primitive = sp.integrate(integrand, (t, 0, t))
    q_of_t = truncate(t*sp.exp(primitive), t, order)
    assert [q_of_t.coeff(t, n) for n in range(1, order)] == [
        1, 312, 107604, 39073568]

    t_of_q = q
    for n in range(2, order):
        error = truncate(q_of_t.subs(t, t_of_q)-q, q, n+1).coeff(q, n)
        t_of_q -= error*q**n
    assert [t_of_q.coeff(q, n) for n in range(1, order)] == [
        1, -312, 87084, -23067968]
    zero(truncate(q_of_t.subs(t, t_of_q)-q, q, order))
    zero(truncate(t_of_q.subs(q, q_of_t)-t, t, order))

    e4 = 1+240*sum(sp.divisor_sigma(n, 3)*q**n for n in range(1, order))
    e6 = 1-504*sum(sp.divisor_sigma(n, 5)*q**n for n in range(1, order))
    delta = q
    for n in range(1, order):
        delta = truncate(delta*(1-q**n)**24, q, order)
    zero(truncate(e4.subs(q, q_of_t)-period**4, t, order))
    zero(truncate(e6.subs(q, q_of_t)-(1-864*t)*period**6, t, order))
    zero(truncate(delta.subs(q, q_of_t)-d*period**12, t, order))
    reciprocal_j = truncate(delta/e4**3, q, order)
    zero(truncate(reciprocal_j.subs(q, q_of_t)-d, t, order))

    # The complex dimension statement is classical. This coefficient minor
    # checks saturation of the two chosen integral Fourier series.
    elliptic_basis = [truncate(e4**3*e6, q, order), truncate(e6*delta, q, order)]
    fourier_minor = sp.Matrix([
        [value.coeff(q, degree) for value in elliptic_basis] for degree in (0, 1)
    ])
    assert fourier_minor == sp.Matrix([[1, 0], [216, 1]])
    assert fourier_minor.det() == 1
    return {"checked_through_degree": 4,
            "q_of_t_coefficients": [int(q_of_t.coeff(t, n)) for n in range(1, order)],
            "t_of_q_coefficients": [int(t_of_q.coeff(q, n)) for n in range(1, order)],
            "elliptic_lattice_coefficient_minor": [[1, 0], [216, 1]]}


def check_monoid_witness():
    # Order: a,b,c,g0,...,g6,d,e,h.
    points = [(0, 0, 1), (0, 1, 0), (1, 0, 0)]
    points += [(-6+j, -14+2*j, -21+3*j) for j in range(7)]
    points += [(-4, -9, -14), (-2, -4, -7), (-3, -7, -10)]
    matrix = sp.Matrix(points).T
    vv = sp.Matrix([3, 2, 0, 0, 0, 0, 0, -1, 2, 0, 0, 0, 0])
    ww = sp.Matrix([0, 0, 0, 0, 0, 0, 0, 1, -2, 1, 0, 0, 0])
    gg = sp.Matrix([3, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0])
    assert matrix*vv == matrix*ww == sp.zeros(3, 1)
    assert vv+ww == gg
    assert [i for i, a in enumerate(vv) if a < 0] == [7]  # g4
    assert [i for i, a in enumerate(ww) if a < 0] == [8]  # g5
    return {"v_in_K_g4": True, "w_in_K_g5": True, "v_times_w": "G6"}


def main():
    start = perf_counter()
    report = {
        "theta_inverse": check_theta_inverse(),
        "ramanujan": check_ramanujan(),
        "weight18": check_weight18(),
        "primitive_q": check_primitive_q(),
        "Kplus_witness": check_monoid_witness(),
    }
    report["status"] = "PASS"
    report["seconds"] = round(perf_counter()-start, 3)
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
