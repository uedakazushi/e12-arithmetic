#!/usr/bin/env python3
"""Exact integer checks for E12 weights and the primitive binary trace.

This does not verify the perfect-window equivalence, relative Serre duality,
or a negative-cyclic Calabi--Yau lift.
"""
from itertools import product
import json
import sympy as sp
from verify_e12_central_mf import clifford_matrices


def zero_matrix(m):
    assert all(sp.expand(e) == 0 for e in m)


def check_weights():
    h, x, y, z, s, t = sp.symbols('h x y z s t', nonzero=True)
    r = sp.Symbol('r')
    rho, sigma, tau = sp.symbols('rho0:3'), sp.symbols('sigma0:2'), sp.symbols('tau0:4')
    pars = (r, *rho, *sigma, *tau)
    weights = (6, 14, 8, 2, 7, 1, 21, 15, 9, 3)
    xyz = (h, x, y, z)
    change = (h, x+r*h**6,
              y+sum(rho[j]*h**(14-6*j)*x**j for j in range(3)),
              z+sum(sigma[j]*h**(7-6*j)*x**j*y for j in range(2))
               +sum(tau[j]*h**(21-6*j)*x**j for j in range(4)))
    assert sp.det(sp.Matrix(change).jacobian(xyz)) == 1
    scaling = {p: s**w*p for p, w in zip(pars, weights)}
    for j in range(1, 4):
        assert sp.expand(change[j].subs(h, s*h)-change[j].subs(scaling, simultaneous=True)) == 0
    triangular = (h, t**6*x+change[1]-x, t**14*y+change[2]-y, t**21*z+change[3]-z)
    jac = sp.factor(sp.det(sp.Matrix(triangular).jacobian(xyz)))
    assert jac == t**41 and sp.cancel(jac/t**42) == t**-1
    assert sp.det(sp.Matrix((s*h, x, y, z)).jacobian(xyz)) == s
    dirs = ([(7-6*j, h**(7-6*j)*x**j*y*z) for j in range(2)]
            +[(14-6*j, -h**(14-6*j)*x**j*y**2) for j in range(3)]
            +[(21-6*j, h**(21-6*j)*x**j*z) for j in range(4)]
            +[(28-6*j, -h**(28-6*j)*x**j*y) for j in range(5)]
            +[(42-6*j, -h**(42-6*j)*x**j) for j in range(7)])
    assert len(dirs) == 21
    for w, term in dirs:
        assert 1 <= w <= 42
        assert sp.expand(term.subs(h, s*h)-s**w*term) == 0
        assert sp.expand(term.subs({x:t**6*x, y:t**14*y, z:t**21*z}, simultaneous=True)
                         -t**(42-w)*term) == 0
    eps, iota = clifford_matrices()
    eps, iota = [sp.Matrix(m) for m in eps], [sp.Matrix(m) for m in iota]
    u = sp.diag(*(s**((m >> 3) & 1) for m in range(16)))
    ui = sp.diag(*(s**(-((m >> 3) & 1)) for m in range(16)))
    for j in range(4):
        zero_matrix(u*eps[j]*ui-(s if j == 3 else 1)*eps[j])
        zero_matrix(u*iota[j]*ui-(s**-1 if j == 3 else 1)*iota[j])
    vs = sp.symbols('v0:4')
    vv = sum(vs[j]*h**j for j in range(4))
    for i, j in product(range(1, 7), range(1, 3)):
        d0 = (x**i*iota[0]-x**(7-i)*eps[0]+y**j*iota[1]
              -y**(3-j)*eps[1]+z*(iota[2]+eps[2]))
        d = d0+h*iota[3]+vv*eps[3]
        ds = d0+h*iota[3]+s*vv.subs(h, s*h)*eps[3]
        zero_matrix(u*d.subs(h, s*h)*ui-ds)
    return {'coefficient_directions':21, 'group_weights':weights,
            'MF_conjugacies':12, 'Jacobian_t':str(jac),
            'residue_pullback_t':-1, 'forward_trace_line_s':1}


def check_trace():
    vertices = list(product(range(6), range(2)))
    paths = [(a,b) for a in vertices for b in vertices if a[0]<=b[0] and a[1]<=b[1]]
    assert len(paths) == 63
    def mul(a,b):
        return (a[0],b[1]) if a[1] == b[0] else None
    cross = sp.zeros(63)
    for i,b in enumerate(paths):
        for j,f in enumerate(paths):
            left = sum(mul((v,v),b) == f for v in vertices)
            right = sum(mul(b,(v,v)) == f for v in vertices)
            assert left == right
            cross[i,j] = left
    assert cross == sp.eye(63)
    # Central elements are diagonal; covering-arrow commutators identify vertices.
    edges = [(a,b) for a,b in paths if b[0]-a[0]+b[1]-a[1] == 1]
    incidence = sp.zeros(len(edges),12)
    for row,(a,b) in enumerate(edges):
        incidence[row,vertices.index(a)] = -1
        incidence[row,vertices.index(b)] = 1
    tree = [e for e in edges if e[0][1] == e[1][1] == 0 or e[0][0] == e[1][0]]
    minor = incidence[[edges.index(e) for e in tree],1:]
    assert minor.shape == (11,11) and abs(minor.det()) == 1
    assert incidence*sp.ones(12,1) == sp.zeros(len(edges),1)
    return {'B_rank':63, 'A_rank':126, 'pairing':'identity cross block',
            'trace_line_rank':1, 'integral_tree_minor_abs_det':1}


def main():
    print(json.dumps({'weights':check_weights(), 'binary_trace':check_trace()},indent=2))
    print('PASS: torus/coordinate identities, 12 MF conjugacies, primitive binary trace, and characters.')
    print('Not a verification of perfect-window equivalence or negative-cyclic lifts.')


if __name__ == '__main__':
    main()
