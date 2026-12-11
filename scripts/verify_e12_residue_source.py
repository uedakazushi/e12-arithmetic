#!/usr/bin/env python3
"""Exact certificates for the residue conductor and finite generating source.

The residue functional on a monic septic algebra is coefficient of t**6 in
the remainder.  Its trace identity, integral central rescaling, and the full
315 by 98 source bounds are checked here.  The equality of its image with the
lifted conductor uses the manuscript's transfer theorem and the independently
certified im(partial**6)=ker(pi), not a finite-degree extrapolation.

Python 3 and SymPy suffice.  No list of 30833 large expanded polynomials is
stored.  Their coefficients are specified by the monic inverse recurrence.
The exponent 83 is sharp for the displayed source relative to A0; this does
not assert that the saturation algorithm first stops at step 83.
"""
from itertools import product
from math import comb

import sympy as sp

from verify_e12_trace_reduction import ROOT_STAIRCASE, root_degree


def monic_trace_duality():
    t = sp.Symbol('t')
    b = sp.symbols('b0:7')
    g = t**7 + sum(b[i]*t**i for i in range(7))
    # lambda(t**n)=[t^-1]t**n/g; only n<=12 is needed for the
    # entire multiplication pairing and for Tr=lambda(g' dot) on a basis.
    eta = [sp.Integer(1)]
    for n in range(1, 7):
        eta.append(sp.expand(-sum(b[7-j]*eta[n-j]
                                  for j in range(1, min(7, n)+1))))

    def lam(n):
        return eta[n-6] if n >= 6 else sp.Integer(0)

    reversed_pairing = sp.Matrix(7, 7, lambda i, j: lam(i+6-j))
    assert all(reversed_pairing[i, j] == (1 if i == j else 0)
               for i in range(7) for j in range(i, 7))
    # Reversing seven columns has sign (-1)^21=-1, hence the original
    # residue pairing has determinant -1 over the universal integer ring.
    power_traces = [sp.Integer(7)]
    for n in range(1, 7):
        power_traces.append(sp.expand(-n*b[7-n]-sum(
            b[7-j]*power_traces[n-j] for j in range(1, n))))
    dg = sp.Poly(sp.diff(g, t), t)
    for n in range(7):
        residue = sum(c*lam(m[0]+n) for m, c in dg.terms())
        assert sp.expand(residue-power_traces[n]) == 0
    print('PASS: universal rank-seven residue pairing, determinant -1; '
          'Tr(q)=lambda(g\' q) on a full basis.')


def centered_rescaling():
    z, x = sp.symbols('z x')
    G = sp.symbols('G2:8')
    F = sp.symbols('F0:5')
    gcenter = x**7 + sum(G[j-2]*x**(7-j)/sp.Integer(7)**(j-1)
                        for j in range(2, 7)) + G[5]/sp.Integer(7)**7
    normalized = z**7 + 7*sum(G[j-2]*z**(7-j) for j in range(2, 7)) + G[5]
    assert sp.expand(7**7*gcenter.subs(x, z/7)-normalized) == 0
    shifted = sp.Poly(sp.expand(gcenter.subs(x, x+z/7)), x)
    for j in range(1, 7):
        Cj = sp.Rational(comb(7, j), 7)*z**j + sum(
            comb(7-l, j-l)*G[l-2]*z**(j-l) for l in range(2, j+1))
        assert sp.expand(7**(j-1)*shifted.nth(7-j)-Cj) == 0
        assert all(c.is_Integer for _, c in sp.Poly(Cj, z, *G).terms())
    fcenter = sum(F[i]*x**i/sp.Integer(7)**(4-i) for i in range(5))
    fshifted = sp.Poly(sp.expand(fcenter.subs(x, x+z/7)), x)
    for ell in range(5):
        Ul = sum(comb(i, ell)*F[i]*z**(i-ell) for i in range(ell, 5))
        assert sp.expand(7**(4-ell)*fshifted.nth(ell)-Ul) == 0
    print('PASS: integral normalized C_j and U_l; '
          'g(t)=7^-7 ghat(7t+b6), residue scaling factor 7^(6-s).')


def source_bounds():
    quartic = [(bb, cc, dd, ee)
               for bb, cc, limit in ((0, 0, 5), (0, 1, 3),
                                      (1, 0, 2), (1, 1, 0))
               for dd in range(limit+1) for ee in range(7)]
    assert len(ROOT_STAIRCASE) == 315 and len(quartic) == 98
    data = []
    for e in ROOT_STAIRCASE:
        dg = root_degree(e)
        sg = sum(j*v for j, v in enumerate(e))
        for bb, cc, dd, ee in quartic:
            m = bb+cc+dd+ee
            df = bb+2*cc+3*dd+4*ee
            data.append((m, dg+df, sg+df))
    assert len(data) == 30870
    assert sum(d < 6 for m, d, s in data) == 34
    assert sum(m == 0 and d == 6 for m, d, s in data) == 3
    positive = [(m, d, s) for m, d, s in data
                if d >= 6 and (m > 0 or d > 6)]
    assert len(positive) == 30833
    assert max(d-6 for m, d, s in positive) == 94
    assert max(4*m+6*(d-6) for m, d, s in positive) == 608
    assert max(max(0, s-6) for m, d, s in positive) == 83
    # Twenty-four parameters and eleven initial centered coefficients.
    assert len(positive)+24+11 == 30868
    assert max(root_degree(e)-6 for e in ROOT_STAIRCASE) == 55
    assert max(sum(j*v for j, v in enumerate(e))-6 for e in ROOT_STAIRCASE) == 44
    print('PASS: 30833 positive residue candidates; 30868 indexed algebra '
          'candidates including parameters; weight<=608, exponent<=83.')
    print('PASS: pure-septic residue bounds root-degree<=55, weight<=330, '
          'denominator exponent<=44.')


def multiply(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] = (out[i+j]+x*y) % 7
    return out


def power(a, n):
    out = [1]
    for _ in range(n):
        out = multiply(out, a)
    return out


def residue_mod_z7_plus_one(a):
    # Independent monic reduction in F7[z]/(z^7+1).
    reduced = list(a)
    for i in range(len(reduced)-1, 6, -1):
        reduced[i-7] = (reduced[i-7]-reduced[i]) % 7
        reduced[i] = 0
    return reduced[6] % 7 if len(reduced) > 6 else 0


def sharp_source_denominators():
    # Specialize G5=G7=F4=1, all other G/F=0.  Then ghat=z^7+7z^2+1,
    # C5=3z^5+1, C6=z^6+2z, U1=4z^3, U0=z^4.
    qg = multiply(power([1, 0, 0, 0, 0, 3], 5),
                  power([0, 2, 0, 0, 0, 0, 1], 6))
    qf = multiply(power([0, 0, 0, 4], 5), power([0, 0, 0, 0, 1], 6))
    assert residue_mod_z7_plus_one(qg) == 6
    assert residue_mod_z7_plus_one(multiply(qg, qf)) == 2
    assert (0, 0, 0, 0, 5, 6) in ROOT_STAIRCASE
    # A nonzero reduction of 7^83 lambda(c5^5 c6^6 u1^5 u0^6)
    # prevents replacing 83 by 82 in this coefficientwise A0 bound.
    print('PASS: explicit denominator witnesses 44 and 83, residues 6 and 2 '
          'modulo seven; these are source bounds, not minimum stopping times.')


def main():
    monic_trace_duality()
    centered_rescaling()
    source_bounds()
    sharp_source_denominators()
    print('Conductor equality and global generation use the all-degree '
          'transfer and finite-module proofs in the manuscript.')


if __name__ == '__main__':
    main()
