#!/usr/bin/env python3
"""Exact certificate: A7 != R, and pure-septic indecomposables in weight 90.

Only Python's standard library is used.  All arithmetic is exact over Z_(7)
or F_7.  The whole downward-closed pure-septic degree window 0 <= d <= 15
is computed, including multiplication closure at every stage.  This proves
the claimed finite-degree statements, not a full presentation or stopping
bound for R.  The accompanying Japanese proof explains why this window is
the restriction of the intrinsic full saturation algorithm.
"""
from fractions import Fraction as Q
from math import comb

P, LIMIT = 7, 15
ZERO = (0,) * 7


def constant(a):
    return {ZERO: Q(a)} if a else {}


def variable(i):
    m = list(ZERO)
    m[i] = 1
    return {tuple(m): Q(1)}


def add(p, q, scalar=Q(1)):
    result = p.copy()
    for m, a in q.items():
        value = result.get(m, 0) + scalar * a
        if value:
            result[m] = value
        elif m in result:
            del result[m]
    return result


def scale(p, scalar):
    return {m: scalar * a for m, a in p.items() if scalar * a}


def multiply(p, q):
    result = {}
    for m, a in p.items():
        for n, b in q.items():
            exponent = tuple(x + y for x, y in zip(m, n))
            result[exponent] = result.get(exponent, 0) + a * b
    return {m: a for m, a in result.items() if a}


def power(p, n):
    result = constant(1)
    for _ in range(n):
        result = multiply(result, p)
    return result


def valuation(a):
    assert a
    n, d, result = a.numerator, a.denominator, 0
    while n % P == 0:
        n //= P
        result += 1
    while d % P == 0:
        d //= P
        result -= 1
    return result


def residue(a):
    assert a.denominator % P
    return a.numerator % P * pow(a.denominator % P, -1, P) % P


def insert(basis, polynomial):
    """Preserve the Z_(7)-span, using column operations and pivot swaps."""
    p = polynomial.copy()
    while p:
        m = min(p)
        if m not in basis:
            basis[m] = p
            return
        old = basis[m]
        if valuation(p[m]) < valuation(old[m]):
            basis[m], p = p, old
            old = basis[m]
        quotient = p[m] / old[m]
        assert quotient.denominator % P
        p = add(p, old, -quotient)


def member(basis, polynomial):
    p = polynomial.copy()
    while p:
        m = min(p)
        if m not in basis or valuation(p[m]) < valuation(basis[m][m]):
            return False
        p = add(p, basis[m], -p[m] / basis[m][m])
    return True


def basis_of(polynomials):
    basis = {}
    for p in polynomials:
        insert(basis, p)
    return basis


def one_division(polynomials):
    """A basis of M plus lifts of ker(M/7M -> S/7S), divided by seven."""
    echelon, relations = {}, []
    for j, p in enumerate(polynomials):
        vector = {m: residue(a) for m, a in p.items() if residue(a)}
        relation = {j: 1}
        while vector:
            pivot = min(vector)
            if pivot not in echelon:
                factor = pow(vector[pivot], -1, P)
                vector = {m: a * factor % P for m, a in vector.items()}
                relation = {i: a * factor % P for i, a in relation.items()}
                echelon[pivot] = vector, relation
                break
            old, old_relation = echelon[pivot]
            factor = vector[pivot]
            for data, previous in ((vector, old), (relation, old_relation)):
                for m, a in previous.items():
                    value = (data.get(m, 0) - factor * a) % P
                    if value:
                        data[m] = value
                    elif m in data:
                        del data[m]
        if not vector:
            relations.append(relation)
    result = list(polynomials)
    for relation in relations:
        p = {}
        for j, a in relation.items():
            p = add(p, polynomials[j], Q(a))
        assert p  # the input is a Q-linearly independent lattice basis
        assert all(valuation(a) >= 1 for a in p.values())
        result.append(scale(p, Q(1, P)))
    return result


def algebra_closure(candidates):
    """Exact algebra closure in every degree <= LIMIT, in increasing order."""
    components, generators = {0: [constant(1)]}, []
    for degree in range(1, LIMIT + 1):
        basis = {}
        for generator_degree, generator in generators:
            for old in components[degree - generator_degree]:
                insert(basis, multiply(generator, old))
        for p in candidates.get(degree, []):
            if not member(basis, p):
                generators.append((degree, p))
                insert(basis, p)
        components[degree] = list(basis.values())
    return components


# Variables are b6,b5,b4,b3,b2,b1,b0, of translation degrees 1,...,7.
variables = [variable(i) for i in range(7)]
coefficients = [variables[6 - j] for j in range(7)] + [constant(1)]
c = variables[0]
initial = {}
for j in range(6):
    p = {}
    for k in range(j, 8):
        factor = Q(comb(k, j) * (-1) ** (k - j) * 7 ** (7 - k))
        p = add(p, multiply(coefficients[k], power(c, k - j)), factor)
    if j:
        p = scale(p, Q(1, 7))
    initial[7 - j] = [p]


def translation_derivative(p):
    result = {}
    for m, a in p.items():
        for i, exponent in enumerate(m):
            if not exponent:
                continue
            n = list(m)
            n[i] -= 1
            derivative = constant(7) if i == 0 else scale(variables[i - 1], Q(7 - i))
            result = add(result, multiply({tuple(n): a * exponent}, derivative))
    return result


assert all(not translation_derivative(p) for ps in initial.values() for p in ps)
components = algebra_closure(initial)
expected_kernel_dimensions = [25, 25, 22, 18, 12, 6, 4, 1, 0]
stage7 = None
for stage, expected in enumerate(expected_kernel_dimensions):
    assert len(components[15]) == 26
    divided = {d: one_division(components[d]) for d in range(1, LIMIT + 1)}
    dimensions = {d: len(divided[d]) - len(components[d]) for d in divided}
    assert dimensions[15] == expected
    if stage == 7:
        assert all(dimensions[d] == 0 for d in range(1, 15))
        stage7 = basis_of(components[15])
    if stage == 8:
        assert all(dimensions[d] == 0 for d in dimensions)
        break
    components = algebra_closure(divided)

# Newton sums p_m = sum r_i^m, with p_0 = 7.
newton = [constant(7)]
for degree in range(1, 16):
    p = {}
    for j in range(1, min(degree, 7) + 1):
        term = (multiply(coefficients[7 - j], newton[degree - j])
                if j < degree else scale(coefficients[7 - j], Q(degree)))
        p = add(p, term, Q(-1))
    newton.append(p)

# H90 = sum_{i,j,k} (r_i-r_j)^3 (r_i-r_k)^12.
H90 = {}
for i in range(4):
    for j in range(13):
        term = multiply(multiply(newton[15 - i - j], newton[i]), newton[j])
        H90 = add(H90, term, Q((-1) ** (i + j) * comb(3, i) * comb(12, j)))
assert all(a.denominator == 1 for a in H90.values())
assert not translation_derivative(H90)
assert all(sum((i + 1) * e for i, e in enumerate(m)) == 15 for m in H90)
functional_monomial = (0, 0, 1, 3, 0, 0, 0)  # b4*b3^3
assert H90[functional_monomial] == 25203
assert all(residue(p.get(functional_monomial, Q(0))) == 0 for p in stage7.values())
assert residue(H90[functional_monomial]) == 3
assert not member(stage7, H90)
assert member(stage7, scale(H90, Q(7)))
stage8 = basis_of(components[15])
assert member(stage8, H90)

# The decomposable lattice uses the now fully computed lower invariant pieces.
decomposables = {}
for d in range(1, 8):
    for p in components[d]:
        for q in components[15 - d]:
            insert(decomposables, multiply(p, q))
assert len(decomposables) == 26
assert not member(decomposables, H90)
assert not member(decomposables, scale(H90, Q(7)))
assert member(decomposables, scale(H90, Q(49)))
successive = decomposables
for expected in (3, 1, 0):
    divided = one_division(list(successive.values()))
    assert len(divided) - len(successive) == expected
    successive = basis_of(divided)
assert all(member(successive, p) for p in stage8.values())
assert all(member(stage8, p) for p in successive.values())

print('PASS: all pure-septic components of degrees <=15 are computed intrinsically.')
print('PASS: degree15 has rank26 and mod7 kernel dimensions 25,25,22,18,12,6,4,1,0.')
print('PASS: A7 is saturated through degree14; A8 is saturated through degree15.')
print('PASS: [b4*b3^3] annihilates A7 modulo7, and takes H90 to25203=3 modulo7.')
print('PASS: H90 is integral and translation-invariant, belongs to A8, and not A7.')
print('PASS: R^g_90/(A7)^g_90 = B/(7), generated by H90.')
print('PASS: Q(R^g)_90 = B/(49) plus two copies of B/(7); H90 has order49.')
print('No claim is made that A8=R or that K3 has been computed in all degrees.')
