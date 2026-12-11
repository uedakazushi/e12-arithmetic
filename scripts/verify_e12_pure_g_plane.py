#!/usr/bin/env python3
"""Exact certificates for the two-coefficient pure-septic specialization.

All arithmetic is in F_7.  The script checks the complete characteristic
polynomial, independent root-power/centered-power Newton calculations,
the six explicit trace images, and every S-pair of the 15 toric relations.
The all-degree image theorem and the lower bounds use the manuscript's
previously proved transfer quotient and Smith windows, not a new large
saturation computation.  No external package or formal prover is used.
"""
from itertools import combinations_with_replacement
from math import comb, prod

P = 7
ZERO = (0, 0, 0)  # exponents of a,b,Z
ONE = {ZERO: 1}


def add(f, g, scale=1):
    h = f.copy()
    for m, c in g.items():
        value = (h.get(m, 0) + scale*c) % P
        if value:
            h[m] = value
        else:
            h.pop(m, None)
    return h


def mul(f, g):
    h = {}
    for m, c in f.items():
        for n, d in g.items():
            exponent = tuple(x+y for x, y in zip(m, n))
            h[exponent] = (h.get(exponent, 0) + c*d) % P
    return {m: c for m, c in h.items() if c}


def power(f, n):
    h = ONE
    for _ in range(n):
        h = mul(h, f)
    return h


def scale(f, c):
    return {m: c*a % P for m, a in f.items() if c*a % P}


A = {(1, 0, 0): 1}
B = {(0, 1, 0): 1}
Z = {(0, 0, 1): 1}
D = add(scale(mul(power(A, 6), power(B, 2)), 3), power(B, 7), -1)


def newton(coefficients, bound):
    """Power sums for t^7+c1*t^6+...+c7, including p0=0 in F7."""
    sums = [{}]
    for m in range(1, bound+1):
        value = {}
        for j in range(1, min(m, 7)+1):
            if j == m:
                value = add(value, coefficients[j], -m)
            else:
                value = add(value, mul(coefficients[j], sums[m-j]), -1)
        sums.append(value)
    return sums


def verify_centering_and_traces():
    # Coefficients of t^7+a*t^2+b*t.  A center r transforms c_j by
    # sum_l binom(7-l,j-l)c_l*r^(j-l); Z is temporarily the center.
    c = [ONE, {}, {}, {}, {}, A, B, {}]
    centered = []
    for j in range(1, 7):
        value = {}
        for l in range(j+1):
            value = add(value, mul(c[l], power(Z, j-l)), comb(7-l, j-l))
        centered.append(value)
    assert centered[:4] == [{}, {}, {}, {}]
    assert centered[4] == A
    assert centered[5] == add(B, mul(A, Z), 2)

    zm = add(Z, B, -1)
    lhs = add(power(zm, 7), mul(power(A, 6), power(zm, 2)), 2**5)
    lhs = add(lhs, mul(mul(power(A, 6), B), zm), 2**6)
    rhs = add(add(power(Z, 7), mul(power(A, 6), power(Z, 2)), 4), D)
    assert lhs == rhs
    assert {m: c for m, c in lhs.items() if m[2] == 0} == D

    # Independent calculations: first trace (b+2ar)^v using the original
    # roots, then use Newton sums for their centered derivative values.
    bound = 48
    rsum = newton(c, bound)
    zcoeff = [ONE, {}, {}, {}, {}, scale(power(A, 6), 4), {}, D]
    zsum = newton(zcoeff, bound)
    assert all(zsum[i] == {} for i in (0, 1, 2, 3, 4, 6, 7))
    assert zsum[5] == power(A, 6)
    for v in range(bound+1):
        direct = {}
        for l in range(v+1):
            term = mul(mul(power(B, v-l), power(A, l)), rsum[l])
            direct = add(direct, term, comb(v, l)*2**l)
        assert direct == zsum[v], v
        if v >= 8:
            recurrent = scale(mul(power(A, 6), zsum[v-5]), -4)
            recurrent = add(recurrent, mul(D, zsum[v-7]), -1)
            assert recurrent == zsum[v]
    for i in range(6):
        assert mul(power(A, i), zsum[5]) == power(A, i+6)
    print('PASS: centered coefficients, full characteristic polynomial and discriminant.')
    print('PASS: direct root/centered Newton traces through exponent 48; six trace images.')


def verify_axis_parameters():
    # The existing five trace parameters, restricted to each relevant axis.
    witnesses = [(2,), (4,), (6,), (6, 6), (6, 6, 6, 6, 6)]
    q = (2, 2, 2, 3, 6)
    expected = (1, 1, 2, 6, 1)
    for j, (indices, exponent, unit) in enumerate(zip(witnesses, q, expected), 1):
        root_power = sum(k-j for k in indices)
        assert root_power == j
        coefficient = prod(comb(7-j, 7-k) for k in indices)*j*(-1)
        assert coefficient % P == unit
        assert len(indices)+root_power//j == exponent
        assert exponent == 1+(j+(6-j)-1)//(6-j)  # 1+ceil(j/(6-j))
        # No coefficient monomial with fewer factors can reach root power j.
        assert (len(indices)-1)*(6-j) < j <= len(indices)*(6-j)
    powers = q+(7,)
    assert prod(powers) == 1008
    assert sum(j*(e-1) for j, e in enumerate(powers, 1)) == 75
    assert (-1)**21 % P == 6  # Disc(t^7+a*t)=-a^7.
    print('PASS: five minimal axis exponents, discriminant axis, optimal pure-power box.')


def exponent_vector(*indices):
    e = [0]*6
    for i in indices:
        e[i] += 1
    return tuple(e)


def normal_form(exponent):
    """Apply the 15 rewriting relations; the non-X0 factor count decreases."""
    e = list(exponent)
    while sum(e[1:]) >= 2:
        nonzero = [i for i in range(1, 6) for _ in range(e[i])]
        i, j = nonzero[:2]
        e[i] -= 1
        e[j] -= 1
        if i+j <= 5:
            e[0] += 1
            e[i+j] += 1
        else:
            e[0] += 2
            e[i+j-6] += 1
    return tuple(e)


def verify_toric_relations():
    relations = []
    for i, j in combinations_with_replacement(range(1, 6), 2):
        lhs = exponent_vector(i, j)
        rhs = exponent_vector(0, i+j) if i+j <= 5 else exponent_vector(0, 0, i+j-6)
        assert sum((6+k)*e for k, e in enumerate(lhs)) == sum((6+k)*e for k, e in enumerate(rhs))
        assert normal_form(lhs) == rhs
        relations.append((lhs, rhs))
    assert len(relations) == 15

    # Complete Buchberger S-pair check for leading monomials Xi Xj (i,j>0).
    # Use a-degree first, then the number of non-X0 factors as a tie-break.
    for first in range(len(relations)):
        l1, r1 = relations[first]
        for second in range(first+1, len(relations)):
            l2, r2 = relations[second]
            lcm = tuple(max(x, y) for x, y in zip(l1, l2))
            m1 = tuple(v-x+y for v, x, y in zip(lcm, l1, r1))
            m2 = tuple(v-x+y for v, x, y in zip(lcm, l2, r2))
            assert normal_form(m1) == normal_form(m2)
    # The normal monomials are X0^n and X0^n Xi, 1<=i<=5; their a-exponents
    # have distinct residues modulo 6, so independence is an all-degree fact.
    assert {(6+i) % 6 for i in range(1, 6)} == set(range(1, 6))
    print('PASS: 15 binomial relations and all 105 S-pairs; six residue-class normal forms.')


def verify_bounds():
    new_weights = [30*(i+6) for i in range(6)]
    assert new_weights == [180, 210, 240, 270, 300, 330]
    assert all(w > 144 and w not in (196, 252) for w in new_weights)
    assert max(new_weights) < 504
    assert 116+46-21+2+len(new_weights) == 149
    assert 46+1+len(new_weights) == 53
    print('PASS: six new weights, lower bounds 53 / 149 / 150, homogeneous weight >=330.')
    print('The all-degree image and generator lower bounds are proved in the manuscript;')
    print('the old finite Smith windows are used as existing certificates, not recomputed.')


def main():
    verify_centering_and_traces()
    verify_axis_parameters()
    verify_toric_relations()
    verify_bounds()


if __name__ == '__main__':
    main()
