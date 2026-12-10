#!/usr/bin/env python3
r"""Exact complete pure-septic saturation windows and indecomposable lattices.

All degrees through --limit are closed under products at every stage.
The default window is 24 (weight144). No finite window proves a global
stopping claim. The old H90 certificate is retained together with H108 and H144
and the order343 class in weight36. Only the standard library is needed.
"""
from fractions import Fraction as Q
from math import comb
from e12_lattice import LatticeArithmetic

P, LIMIT = 7, 15
L = LatticeArithmetic(7, P, LIMIT)
add = L.add
algebra_closure = L.algebra_closure
basis_of = L.basis_of
constant = L.constant
insert = L.insert
member = L.member
multiply = L.multiply
one_division = L.one_division
power = L.power
residue = L.residue
scale = L.scale
valuation = L.valuation
variable = L.variable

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


def expected_ranks(limit):
    ranks = [1] + [0] * limit
    for j in range(2, 8):
        for d in range(j, limit + 1):
            ranks[d] += ranks[d - j]
    return ranks


def saturation_window(limit):
    global LIMIT
    LIMIT = limit
    L.LIMIT = limit
    ranks = expected_ranks(limit)
    components, snapshots, history = algebra_closure(initial), {}, []
    for stage in range(30):
        assert all(len(components[d]) == ranks[d] for d in components)
        divided = {d: one_division(components[d]) for d in range(1, limit + 1)}
        kernels = {d: len(divided[d]) - len(components[d]) for d in divided}
        history.append(kernels)
        if stage in (7, 8, 9, 10):
            snapshots[stage] = components
        print('stage', stage, 'nonzero kernels',
              {d: n for d, n in kernels.items() if n}, flush=True)
        if not any(kernels.values()):
            return components, snapshots, history
        components = algebra_closure(divided)
    raise AssertionError('The requested window did not stabilize in 30 stages.')


def newton_sums(limit):
    result = [constant(7)]
    for degree in range(1, limit + 1):
        p = {}
        for j in range(1, min(degree, 7) + 1):
            term = (multiply(coefficients[7 - j], result[degree - j])
                    if j < degree else scale(coefficients[7 - j], Q(degree)))
            p = add(p, term, Q(-1))
        result.append(p)
    return result


def root_star(a, b, newton):
    result = {}
    for i in range(a + 1):
        for j in range(b + 1):
            term = multiply(multiply(newton[a + b - i - j], newton[i]), newton[j])
            result = add(result, term, Q((-1) ** (i + j) * comb(a, i) * comb(b, j)))
    assert all(x.denominator == 1 for x in result.values())
    assert not translation_derivative(result)
    return result


def indecomposables(components, degree):
    decomposables = {}
    for d in range(1, degree // 2 + 1):
        for p in components[d]:
            for q in components[degree - d]:
                insert(decomposables, multiply(p, q))
    free_rank = len(components[degree]) - len(decomposables)
    successive, kernels = decomposables, []
    for _ in range(30):
        divided = one_division(list(successive.values()))
        kernels.append(len(divided) - len(successive))
        if not kernels[-1]:
            break
        successive = basis_of(divided)
    else:
        raise AssertionError('The decomposable lattice did not stabilize.')
    assert all(a >= b for a, b in zip(kernels, kernels[1:]))
    assert all(member(basis_of(components[degree]), p) for p in successive.values())
    if not free_rank:
        assert all(member(successive, p) for p in components[degree])
    exponents = tuple(sum(n > j for n in kernels) for j in range(kernels[0]))
    return free_rank, exponents, decomposables


# Q(R^g)_{6d} = B^free plus the displayed B/(7^e) summands.
EXPECTED_SMITH = {
    2: (1, ()), 3: (1, ()), 4: (1, ()), 5: (1, ()),
    6: (1, (3,)), 7: (1, (1,)), 8: (0, (3,)),
    9: (0, (3, 1)), 10: (0, (3, 2)), 11: (0, (2, 1)),
    12: (0, (3, 2)), 13: (0, (2, 1)), 14: (0, (2, 2)),
    15: (0, (2, 1, 1)), 16: (0, (2, 1)), 17: (0, (1, 1, 1)),
    18: (0, (2, 1)), 19: (0, (2, 1, 1)), 20: (0, (2, 1)),
    21: (0, (2, 1, 1)), 22: (0, (2, 1)),
    23: (0, (1, 1, 1)), 24: (0, (2, 1)),
}


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=24)
    args = parser.parse_args()
    assert args.limit >= 18
    assert all(not translation_derivative(p) for ps in initial.values() for p in ps)
    components, stages, history = saturation_window(args.limit)
    assert [r[15] for r in history[:9]] == [25, 25, 22, 18, 12, 6, 4, 1, 0]
    assert [r[18] for r in history[:10]] == [46, 46, 42, 35, 23, 14, 10, 1, 1, 0]
    assert all(history[7][d] == 0 for d in range(1, 15))
    assert all(history[8][d] == 0 for d in range(1, 18))
    assert all(history[9][d] == 0 for d in range(1, min(args.limit, 23) + 1))
    if args.limit >= 24:
        assert [r[24] for r in history[:11]] == [114, 114, 108, 96, 70, 44, 35, 4, 3, 1, 0]
        assert all(history[10][d] == 0 for d in range(1, 25))
    newton = newton_sums(min(args.limit, 24))
    H90, H108 = root_star(3, 12, newton), root_star(6, 12, newton)
    examples = [
        (15, 7, H90, (0, 0, 1, 3, 0, 0, 0), 25203),
        (18, 8, H108, (0, 0, 0, 2, 2, 0, 0), -2386047),
    ]
    if args.limit >= 24:
        H144 = root_star(12, 12, newton)
        examples.append((24, 9, H144, (0, 0, 0, 1, 4, 0, 0), -195468096))
    for degree, stage, H, monomial, coefficient in examples:
        old, new = basis_of(stages[stage][degree]), basis_of(stages[stage + 1][degree])
        assert H[monomial] == coefficient and residue(H[monomial])
        assert all(not residue(p.get(monomial, Q(0))) for p in old.values())
        assert not member(old, H) and member(old, scale(H, Q(7)))
        assert member(new, H)
    smith, decs = {}, {}
    for d in range(2, args.limit + 1):
        free, exponents, decs[d] = indecomposables(components, d)
        smith[d] = free, exponents
        if d in EXPECTED_SMITH:
            assert smith[d] == EXPECTED_SMITH[d]
        print('Q degree', d, 'free rank', free, '7-exponents', exponents, flush=True)
    for degree, _, H, _, _ in examples:
        assert not member(decs[degree], H)
        assert not member(decs[degree], scale(H, Q(7)))
        assert member(decs[degree], scale(H, Q(49)))
    q2, q3, q4 = (initial[d][0] for d in (2, 3, 4))
    I4 = scale(add(scale(power(q2, 2), Q(5)), scale(q4, Q(3))), Q(1, 49))
    F36 = scale(add(add(scale(power(q2, 3), Q(20)), scale(power(q3, 2), Q(9))),
                    scale(multiply(q2, q4), Q(-8))), Q(1, 343))
    assert all(a.denominator == 1 for a in F36.values())
    assert not translation_derivative(F36)
    low_decomposables = basis_of([power(q2, 3), power(q3, 2), multiply(q2, I4)])
    assert all(member(low_decomposables, p) for p in decs[6].values())
    assert all(member(decs[6], p) for p in low_decomposables.values())
    for i in range(3):
        assert not member(low_decomposables, scale(F36, Q(7 ** i)))
    assert member(low_decomposables, scale(F36, Q(343)))
    count = sum(free + len(exponents) for free, exponents in smith.values())
    if args.limit == 21:
        assert count == 39
    if args.limit == 24:
        assert count == 46
    print('PASS: intrinsic saturation and Smith forms through degree', args.limit)
    print('PASS: the root sums first appear in the indicated saturation stages.')
    print('PASS: the explicit weight36 class has indecomposable order343.')
    print('Pure-septic mod7 indecomposable directions in this window:', count)
    print('No global stopping bound or full presentation is asserted.')


if __name__ == '__main__':
    main()


