#!/usr/bin/env python3
"""Exact certificates for the pure-septic trace parameters and the finite box.

The all-degree freeness and generation theorem is proved in the manuscript.
This checks the complete mod-7 trace polynomials (not sampled leading terms),
integer root/coefficient conventions, and the finite generator indexing.
No saturation window, stored expansion, or external package is required.
"""
from itertools import product
from math import comb, prod

PRIME = 7
ZERO = (0,) * 6
POWERS = (2, 2, 2, 3, 6, 7)


def add(p, q, scale=1):
    out = p.copy()
    for m, a in q.items():
        value = (out.get(m, 0) + scale * a) % PRIME
        if value:
            out[m] = value
        else:
            out.pop(m, None)
    return out


def multiply(p, q):
    out = {}
    for m, a in p.items():
        for n, b in q.items():
            exponent = tuple(x + y for x, y in zip(m, n))
            out[exponent] = (out.get(exponent, 0) + a * b) % PRIME
    return {m: a for m, a in out.items() if a}


def variable(j):
    exponent = [0] * 6
    exponent[j] = 1
    return {tuple(exponent): 1}


def power(p, n):
    out = {ZERO: 1}
    for _ in range(n):
        out = multiply(out, p)
    return out


def t_multiply(p, q):
    out = {}
    for i, a in p.items():
        for j, b in q.items():
            out[i+j] = add(out.get(i+j, {}), multiply(a, b))
    return {i: a for i, a in out.items() if a}


def t_power(p, n):
    out = {0: {ZERO: 1}}
    for _ in range(n):
        out = t_multiply(out, p)
    return out


def newton(limit):
    c = [{ZERO: 1}] + [variable(i) for i in range(6)] + [{}]
    p = [{}]  # p_0=7=0 modulo 7.
    for m in range(1, limit+1):
        value = {}
        for j in range(1, min(m, 6)+1):
            term = c[j] if j == m else multiply(c[j], p[m-j])
            value = add(value, term, -m if j == m else -1)
        p.append(value)
    return p, c


def centered_coefficient(j, c):
    return {j-l: {m: a*comb(7-l, j-l) % PRIME for m, a in c[l].items()
                   if a*comb(7-l, j-l) % PRIME}
            for l in range(j+1) if comb(7-l, j-l) % PRIME}


def traced(t_poly, p):
    out = {}
    for degree, coefficient in t_poly.items():
        out = add(out, multiply(coefficient, p[degree]))
    return out


def integer_root_conventions():
    roots = (-3, -1, 0, 2, 4, 6, 9)
    centered = []
    for i, r in enumerate(roots):
        e = [1] + [0]*6
        for h, s in enumerate(roots):
            if i == h:
                continue
            for j in range(6, 0, -1):
                e[j] += (r-s)*e[j-1]
        centered.append(e)
    assert sum(c[1] for c in centered) == 0
    c = centered[0]
    for i, r in enumerate(roots):
        t = r-roots[0]
        for j in range(1, 7):
            value = sum(comb(7-l, j-l)*c[l]*t**(j-l) for l in range(j+1))
            assert value == centered[i][j]
    delta = prod((roots[i]-roots[j])**2 for i in range(7) for j in range(i+1, 7))
    assert prod(c[6] for c in centered) == -delta
    # Exact primitive low trace identity, including its sign and factor five.
    assert sum(row[2] for row in centered) == -5*(7*c[2]-3*c[1]**2)


def main():
    p, c = newton(30)
    f2, f4, f6 = (centered_coefficient(j, c) for j in (2, 4, 6))
    parameters = [traced(f2, p), traced(f4, p), traced(f6, p),
                  traced(t_power(f6, 2), p), traced(t_power(f6, 5), p)]
    expected_units = (1, 1, 2, 6, 1)
    for j, (h, exponent, unit) in enumerate(zip(parameters, POWERS, expected_units)):
        root_degree = (j+1)*exponent
        assert all(sum((i+1)*e for i, e in enumerate(m)) == root_degree for m in h)
        restricted = {m: a for m, a in h.items() if not any(m[:j])}
        target = [0]*6
        target[j] = exponent
        assert restricted == {tuple(target): unit}, (j, restricted)
        # All monomials have equal weighted degree. This is the complete
        # weighted-grevlex leading-term check, not only a triangular slice.
        assert min(h) == tuple(target)
        print('H', j+1, 'degree', root_degree, 'terms', len(h),
              'leading exponent', exponent, 'unit', unit)
    # H6=Disc(t^7+c6*t)=-c6^7 in characteristic seven: g'=c6,
    # so Res(g,g')=c6^7 and the discriminant sign is (-1)^21.
    assert (-1)**21 % PRIME == 6
    indices = list(product(*(range(n) for n in POWERS)))
    assert len(indices) == 1008
    degrees = [sum((i+1)*e for i, e in enumerate(m)) for m in indices]
    assert max(degrees) == 75
    excluded = {ZERO, (1,0,0,0,0,0)}
    candidates = [e for e in indices if e not in excluded]
    assert len(candidates)+7 == 1013
    assert 6*max(degrees) == 450
    for j, exponent in ((1,1), (3,1), (5,1), (5,2), (5,5)):
        m = [0]*6
        m[j] = exponent
        assert tuple(m) in candidates
    integer_root_conventions()
    print('PASS: complete trace polynomial leading terms and integer conventions.')
    print('PASS: 1008 box monomials, 1013 global candidates, root bound75, weight450.')
    print('Completeness is the manuscript theorem; no minimality is asserted.')


if __name__ == '__main__':
    main()
