#!/usr/bin/env python3
"""Exact finite central-stabilizer checks over F_p.

Checks ideal equality with all coefficients of g(f)-f, lengths, tangent ranks,
Frobenius heights, and explicit noncommuting points.  It does not verify the
A-infinity groupoid comparison or a formal category equivalence.
"""

import json
from functools import reduce
from operator import mul

import sympy as s

x, y, z = s.symbols("x y z")
r, a0, a1, a2, b0, b1, c0, c1, c2, c3 = s.symbols(
    "r rho0 rho1 rho2 sigma0 sigma1 tau0 tau1 tau2 tau3"
)
parameters = (r, a0, a1, a2, b0, b1, c0, c1, c2, c3)
rho = a0 + a1*x + a2*x**2
sigma = b0 + b1*x
tau = c0 + c1*x + c2*x**2 + c3*x**3
f = z**2 - y**3 - x**7
delta = s.expand((z+sigma*y+tau)**2 - (y+rho)**3 - (x+r)**7 - f)
identity = s.expand(2*z*(sigma*y+tau) + (sigma**2-3*rho)*y**2
                    + (2*sigma*tau-3*rho**2)*y
                    + tau**2-rho**3-((x+r)**7-x**7))
assert delta == identity
coefficients = list(s.Poly(delta, x, y, z).coeffs())


def modular_rank(matrix, p):
    rows = [[int(v) % p for v in row] for row in matrix]
    rank = 0
    for j in range(len(rows[0])):
        i = next((i for i in range(rank, len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[rank], rows[i] = rows[i], rows[rank]
        inv = pow(rows[rank][j], -1, p)
        rows[rank] = [(v*inv) % p for v in rows[rank]]
        for i in range(len(rows)):
            if i != rank:
                t = rows[i][j]
                rows[i] = [(a-t*b) % p for a,b in zip(rows[i],rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


results = []
for p in (2, 3, 5, 7, 11):
    if p == 2:
        order = (a0,a1,a2,r,b0,b1,c0,c1,c2,c3)
        expected = [a0-b0**2,a1,a2-b1**2,r-c3**2,
                    b0**4,b1**4,c3**4,c0**2,c1**2,c2**2]
        expected_length, expected_tangent, expected_height = 512,6,2
    elif p == 3:
        order = (b0,b1,c0,c1,c2,c3,r,a0,a1,a2)
        expected = [b0,b1,c0,c1,c2,c3,r+a2**3,a0**3,a1**3,a2**9]
        expected_length, expected_tangent, expected_height = 81,3,2
    elif p == 7:
        order = (a0,a1,a2,b0,b1,c0,c1,c2,c3,r)
        expected = [a0,a1,a2,b0,b1,c0,c1,c2,c3,r**7]
        expected_length, expected_tangent, expected_height = 7,1,1
    else:
        order = parameters
        expected = list(parameters)
        expected_length, expected_tangent, expected_height = 1,0,0

    actual_gb = s.groebner(coefficients, *order, modulus=p, order="lex")
    expected_gb = s.groebner(expected, *order, modulus=p, order="lex")
    assert all(expected_gb.reduce(q)[1] == 0 for q in coefficients)
    assert all(actual_gb.reduce(q)[1] == 0 for q in expected)
    assert [q.as_expr() for q in actual_gb.polys] == [q.as_expr() for q in expected_gb.polys]

    leading = [q.LM(order="lex").exponents for q in actual_gb.polys]
    assert len(leading) == len(order)
    exponents = {}
    for powers in leading:
        supp = [i for i,a in enumerate(powers) if a]
        assert len(supp) == 1
        i = supp[0]
        assert i not in exponents
        exponents[i] = powers[i]
    length = reduce(mul,exponents.values(),1)
    assert length == expected_length

    zero = dict.fromkeys(parameters,0)
    jac = [[s.diff(q,t).subs(zero) for t in parameters] for q in coefficients]
    tangent_dimension = len(parameters) - modular_rank(jac,p)
    assert tangent_dimension == expected_tangent

    height = next(h for h in range(3)
                  if all(actual_gb.reduce(t**(p**h))[1] == 0 for t in parameters))
    assert height == expected_height
    results.append({"characteristic":p,"length":length,
                    "tangent_dimension":tangent_dimension,"Frobenius_height":height,
                    "reduced_groebner_basis":[str(q.as_expr()) for q in actual_gb.polys]})


def substitute_point(poly, point):
    return s.expand(poly.subs(point, simultaneous=True))


def compose(first, second):
    # Pullback convention: (g o h)(q)=g(h(q)).
    return tuple(s.expand(q.subs(dict(zip((x,y,z),first)), simultaneous=True)) for q in second)


u,v = s.symbols("u v")
noncommuting = []
for p,power in ((2,4),(3,9)):
    ring_gb = s.groebner([u**power,v**power],x,y,z,u,v,modulus=p,order="lex")
    def normal(q):
        return ring_gb.reduce(s.expand(q))[1]
    if p == 2:
        gu, gv = (x,y+u**2,z+u*y),(x,y+v**2,z+v*y)
    else:
        gu, gv = (x-u**3,y+u*x**2,z),(x-v**3,y+v*x**2,z)
    assert normal(substitute_point(f,dict(zip((x,y,z),gu)))-f) == 0
    assert normal(substitute_point(f,dict(zip((x,y,z),gv)))-f) == 0
    gh,hg = compose(gu,gv),compose(gv,gu)
    difference = tuple(normal(a-b) for a,b in zip(gh,hg))
    assert any(difference)
    if p == 2:
        assert normal(difference[2]-(v*u**2-u*v**2)) == 0
    else:
        assert normal(s.Poly(difference[1],x).coeff_monomial(x)-(-2*v*u**3+2*u*v**3)) == 0
    noncommuting.append({"characteristic":p,"coordinate_difference":[str(q) for q in difference]})

# Lie basis: x^j d/dy (j=0,1,2) in characteristic 3;
# y,xy,1,x,x^2,x^3 times d/dz in characteristic 2.  All pairwise brackets vanish.
for coeffs, variable in (([1,x,x**2],y),([y,x*y,1,x,x**2,x**3],z)):
    for a in coeffs:
        for b in coeffs:
            assert s.diff(b,variable)*a-s.diff(a,variable)*b == 0

print(json.dumps({"coefficient_count":len(coefficients),"fibres":results,
                  "noncommuting_points":noncommuting},indent=2))
print("PASS: coefficient ideals, reduced GB, lengths, tangent dimensions, Frobenius heights, noncommutativity, abelian Lie brackets.")
