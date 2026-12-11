#!/usr/bin/env python3
"""Finite data for the sharp degree and high-degree relation obstructions.

The structural arguments are in the manuscript: the six parameters give
Artinian quotients, height bounds the number of their equations, and
flat reduction identifies the mod-seven relation module.  This script
checks all generator selections, degree separations and numerical ranks
used there.  It does not compute the missing relation coefficients or
the exponents of the new 7-primary elementary divisors.

The existing degree-24 Smith calculation and the degree-110 upper-bound
proof are independent inputs; they are not re-proved by this bookkeeping.
"""
from collections import Counter

from verify_e12_pure_g_minimal_generators import EXPECTED_Q, EXPECTED_SELECTED
from verify_e12_pure_g_relations import EXPECTED_SMITH


def main():
    selected = tuple(EXPECTED_SELECTED)
    counts = Counter(d for d, _ in selected)
    assert len(selected) == 105
    assert all(counts[d] == n for d, n in EXPECTED_Q.items())
    free = {d: counts[d] - int(2 <= d <= 7) for d in counts}
    assert all(n >= 0 for n in free.values())
    assert sum(free.values()) == 99

    h5 = (30, (0, 0, 0, 0, 0, 5))
    delta = (42, 'Delta')
    assert h5 in selected and delta in selected
    remaining = tuple(x for x in selected if x[0] >= 24
                      and x not in (h5, delta))
    assert len(remaining) == 59 and min(d for d, _ in remaining) == 24
    # H1,...,H4 have degree below 24, and H5 and H6=Delta are killed
    # explicitly.  Thus every parameter maps to zero in this quotient.
    assert all(d < 24 for d in (2, 4, 6, 12))
    relation_floor = 2 * min(d for d, _ in remaining)
    assert relation_floor == 48
    rational_tail = {d: n for d, n in free.items()
                     if d >= relation_floor and n}
    assert rational_tail == {49: 1, 50: 1, 51: 1, 53: 1, 55: 1}
    new_torsion_lower = len(remaining) - sum(rational_tail.values())
    assert new_torsion_lower == 54

    smith_totals = tuple(sum(row[i] for row in EXPECTED_SMITH.values())
                         for i in range(4))
    assert smith_totals == (40, 109, 56, 6)
    assert max(EXPECTED_SMITH) == 24 < relation_floor
    torsion_lower = sum(smith_totals[1:]) + new_torsion_lower
    pure_relation_lower = sum(free.values()) + torsion_lower
    mixed_offset = torsion_lower - 11
    mixed_relation_lower = 222 + mixed_offset
    assert (torsion_lower, pure_relation_lower,
            mixed_offset, mixed_relation_lower) == (225, 324, 214, 436)

    # The unique degree-55 variable survives all six parameters.  Its
    # Artinian one-variable quotient has no linear relation.  The proved
    # degree-110 upper bound therefore forces its ideal to be (Y^2).
    top = max(d for d, _ in selected)
    top_variables = [x for x in selected if x[0] == top]
    assert top_variables == [(55, (0, 0, 0, 0, 5, 5))]
    assert max((2, 4, 6, 12, 30, 42)) < top
    relation_upper = 110
    assert 2 * top == relation_upper < 3 * top
    assert free.get(relation_upper, 0) == 0

    print('PASS: 59-variable Artinian quotient; relation degrees >=48; '
          'rational tail rank 5; >=54 new 7-primary directions.')
    print('PASS: disjoint degree windows <=24 and >=48; '
          '>=225 total torsion directions; pure-g >=324 relations.')
    print('PASS: full mixed presentation with N generators needs '
          '>=N+214 relations, hence >=436 for N>=222.')
    print('PASS: unique degree-55 generator and six smaller parameters; '
          'the proved upper bound forces the dual-number quotient and '
          'a necessary degree-110 (weight-660) relation.')
    print('The height, flatness, sharpness and cotangent-retraction '
          'arguments are proofs in the manuscript, not numerical tests.')


if __name__ == '__main__':
    main()
