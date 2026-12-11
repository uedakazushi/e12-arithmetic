#!/usr/bin/env python3
"""Exact pure-septic invariant-ideal and denominator certificates.

The manuscript proves that a finite staircase generates the one-root ring
over the enlarged invariant subalgebra; freeness and minimality are not
asserted.  This script computes the complete mod-seven input polynomials,
their Groebner basis, all S-pairs, and the finite staircase.  It separately
checks the seven-adic trace denominator estimate and low integral identities.
Only SymPy and the existing small trace-polynomial implementation are used.
"""
from itertools import combinations, product
from math import comb

import sympy as sp
from sympy.polys.orderings import MonomialOrder

import verify_e12_trace_parameters as old


class WeightedReverseLex(MonomialOrder):
    alias = "weighted_reverse_lex"
    is_global = True

    def __call__(self, monomial):
        return (root_degree(monomial), tuple(-a for a in monomial))


def root_degree(e):
    return sum((j + 1) * a for j, a in enumerate(e))


def denominator_bound(e):
    return max(0, sum(j * a for j, a in enumerate(e)) - 1)


X = sp.symbols("c1:7")
ORDER = WeightedReverseLex()
PARAMETER_INPUTS = (
    (0, 1, 0, 0, 0, 0),  # H1 = tr(c2)
    (0, 0, 0, 1, 0, 0),  # H2 = tr(c4)
    (0, 0, 0, 0, 0, 1),  # H3 = tr(c6)
    (0, 0, 0, 0, 0, 2),  # H4 = tr(c6^2)
    (0, 0, 0, 0, 0, 5),  # H5 = tr(c6^5)
)
EXTRA_INPUTS = (
    (0, 1, 0, 1, 0, 0),
    (0, 0, 0, 2, 0, 0),
    (0, 0, 0, 1, 1, 0),
    (0, 0, 0, 0, 2, 0),
    (0, 0, 0, 1, 2, 0),
    (0, 0, 0, 0, 3, 0),
    (0, 0, 0, 0, 2, 1),
    (0, 0, 0, 0, 0, 3),
    (0, 0, 0, 0, 2, 2),
    (0, 0, 0, 0, 0, 4),
)
c1, c2, c3, c4, c5, c6 = X
EXPECTED_GROEBNER = (
    c6**7, c5**6, c3*c5**5, c1*c5**5, c4*c5**4,
    c3*c4*c5**3, c2*c5**4,
    c2*c4*c5**3 - 3*c1*c5**4,
    c1*c4*c5**3, c4**2*c5**2 - 2*c3*c5**3,
    c1*c2*c5**3, c3*c4**2*c5 + 2*c1*c5**3,
    c2*c3*c5**2 + 2*c1*c4*c5**2,
    c1*c4**2*c5, c1*c3*c5**2,
    c4**3 + 3*c3*c4*c5 + 3*c2*c5**2,
    c1*c2*c4*c5,
    c2*c4**2 + 2*c2*c3*c5 - 2*c1*c4*c5,
    c2*c3*c4 + 2*c1*c4**2 - 3*c1*c3*c5,
    c1*c3*c4 + 2*c1*c2*c5,
    c3**2 + c2*c4 - 2*c1*c5,
    c1*c2*c3, c2**2 - c1*c3, c1**2,
)
LEADING_EXPONENTS = tuple(
    sp.Poly(f, *X, modulus=7).monoms(order=ORDER)[0]
    for f in EXPECTED_GROEBNER)
ROOT_STAIRCASE = tuple(
    e for e in product(*(range(n) for n in old.POWERS))
    if not any(all(x >= y for x, y in zip(e, m))
               for m in LEADING_EXPONENTS))


def trace_inputs():
    newton, coeff = old.newton(30)
    centered = [old.centered_coefficient(j, coeff) for j in range(1, 7)]
    powers = [[old.t_power(centered[j], n) for n in range(old.POWERS[j])]
              for j in range(6)]
    answer = []
    for e in PARAMETER_INPUTS + EXTRA_INPUTS:
        f = {0: {old.ZERO: 1}}
        for j, n in enumerate(e):
            f = old.t_multiply(f, powers[j][n])
        h = old.traced(f, newton)
        assert all(root_degree(m) == root_degree(e) for m in h)
        answer.append(sp.Poly.from_dict(h, X, modulus=7).as_expr())
    z = sp.Symbol("z")
    sextic = z**6 + sum(X[j - 1] * z**(6-j) for j in range(1, 7))
    # Disc(z * sextic) = sextic(0)^2 * Disc(sextic), without division.
    delta = X[5]**2 * sp.discriminant(sextic, z)
    return answer, delta


def groebner_staircase(traces, delta, extra_count):
    inputs = traces[:5] + [delta] + traces[5:5 + extra_count]
    gb = sp.groebner(inputs, *X, modulus=7, order=ORDER)
    for f in inputs:
        assert gb.reduce(f)[1] == 0
    leads = [p.monoms(order=ORDER)[0] for p in gb.polys]
    # Independently check Buchberger's criterion for the returned basis.
    for i, j in combinations(range(len(gb.polys)), 2):
        a, b = leads[i], leads[j]
        lcm = tuple(max(x, y) for x, y in zip(a, b))
        ai = sp.prod(x**(l-y) for x, l, y in zip(X, lcm, a))
        aj = sp.prod(x**(l-y) for x, l, y in zip(X, lcm, b))
        pi, pj = gb.polys[i], gb.polys[j]
        ci = int(pi.coeff_monomial(a)) % 7
        cj = int(pj.coeff_monomial(b)) % 7
        s = pow(ci, -1, 7)*ai*pi.as_expr() - pow(cj, -1, 7)*aj*pj.as_expr()
        assert gb.reduce(s)[1] == 0
    box = list(product(*(range(n) for n in old.POWERS)))
    staircase = [e for e in box
                 if not any(all(x >= y for x, y in zip(e, m)) for m in leads)]
    assert all(any(all(x >= y for x, y in zip(tuple(
        old.POWERS[j] if i == j else 0 for i in range(6)), m))
                   for m in leads) for j in range(6))
    print("Extra traces:", extra_count, "Groebner polynomials:", len(gb.polys),
          "S-pairs:", len(gb.polys)*(len(gb.polys)-1)//2, flush=True)
    print("Leading exponents:", leads, flush=True)
    print("Staircase:", len(staircase), "maximum root degree:",
          max(map(root_degree, staircase)), "maximum denominator bound:",
          max(map(denominator_bound, staircase)), flush=True)
    return gb, staircase


def integral_low_identities():
    r = sp.Symbol("r")
    G2, G3, G4, G5, G6, G7 = G = sp.symbols("G2:8")
    coeff = [sp.Integer(1), sp.Integer(0)] + [
        G[k - 2] / sp.Integer(7)**(k - 1 if k < 7 else 7)
        for k in range(2, 8)]
    centered = [sum(comb(7-l, j-l)*coeff[l]*r**(j-l)
                    for l in range(j + 1)) for j in range(1, 7)]
    newton = [sp.Integer(7)]
    for d in range(1, 8):
        newton.append(sp.expand(-sum(coeff[j]*(newton[d-j] if j < d else d)
                                     for j in range(1, d + 1))))

    def tr(*indices):
        f = sp.Poly(sp.prod(centered[j - 1] for j in indices), r)
        return sp.expand(sum(a*newton[m[0]] for m, a in f.terms()))

    identities = [
        G3 + tr(3)/2,
        G4 - 10*G2**2 - 49*tr(4) + 7*tr(1, 3),
        2*G5 - 9*G2*G3 + 49*tr(5),
        18*G6 + 154*G2**3 - 80*G2*G4 - 45*G3**2 + 343*tr(1, 5),
        G7 + 112*G2**2*G3 - 20*G2*G5 - 24*G3*G4 + 2401*tr(1, 6),
        2*tr(1, 2) - 9*tr(3),
        tr(2, 3) - 5*tr(1, 4) + 25*tr(5),
    ]
    assert all(sp.expand(f) == 0 for f in identities)
    print("PASS: five primitive-generator identities and two trace identities.")


def denominator_certificate():
    z = sp.Symbol("z")
    # Specialize G2=G3=G4=G6=0 and G5=G7=1.  The rescaled
    # centered-root polynomial is z^7 + 7*z^2 + 1.
    coeff = [1, 0, 0, 0, 0, 7, 0, 1]
    newton = [7]
    for m in range(1, 76):
        newton.append(-sum(coeff[j]*(newton[m-j] if j < m else m)
                           for j in range(1, min(7, m) + 1)))
    assert all(x % 7 == 0 for x in newton)
    C = [sp.Poly(comb(7, j)//7*z**j +
                 (comb(2, j-5)*z**(j-5) if j >= 5 else 0), z)
         for j in range(1, 7)]
    for e in ((0, 0, 0, 0, 5, 6),):
        f = sp.Poly(1, z)
        for c, n in zip(C, e):
            f *= c**n
        trace = sum(int(a)*newton[m[0]] for m, a in f.terms())
        assert trace % 7 == 0 and trace // 7 % 7 == 1
        assert denominator_bound(e) == 49
        assert e in ROOT_STAIRCASE
    print("PASS: denominator bound 49 is attained by tr(c5^5*c6^6).")


def main():
    traces, delta = trace_inputs()
    gb, staircase = groebner_staircase(traces, delta, 10)
    assert tuple(p.as_expr() for p in gb.polys) == EXPECTED_GROEBNER
    assert tuple(staircase) == ROOT_STAIRCASE
    assert len(staircase) == 315
    assert max(map(root_degree, staircase)) == 61
    assert max(map(denominator_bound, staircase)) == 49
    assert all(e in staircase for e in PARAMETER_INPUTS + EXTRA_INPUTS)
    excluded = {(0, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0),
                (1, 1, 0, 0, 0, 0), (0, 1, 1, 0, 0, 0)}
    assert excluded.issubset(set(staircase))
    assert len(set(staircase) - excluded) + 2 == 313
    print("PASS: 315 standard monomials and 313 global algebra candidates.")
    integral_low_identities()
    denominator_certificate()
    print("PASS: exact invariant-ideal and denominator certificates.")
    print("Module generation and all-degree saturation bounds use the manuscript proof;")
    print("no freeness, minimality, or all relations of the invariant ring is asserted.")


if __name__ == "__main__":
    main()
