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

    # Model M=U+E8(-1) and its orthogonal complement in H^2 explicitly.
    gram = diag(hyperbolic, roots[:8, :8], hyperbolic, roots)
    assert gram.det() in (-1, 1) and gram[:10, :10].det() == -1
    m, n = eye(22)[:, 0], eye(22)[:, 1]
    shift = translation(gram, c)

    def anomaly(direction):
        mult = zeros(24)
        mult[1:23, 0] = direction
        mult[23, 1:23] = direction.T * gram
        delta = mult * shift - shift * mult
        assert delta[0, 0].expand() == -(direction.T * gram * c)[0].expand()
        middle = delta[1:23, 1:23]
        assert (middle.T * gram + gram * middle).expand() == zeros(22)
        assert (middle - (direction*c.T - c*direction.T)*gram).expand() == zeros(22)
        return middle

    recovered = n*(n.T*gram*anomaly(m)*m)[0] - anomaly(n)*m
    assert (recovered - c).expand() == zeros(22, 1)
    print("reconstructed all 22 coefficients from a single HH input and two directions")

    # General triangular correction, with no pairing hypothesis.
    u, d = symbols("u d")
    l1, l2 = zeros(24), zeros(24)
    l1[0, 1:23] = Matrix(symbols("a0:22")).T
    l1[1:23, 23] = c
    l2[0, 23] = d
    model = eye(24) + u*l1 + u**2*l2
    inverse = eye(24) - u*l1 + u**2*(l1*l1-l2)
    assert (model*inverse - eye(24)).expand() == zeros(24)
    print("normalized horizontal lift: inverse over the integer polynomial ring OK")
