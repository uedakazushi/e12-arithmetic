#!/usr/bin/env python3
"""Finite degree bookkeeping for the pure-septic all-relation bound 110.

This is NOT a computation of all defining relations.  The all-degree proof
uses Symonds' invariant-ring regularity theorem, the already proved pure-g
normalization defect, the finite one-root module sources, and the elementary
module-presentation lemmas in the manuscript.  Here the complete finite
source index sets and all numerical degree bounds are checked independently.

The old degree-24 Smith certificate remains a separate computation.  The
bound 110 applies to the defining ideal of the fixed 105-generator family
over B=Z[1/6]; it is not a Groebner-basis bound.  Sharpness of 110 follows
from the separate Artinian-quotient proof in the manuscript; its finite
degree data are checked by verify_e12_relation_obstructions.py.

Dependencies: Python 3, SymPy and python-flint (the latter is imported by
verify_e12_pure_g_minimal_generators).  No large expanded polynomial list is
stored or generated.
"""
from collections import Counter
from itertools import product
from math import prod
from time import monotonic

from verify_e12_trace_parameters import POWERS
from verify_e12_trace_reduction import (
    EXTRA_INPUTS, PARAMETER_INPUTS, ROOT_STAIRCASE, root_degree)
from verify_e12_pure_g_minimal_generators import EXPECTED_SELECTED


def multiply_series(a, b):
    result = Counter()
    for i, x in a.items():
        for j, y in b.items():
            result[i+j] += x*y
    return {i: x for i, x in result.items() if x}


def main():
    start = monotonic()
    parameters = tuple(map(root_degree, PARAMETER_INPUTS)) + (42,)
    extras = tuple(map(root_degree, EXTRA_INPUTS))
    assert parameters == (2, 4, 6, 12, 30, 42)
    assert extras == (6, 8, 9, 10, 14, 15, 16, 18, 22, 24)
    assert len(parameters) == 6 and len(extras) == 10

    box = tuple(product(*(range(n) for n in POWERS)))
    assert len(box) == prod(POWERS) == 1008
    assert len(ROOT_STAIRCASE) == 315
    assert set(ROOT_STAIRCASE) <= set(box)
    box_top = max(map(root_degree, box))
    staircase_top = max(map(root_degree, ROOT_STAIRCASE))
    assert (box_top, staircase_top) == (75, 61)

    # lambda lowers root degree by six.  The unit is adjoined to the
    # resulting module generators separately.  Terms of negative degree
    # are zero, and degree-zero terms do not increase either bound.
    source_P = [max(0, root_degree(e)-6) for e in box]
    source_Q = [max(0, root_degree(e)-6) for e in ROOT_STAIRCASE]
    assert (max(source_P), max(source_Q)) == (69, 55)
    generator_degrees = [d for d, _ in EXPECTED_SELECTED]
    assert len(generator_degrees) == 105
    assert max(generator_degrees) == 55
    replaced = {(0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 0, 1)}
    trace_sources = []
    for degree, label in EXPECTED_SELECTED:
        if isinstance(label, tuple) and label not in replaced:
            source = label[:-1] + (label[-1]+1,)
            assert source in ROOT_STAIRCASE
            assert root_degree(source)-6 == degree
            trace_sources.append(source)
    assert len(trace_sources) == 101
    # The two extra residue terms in the elementary P-linear expressions
    # for Theta4 and Theta6 lie in the same source.
    assert (1, 0, 1, 0, 0, 1) in ROOT_STAIRCASE
    assert (1, 0, 0, 0, 1, 1) in ROOT_STAIRCASE

    # C^g/(R^g/7) = k[Delta]c, deg Delta=42, deg c=1.
    # Its only nonzero local cohomology has top degree 1-42=-41.
    defect_reg = 1-42+1
    invariant_reg_bound = 0  # Symonds, Theorem 0.1; not computed here.
    special_fibre_reg_bound = max(invariant_reg_bound, defect_reg+1)
    assert (defect_reg, special_fibre_reg_bound) == (-40, 0)

    sigma = sum(d-1 for d in parameters)
    P_relation_bound = special_fibre_reg_bound + sigma + 1
    assert (sigma, P_relation_bound) == (90, 91)
    # Changing from a minimal P-module source to the displayed finite
    # source can only add trivial relations of degrees at most 69.
    P_displayed_relation_bound = max(P_relation_bound, max(source_P))
    # Adjoining the ten coefficient variables gives their action relations.
    Q_relation_bound = max(P_displayed_relation_bound,
                           max(source_P)+max(extras))
    # Minimal homogeneous cancellation, then the 315-source change, adds
    # trivial relations of degrees at most 55, so this bound is unchanged.
    Q_displayed_relation_bound = max(Q_relation_bound, max(source_Q))
    algebra_bound = max(Q_displayed_relation_bound,
                        max(generator_degrees)+max(source_Q))
    assert (P_displayed_relation_bound, Q_relation_bound,
            Q_displayed_relation_bound, algebra_bound) == (91, 93, 93, 110)

    # Rational Hilbert numerator over the six parameter variables.  This
    # identity is only a useful numerical fingerprint: a positive numerator
    # does NOT prove freeness over the integral or special-fibre ring.
    numerator = {0: 1}
    for step, count in ((3, 4), (5, 6), (7, 6)):
        numerator = multiply_series(numerator, {step*j: 1 for j in range(count)})
    left = numerator
    for degree in range(2, 8):
        left = multiply_series(left, {0: 1, degree: -1})
    right = {0: 1}
    for degree in parameters:
        right = multiply_series(right, {0: 1, degree: -1})
    assert left == right
    assert sum(numerator.values()) == 144
    assert max(numerator) == 69

    print('PASS: complete one-root sources: 1008 / 315, top degrees 75 / 61.')
    print('PASS: residue module-source top degrees 69 / 55; 105 algebra '
          'generators, top degree 55.')
    print('PASS: all 101 trace generators, and both adjusted-generator '
          'residue terms, use the 315 staircase.')
    print('PASS: parameter sigma 90; module-relation bounds 91 / 93; '
          'all-relation root bound 110, modular weight bound 660.')
    print('PASS: six-parameter rational Hilbert numerator, rank 144, top '
          'degree 69; no freeness conclusion is inferred.')
    print('The all-degree bound and its B-descent require the manuscript '
          'proof; complete relation coefficients have NOT been computed.')
    print('seconds', round(monotonic()-start, 4))


if __name__ == '__main__':
    main()
