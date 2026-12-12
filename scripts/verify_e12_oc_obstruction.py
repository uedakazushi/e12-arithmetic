#!/usr/bin/env python3
"""Check the integral isometry and the correction in the OC criterion.

The disk counts determining c and the constancy of the marking are not tested.
Uses a symbolic vector and the marked K3 intersection lattice.
"""
from sympy import Matrix, diag, eye, symbols, zeros
from verify_e12_cyclotomic import graph


def translation(form, c):
    n = form.rows
    out = eye(n + 2)
    out[1:n+1, -1] = c
    out[0, 1:n+1] = c.T * form
    square = (c.T * form * c)[0].expand()
    assert all(int(t) % 2 == 0 for t in square.as_coefficients_dict().values())
    out[0, -1] = (square / 2).expand()
    return out


if __name__ == "__main__":
    hyperbolic = Matrix([[0, 1], [1, 0]])
    roots = graph()
    form = diag(roots, hyperbolic, roots)
    pairing = diag(0, form, 0)
    pairing[0, -1] = pairing[-1, 0] = -1
    c = Matrix(symbols("c0:22"))
    move = translation(form, c)
    assert (move.T * pairing * move - pairing).expand() == zeros(24)
    assert (translation(form, -c) * move - eye(24)).expand() == zeros(24)
    # Two adjacent roots on the first arm.
    def cup(i):
        out = zeros(24)
        out[1+i, 0] = 1
        out[-1, 1:23] = form[i, :]
        return out

    pt = cup(0) * cup(1) * eye(24)[:, 0]
    assert pt == eye(24)[:, -1] == cup(1) * cup(0) * eye(24)[:, 0]
    assert (move * pt)[1:23, :] == c
    assert form.det() in (1, -1)
    print("rank 24: integral translation, pairing, inverse and (0,1) derivative OK")
