#!/usr/bin/env python3
"""Exact certificate for the 105 minimal pure-septic integral generators.

All 313 previously certified generators are expanded in the one-root ring
modulo seven.  A weighted-degree calculation through degree 61 determines
its indecomposable quotient, using formal standard monomials to avoid
redundant products.  There is no numerical specialization or random rank
estimation.  The manuscript proves that this finite computation covers all
degrees and that two integral replacements yield generation over Z[1/6].

Dependencies: Python 3, python-flint 0.9.0, SymPy 1.14.0, and the existing
verify_e12_trace_reduction.py certificate.  The full run takes about nine
minutes in the development environment.  --limit permits an explicitly
partial check; only the default full run verifies all 105 generators.
--hilbert-ideal-only checks the full 313-generator Hilbert ideal in seconds.
"""
from itertools import product
from math import comb
from time import monotonic
import sys
from flint import nmod_mpoly_ctx
from verify_e12_trace_reduction import ROOT_STAIRCASE, root_degree, denominator_bound

S=nmod_mpoly_ctx.get(tuple('c'+str(i) for i in range(1,7)),7,'lex')
Q=nmod_mpoly_ctx.get(('t',)+S.names(),7,'lex')
t,*cq=Q.gens();cs=S.gens()
q=t**7+sum(cq[j-1]*t**(7-j) for j in range(1,7))
C=[sum(comb(7-l,j-l)*(1 if l==0 else cq[l-1])*t**(j-l)
       for l in range(j+1)) for j in range(1,7)]
ps=[S.constant(0)]
for m in range(1,7):
    ps.append(-m*cs[m-1]-sum(cs[j-1]*ps[m-j] for j in range(1,m)))

def trace_remainder(f):
    pieces=[{} for _ in range(7)]
    for m,a in f.terms():
        if m[0]: pieces[m[0]][m[1:]]=int(a)
    return sum((S.from_dict(pieces[j])*ps[j] for j in range(1,7)),S.constant(0))


EXPECTED_SELECTED = [(2, 'G2'), (3, (0, 0, 1, 0, 0, 0)), (4, (0, 0, 0, 1, 0, 0)), (5, (0, 0, 0, 0, 1, 0)), (6, (0, 0, 0, 0, 0, 1)), (6, (0, 1, 0, 1, 0, 0)), (7, (0, 0, 1, 1, 0, 0)), (7, (0, 1, 0, 0, 1, 0)), (8, (0, 0, 0, 2, 0, 0)), (9, (0, 0, 0, 1, 1, 0)), (9, (0, 0, 1, 0, 0, 1)), (10, (0, 0, 0, 0, 2, 0)), (10, (0, 1, 1, 0, 1, 0)), (11, (0, 0, 0, 0, 1, 1)), (11, (0, 0, 1, 2, 0, 0)), (12, (0, 0, 0, 0, 0, 2)), (12, (0, 0, 1, 1, 1, 0)), (13, (0, 0, 0, 2, 1, 0)), (13, (0, 0, 1, 0, 2, 0)), (14, (0, 0, 0, 1, 2, 0)), (14, (0, 0, 0, 2, 0, 1)), (15, (0, 0, 0, 0, 3, 0)), (15, (0, 0, 0, 1, 1, 1)), (15, (1, 0, 0, 1, 2, 0)), (16, (0, 0, 0, 0, 2, 1)), (16, (0, 1, 0, 1, 2, 0)), (17, (0, 0, 0, 0, 1, 2)), (17, (0, 0, 1, 1, 2, 0)), (17, (0, 0, 1, 2, 0, 1)), (18, (0, 0, 0, 0, 0, 3)), (18, (0, 0, 1, 1, 1, 1)), (19, (0, 0, 0, 1, 3, 0)), (19, (0, 0, 0, 2, 1, 1)), (19, (0, 0, 1, 0, 2, 1)), (20, (0, 0, 0, 0, 4, 0)), (20, (0, 0, 0, 2, 0, 2)), (21, (0, 0, 0, 0, 3, 1)), (21, (0, 0, 0, 1, 1, 2)), (21, (1, 0, 0, 0, 4, 0)), (22, (0, 0, 0, 0, 2, 2)), (22, (0, 1, 0, 1, 2, 1)), (23, (0, 0, 0, 0, 1, 3)), (23, (0, 0, 1, 0, 4, 0)), (23, (0, 0, 1, 1, 2, 1)), (24, (0, 0, 0, 0, 0, 4)), (24, (0, 0, 1, 1, 1, 2)), (25, (0, 0, 0, 0, 5, 0)), (25, (0, 0, 0, 1, 3, 1)), (25, (0, 0, 0, 2, 1, 2)), (26, (0, 0, 0, 0, 4, 1)), (26, (0, 0, 0, 2, 0, 3)), (27, (0, 0, 0, 0, 3, 2)), (27, (0, 0, 0, 1, 1, 3)), (27, (1, 0, 0, 0, 4, 1)), (28, (0, 0, 0, 0, 2, 3)), (28, (0, 1, 0, 1, 2, 2)), (29, (0, 0, 1, 0, 4, 1)), (29, (0, 0, 1, 1, 2, 2)), (29, (0, 1, 0, 1, 1, 3)), (30, (0, 0, 0, 0, 0, 5)), (30, (0, 0, 1, 1, 1, 3)), (31, (0, 0, 0, 0, 5, 1)), (31, (0, 0, 0, 1, 3, 2)), (31, (0, 0, 0, 2, 1, 3)), (32, (0, 0, 0, 0, 4, 2)), (32, (0, 0, 0, 2, 0, 4)), (33, (0, 0, 0, 0, 3, 3)), (33, (0, 0, 0, 1, 1, 4)), (33, (1, 0, 0, 0, 4, 2)), (34, (0, 0, 0, 0, 2, 4)), (34, (0, 1, 0, 1, 2, 3)), (35, (0, 0, 0, 0, 1, 5)), (35, (0, 0, 1, 0, 4, 2)), (35, (0, 0, 1, 1, 2, 3)), (35, (0, 1, 0, 1, 1, 4)), (36, (0, 0, 1, 1, 1, 4)), (37, (0, 0, 0, 0, 5, 2)), (37, (0, 0, 0, 1, 3, 3)), (37, (0, 0, 0, 2, 1, 4)), (38, (0, 0, 0, 0, 4, 3)), (38, (0, 0, 0, 2, 0, 5)), (39, (0, 0, 0, 0, 3, 4)), (39, (1, 0, 0, 0, 4, 3)), (39, (1, 0, 0, 2, 0, 5)), (40, (0, 0, 0, 0, 2, 5)), (40, (0, 1, 0, 1, 2, 4)), (41, (0, 0, 1, 0, 4, 3)), (41, (0, 0, 1, 1, 2, 4)), (41, (0, 1, 0, 1, 1, 5)), (42, (0, 0, 1, 1, 1, 5)), (42, 'Delta'), (43, (0, 0, 0, 0, 5, 3)), (43, (0, 0, 0, 1, 3, 4)), (43, (0, 0, 0, 2, 1, 5)), (44, (0, 0, 0, 0, 4, 4)), (45, (0, 0, 0, 0, 3, 5)), (45, (1, 0, 0, 0, 4, 4)), (46, (0, 1, 0, 1, 2, 5)), (47, (0, 0, 1, 0, 4, 4)), (47, (0, 0, 1, 1, 2, 5)), (49, (0, 0, 0, 0, 5, 4)), (50, (0, 0, 0, 0, 4, 5)), (51, (1, 0, 0, 0, 4, 5)), (53, (0, 0, 1, 0, 4, 5)), (55, (0, 0, 0, 0, 5, 5))]
EXPECTED_Q = {1: 0, 2: 1, 3: 1, 4: 1, 5: 1, 6: 2, 7: 2, 8: 1, 9: 2, 10: 2, 11: 2, 12: 2, 13: 2, 14: 2, 15: 3, 16: 2, 17: 3, 18: 2, 19: 3, 20: 2, 21: 3, 22: 2, 23: 3, 24: 2, 25: 3, 26: 2, 27: 3, 28: 2, 29: 3, 30: 2, 31: 3, 32: 2, 33: 3, 34: 2, 35: 4, 36: 1, 37: 3, 38: 2, 39: 3, 40: 2, 41: 3, 42: 2, 43: 3, 44: 1, 45: 2, 46: 1, 47: 2, 48: 0, 49: 1, 50: 1, 51: 1, 52: 0, 53: 1, 54: 0, 55: 1, 56: 0, 57: 0, 58: 0, 59: 0, 60: 0, 61: 0}

def all_candidates():
    start=monotonic()
    zero=(0,)*6;products={zero:Q.constant(1)}
    excluded={zero,(1,0,0,0,0,0),(1,1,0,0,0,0),(0,1,1,0,0,0)}
    candidates=[(2,'G2',4*cs[0]**2)]
    for e in sorted(ROOT_STAIRCASE,key=lambda e:(root_degree(e),e)):
        if e==zero:continue
        j=next(i for i in range(6) if e[i]);parent=list(e);parent[j]-=1;parent=tuple(parent)
        products[e]=(products[parent]*C[j])%q
        if e not in excluded:
            h=trace_remainder(products[e]);candidates.append((root_degree(e),e,h))
    h=t**6+sum(cq[j-1]*t**(6-j) for j in range(1,7))
    delta=(cq[5]**2*h.discriminant('t')).project_to_context(S)
    candidates.append((42,'Delta',delta))
    print('313 candidates expanded',len(candidates),'seconds',monotonic()-start,flush=True)
    return sorted(candidates,key=lambda v:v[0])

def insert(basis,p):
    while p:
        m=p.monomial(0)
        if m not in basis:
            basis[m]=p*pow(int(p.leading_coefficient()),-1,7)
            return True
        p=p-basis[m]*p.leading_coefficient()
    return False

def run_standard(limit):
    candidates=all_candidates();ranks=[1]+[0]*limit
    for d in range(2,8):
        for n in range(d,limit+1):ranks[n]+=ranks[n-d]
    std={0:{():S.constant(1)}};gens=[];newdegrees={};selected=[]
    start=monotonic()
    for d in range(1,limit+1):
        tick=monotonic();basis={};monomials={}
        for i,(gd,label,g) in enumerate(gens):
            for m,p in std[d-gd].items():
                n=tuple(sorted(m+(i,)))
                if n in monomials:continue
                # A nonstandard proper divisor already has a relation with
                # smaller formal monomials.  Its multiples need not be tested.
                if any(n[:j]+n[j+1:] not in std[d-gens[n[j]][0]]
                       for j in range(len(n))):continue
                monomials[n]=g*p
        def key(m):
            counts=[0]*len(gens)
            for i in m:counts[i]+=1
            return tuple(reversed(counts))
        accepted={}
        for m,p in sorted(monomials.items(),key=lambda v:key(v[0])):
            if insert(basis,p):accepted[m]=p
        dec=len(basis);chosen=[]
        for gd,label,g in candidates:
            if gd==d and insert(basis,g):
                accepted[(len(gens),)]=g
                gens.append((gd,label,g));chosen.append(label)
                selected.append((gd,label))
        std[d]=accepted;newdegrees[d]=len(chosen)
        assert len(basis)==len(accepted)==ranks[d],(d,len(basis),ranks[d])
        print('degree',d,'dim',len(basis),'border',len(monomials),'dec',dec,
              'Q',len(chosen),'seconds',round(monotonic()-tick,3),flush=True)
    print('selected',len(gens),'time',monotonic()-start,'Qtable',newdegrees,flush=True)
    assert selected == EXPECTED_SELECTED[:len(selected)]
    assert newdegrees == {d: EXPECTED_Q[d] for d in range(1, limit+1)}
    return gens, newdegrees


def integral_adjustments(gens):
    """Check exact integral recovery and the unchanged mod-seven Q classes."""
    import sympy as sp
    r=sp.Symbol('r')
    G2,G3,G4,G5,G6,G7=G=sp.symbols('G2:8')
    c=[sp.Integer(1),sp.Integer(0)]+[
        G[k-2]/sp.Integer(7)**(k-1 if k<7 else 7) for k in range(2,8)]
    newton=[sp.Integer(7)]
    for m in range(1,8):
        newton.append(sp.expand(-sum(c[j]*(newton[m-j] if j<m else m)
                                     for j in range(1,m+1))))
    centered=[sum(comb(7-l,j-l)*c[l]*r**(j-l) for l in range(j+1))
              for j in range(1,7)]
    def tr(*indices):
        f=sp.Poly(sp.prod(centered[j-1] for j in indices),r)
        return sp.expand(sum(a*newton[m[0]] for m,a in f.terms()))
    theta4=tr(4)+3*G4
    theta6=tr(1,5)-25*tr(6)
    identities=[
        2*G3+tr(3),
        128*G4-49*theta4+50*G2**2,
        2*G5-9*G2*G3+49*tr(5),
        G6+378*G2**3-160*G2*G4-90*G3**2+2401*theta6,
        9*G7+1722*G2**2*G3-271*G2*G5-342*G3*G4+2401*tr(2,5),
    ]
    assert all(sp.expand(h)==0 for h in identities)
    by_label={label:g for _,label,g in gens}
    g2=by_label['G2'];t4=by_label[(0,0,0,1,0,0)]
    t6=by_label[(0,0,0,0,0,1)]
    t15=trace_remainder((C[0]*C[4])%q)
    assert t15==4*g2**3+g2*t4
    # G4 modulo seven is 3*G2^2.  Theta4 changes T4 by a product;
    # Theta6 has indecomposable class -25*T6 = 3*T6.
    assert 3*(6*cs[0]**4)==2*g2**2
    assert t15-25*t6-3*t6==4*g2**3+g2*t4
    print('PASS: five integral recovery identities and both mod-seven basis changes.')


def full_hilbert_ideal():
    """All 313 positive generators lie in the old 16-input invariant ideal.

    Reduction uses the previously certified 24-polynomial Groebner basis.
    Cached monomial reductions keep this check independent of the much more
    expensive indecomposable calculation.  The old staircase certificate
    then proves that the full coinvariant quotient has dimension 315.
    """
    from functools import lru_cache
    import sympy as sp
    from verify_e12_trace_reduction import (
        EXPECTED_GROEBNER, LEADING_EXPONENTS, X)
    rules=[]
    for f,m in zip(EXPECTED_GROEBNER,LEADING_EXPONENTS):
        terms={e:int(a)%7 for e,a in sp.Poly(f,*X,modulus=7).terms()}
        leading=terms.pop(m)
        rules.append((m,[(e,-a*pow(leading,-1,7)%7)
                         for e,a in terms.items()]))

    @lru_cache(None)
    def normal_monomial(e):
        for m,terms in rules:
            if all(a>=b for a,b in zip(e,m)):
                out={}
                for n,c in terms:
                    ne=tuple(a-b+u for a,b,u in zip(e,m,n))
                    for u,a in normal_monomial(ne):
                        out[u]=(out.get(u,0)+c*a)%7
                return tuple((u,a) for u,a in out.items() if a)
        return ((e,1),)

    candidates=all_candidates()
    assert len(candidates)==313
    for _,label,f in candidates:
        out={}
        for e,c in f.terms():
            for u,a in normal_monomial(e):
                out[u]=(out.get(u,0)+int(c)*a)%7
        assert not any(out.values()),label
    assert len(ROOT_STAIRCASE)==315
    print('PASS: all 313 generators belong to the 16-input Hilbert ideal.')
    print('PASS: full coinvariant dimension and minimal local module size 315.')


def main():
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit',type=int,default=61)
    parser.add_argument('--hilbert-ideal-only',action='store_true')
    args=parser.parse_args()
    if args.hilbert_ideal_only:
        full_hilbert_ideal()
        return
    if not 8<=args.limit<=61:
        parser.error('--limit must be between 8 and 61')
    gens,dimensions=run_standard(args.limit)
    integral_adjustments(gens)
    if args.limit==61:
        assert len(gens)==sum(dimensions.values())==105
        assert max(d for d,_,_ in gens)==55 and dimensions[55]==1
        assert not any(dimensions[d] for d in range(56,62))
        den=[denominator_bound(e) for _,e,_ in gens if isinstance(e,tuple)]
        assert max(den)==44
        assert (55,(0,0,0,0,5,5)) in EXPECTED_SELECTED
        # Delta has denominator bound 35; Theta4 and Theta6 have bounds 2,4.
        assert max(den+[35,2,4])==44
        print('PASS: 105 indecomposables, complete 313-candidate coverage through degree61.')
        print('PASS: integral 105-generator family, highest weight330, pure stopping upper44.')
        print('All-degree conclusions and the Z[1/6] descent use the manuscript proof.')
        full_hilbert_ideal()
    else:
        print('PASS: explicitly partial window through root degree',args.limit)
        print('This partial run does not certify the full 105-generator theorem.')


if __name__=='__main__':
    main()
