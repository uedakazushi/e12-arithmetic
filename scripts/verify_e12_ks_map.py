#!/usr/bin/env python3
"""Check the integral E12 Kodaira--Spencer matrix identities exactly.

This uses SymPy (the repository already uses SymPy 1.14.0).  It verifies the
252 coefficient identities and 120 coordinate-field identities on all twelve
rank-16 matrix factorizations.  It also verifies the universal Clifford
conjugacy and strict-cocycle identities for the finite coordinate-group lift.
It does not establish that the resulting Hochschild class is nonzero, and
does not compute homotopy transfer.
"""

from itertools import product
import sympy as sp


from verify_e12_central_mf import clifford_matrices


def assert_zero(matrix):
    assert all(sp.expand(entry) == 0 for entry in matrix)


def check_universal_coordinate_lift(eps, iota):
    """Universal identities, not a finite sample of group elements.

For any coordinate automorphism sigma with sigma(h)=h and sigma=id mod h,
A_nu=(sigma(a_nu)-a_nu)/h and B_nu=(sigma(b_nu)-b_nu)/h.
Their exact cocycle law is Q_(sigma tau)=Q_sigma+sigma(Q_tau).
The independent symbols C,E below stand for the latter substituted Q_tau.
"""
    aa = sp.symbols("a_x a_y a_z")
    bb = sp.symbols("b_x b_y b_z")
    ad = sp.symbols("A_x A_y A_z")
    bd = sp.symbols("B_x B_y B_z")
    ad2 = sp.symbols("C_x C_y C_z")
    bd2 = sp.symbols("E_x E_y E_z")
    h, vv = sp.symbols("h V")
    q = sp.zeros(16)
    q2 = sp.zeros(16)
    fixed = sp.zeros(16)
    changed = sp.zeros(16)
    for k in range(3):
        q += ad[k]*iota[k] + bd[k]*eps[k]
        q2 += ad2[k]*iota[k] + bd2[k]*eps[k]
        fixed += aa[k]*iota[k] + bb[k]*eps[k]
        changed += (aa[k]+h*ad[k])*iota[k] + (bb[k]+h*bd[k])*eps[k]
    correction = sum(aa[k]*bd[k] + bb[k]*ad[k] + h*ad[k]*bd[k]
                     for k in range(3))
    d_standard = fixed + h*iota[3] + (vv+correction)*eps[3]
    d_changed = changed + h*iota[3] + vv*eps[3]
    nn, nn2 = q*eps[3], q2*eps[3]
    ident = sp.eye(16)
    assert_zero(nn*nn)
    assert_zero(nn*nn2)
    assert_zero(nn2*nn)
    assert_zero(q*q - sum(ad[k]*bd[k] for k in range(3))*ident)
    assert_zero((ident+nn)*(ident-nn) - ident)
    assert_zero((ident+nn)*d_standard*(ident-nn) - d_changed)
    # Check both cocycle orders; no division or averaging occurs.
    assert_zero((ident+nn)*(ident+nn2) - (ident+(q+q2)*eps[3]))
    assert_zero((ident+nn2)*(ident+nn) - (ident+(q+q2)*eps[3]))
    print("PASS: universal integral conjugacy, inverse, and both strict-cocycle orders.")



def main():
    x0, x, y, z = sp.symbols("x0 x y z")
    eps, iota = clifford_matrices()
    eps, iota = [sp.Matrix(m) for m in eps], [sp.Matrix(m) for m in iota]
    identity = sp.eye(16)
    potential = z**2 - y**3 - x**7
    fields = (
        [(x, x0**6)]
        + [(y, x0 ** (14 - 6*j) * x**j) for j in range(3)]
        + [(z, x0 ** (7 - 6*j) * x**j * y) for j in range(2)]
        + [(z, x0 ** (21 - 6*j) * x**j) for j in range(4)]
    )
    directions = (
        [x0 ** (7 - 6*j) * x**j * y*z for j in range(2)]
        + [-x0 ** (14 - 6*j) * x**j * y**2 for j in range(3)]
        + [x0 ** (21 - 6*j) * x**j * z for j in range(4)]
        + [-x0 ** (28 - 6*j) * x**j * y for j in range(5)]
        + [-x0 ** (42 - 6*j) * x**j for j in range(7)]
    )
    assert len(fields) == 10 and len(directions) == 21
    coefficient_checks = coordinate_checks = 0
    for i, j in product(range(1, 7), range(1, 3)):
        differential = (
            x**i * iota[0] - x ** (7-i) * eps[0]
            + y**j * iota[1] - y ** (3-j) * eps[1]
            + z * iota[2] + z * eps[2] + x0 * iota[3]
        )
        assert_zero(differential**2 - potential * identity)
        for phi in directions:
            p_phi = (phi / x0) * eps[3]
            assert_zero(differential*p_phi + p_phi*differential - phi*identity)
            coefficient_checks += 1
        for variable, coefficient in fields:
            q_v = (coefficient / x0) * differential.diff(variable)
            h_v = -q_v * eps[3]
            p_vw = (coefficient * potential.diff(variable) / x0) * eps[3]
            assert_zero(
                differential*h_v - h_v*differential
                - coefficient*differential.diff(variable) + p_vw
            )
            coordinate_checks += 1
    assert coefficient_checks == 252 and coordinate_checks == 120
    check_universal_coordinate_lift(eps, iota)
    print(
        "PASS: 12 integral MF square identities; "
        f"{coefficient_checks} coefficient identities; "
        f"{coordinate_checks} coordinate-field identities."
    )
    print("Not checked: nonzero Hochschild class, transfer coefficients, minimal-model gauge coherence.")


if __name__ == "__main__":
    main()
