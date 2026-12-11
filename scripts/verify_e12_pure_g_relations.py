#!/usr/bin/env python3
"""Exact relations and relation-module Smith factors in root degrees <= 24.

P = B[Y_1,...,Y_105] maps to the already certified minimal pure-septic
invariant generators, with B = Z[1/6].  This script computes I = ker(P->R^g)
in a complete downward-closed window, and the Smith factors of I/(Y)I.
It does NOT claim a complete all-degree presentation of R^g.

The exact rational images of every formal monomial are expanded in the six
centered coordinates.  Independent images modulo 7 select a Z_(7)-basis;
exact rational solving then recovers a Z_(7)-basis of the whole relation
kernel.  All lower-relation multiples are included.  Smith elimination is
performed modulo 7^6, with a known rational rank.  Reaching that full rank
certifies the Smith exponents exactly; it is not a precision extrapolation.
For degrees <= 12, ordinary integer Smith forms give an independent check.

The proof that the Smith table holds over B, and its cotangent-complex
interpretation, are in the manuscript.  Five integral recovery identities
checked here show that away from 7 this is a coordinate projection onto a
polynomial algebra in six of the chosen generators.

Dependencies: Python 3, python-flint, NumPy, and the existing
verify_e12_pure_g_minimal_generators.py (which also imports SymPy).
The full degree-24 check takes about 10 seconds on the development machine.
--relations-json writes exact local relation representatives if requested;
their coefficients are in Z_(7), not claimed to form the same basis over B.
"""
from collections import Counter
from math import comb, gcd, lcm
from pathlib import Path
from time import monotonic
import argparse
import json

import numpy as np
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx, fmpz_mat
import verify_e12_pure_g_minimal_generators as previous

# Entries are: free rank, number of 7-, 49-, and 343-torsion summands.
EXPECTED_SMITH = {
    6: (1, 0, 0, 0), 7: (1, 0, 0, 0), 8: (1, 0, 0, 0),
    9: (2, 0, 0, 0), 10: (2, 1, 0, 0), 11: (2, 0, 0, 1),
    12: (2, 2, 0, 1), 13: (2, 2, 1, 1), 14: (2, 4, 1, 1),
    15: (3, 2, 2, 1), 16: (2, 5, 3, 1), 17: (3, 4, 5, 0),
    18: (2, 8, 5, 0), 19: (3, 7, 6, 0), 20: (2, 11, 6, 0),
    21: (3, 11, 6, 0), 22: (2, 16, 7, 0),
    23: (3, 16, 6, 0), 24: (2, 20, 8, 0),
}
PRECISION = 6
MODULUS = 7**PRECISION
assert MODULUS**2 < 2**63  # All NumPy arithmetic below is exact int64.

R = fmpq_mpoly_ctx.get(tuple('G' + str(i) for i in range(2, 8)), 'lex')
Q = fmpq_mpoly_ctx.get(('r',) + R.names(), 'lex')
r, *G = Q.gens()
rg = R.gens()
c = [Q.constant(1), Q.constant(0)] + [
    G[j - 2] / 7**(j - 1 if j < 7 else 7) for j in range(2, 8)]
q = sum(c[j] * r**(7 - j) for j in range(8))
C = [sum(comb(7 - l, j - l) * c[l] * r**(j - l)
         for l in range(j + 1)) for j in range(1, 7)]
cr = [R.constant(1), R.constant(0)] + [
    rg[j - 2] / 7**(j - 1 if j < 7 else 7) for j in range(2, 8)]
newton = [R.constant(7)]
for m in range(1, 7):
    newton.append(-m * cr[m] - sum(cr[j] * newton[m - j]
                                   for j in range(1, m)))


def trace(e):
    """Exact centered expression and exact mod-seven one-root expression."""
    p, p7 = Q.constant(1), previous.Q.constant(1)
    for i, n in enumerate(e):
        for _ in range(n):
            p = (p * C[i]) % q
            p7 = (p7 * previous.C[i]) % previous.q
    pieces = [{} for _ in range(7)]
    for m, a in p.terms():
        pieces[m[0]][m[1:]] = a
    p = sum((R.from_dict(pieces[j]) * newton[j] for j in range(7)),
            R.constant(0))
    return p, previous.trace_remainder(p7)


def generators(limit):
    result = []
    for d, label in previous.EXPECTED_SELECTED:
        if d > limit:
            continue
        if label == 'G2':
            p, p7 = rg[0], 4 * previous.cs[0]**2
        else:
            # Delta has degree 42, outside the supported window.
            assert isinstance(label, tuple)
            p, p7 = trace(label)
            if label == (0, 0, 0, 1, 0, 0):
                p += 3 * rg[2]
                p7 += 3 * (6 * previous.cs[0]**4)
            if label == (0, 0, 0, 0, 0, 1):
                h, h7 = trace((1, 0, 0, 0, 1, 0))
                p, p7 = h - 25 * p, h7 - 25 * p7
        result.append((d, label, p, p7))
    return result


def check_recovery(gens):
    """The chosen six generators give coordinates after inverting seven."""
    z = {label: p for _, label, p, _ in gens}
    G2, G3, G4, G5, G6, G7 = rg
    T3 = z[(0, 0, 1, 0, 0, 0)]
    theta4 = z[(0, 0, 0, 1, 0, 0)]
    T5 = z[(0, 0, 0, 0, 1, 0)]
    theta6 = z[(0, 0, 0, 0, 0, 1)]
    T25 = z[(0, 1, 0, 0, 1, 0)]
    identities = [
        2 * G3 + T3,
        128 * G4 - 49 * theta4 + 50 * G2**2,
        2 * G5 - 9 * G2 * G3 + 49 * T5,
        G6 + 378 * G2**3 - 160 * G2 * G4 - 90 * G3**2 + 2401 * theta6,
        9 * G7 + 1722 * G2**2 * G3 - 271 * G2 * G5 - 342 * G3 * G4
        + 2401 * T25,
    ]
    assert all(not p for p in identities)


def residue(a, modulus=7):
    assert int(a.q) % 7
    return int(a.p) % modulus * pow(int(a.q) % modulus, -1, modulus) % modulus


def insert_sparse(basis, vector):
    """Sparse exact field elimination on formal monomial coordinates."""
    vector = vector.copy()
    while vector:
        m = max(vector)
        a = vector[m]
        if m not in basis:
            inv = pow(a, -1, 7)
            basis[m] = {j: c * inv % 7 for j, c in vector.items()}
            return True
        for j, c in basis[m].items():
            value = (vector.get(j, 0) - a * c) % 7
            if value:
                vector[j] = value
            elif j in vector:
                del vector[j]
    return False


def formal_monomials(gens, limit):
    result = {0: [()]}
    for d in range(1, limit + 1):
        values = set()
        for i, (w, *_) in enumerate(gens):
            if w > d:
                break
            for m in result[d - w]:
                if not m or m[-1] <= i:
                    values.add(m + (i,))

        def key(m):
            counts = [0] * len(gens)
            for i in m:
                counts[i] += 1
            return tuple(reversed(counts))
        result[d] = sorted(values, key=key)
    return result


def smith_mod(matrix, expected_rank):
    """All positive local Smith exponents, with a full rational-rank check."""
    modulus = MODULUS
    a = np.array(matrix, dtype=np.int64)
    result, level = [], 0
    while len(result) < expected_rank:
        rr, cc = a.shape
        count = 0
        while count < min(rr, cc):
            hits = np.flatnonzero(a[count, count:] % 7)
            if len(hits):
                ii, jj = count, count + int(hits[0])
            else:
                active = np.flatnonzero(np.any(a[count + 1:, count:] % 7, axis=1))
                if not len(active):
                    break
                ii = count + 1 + int(active[0])
                jj = count + int(np.flatnonzero(a[ii, count:] % 7)[0])
            if ii != count:
                a[[count, ii]] = a[[ii, count]]
            if jj != count:
                a[:, [count, jj]] = a[:, [jj, count]]
            inverse = pow(int(a[count, count]), -1, modulus)
            a[count, count:] = a[count, count:] * inverse % modulus
            if count + 1 < rr:
                factors = a[count + 1:, count].copy()
                a[count + 1:, count:] = (
                    a[count + 1:, count:] - factors[:, None] * a[count, count:]
                ) % modulus
            count += 1
        result.extend([level] * count)
        a = a[count:, count:]
        assert np.all(a % 7 == 0)
        a //= 7
        modulus //= 7
        level += 1
        assert modulus > 1 or len(result) == expected_rank, (
            'Precision insufficient', len(result), expected_rank)
    assert len(result) == expected_rank
    return [e for e in result if e]


def integer_smith_check(multiples, nonstandard, expected_rank, exponents):
    """Independent ordinary integer SNF after column scaling by 7-units."""
    columns = []
    for vector in multiples:
        values = [vector.get(m, fmpq(0)) for m in nonstandard]
        denominator = lcm(*(int(a.q) for a in values))
        assert denominator % 7
        columns.append([int(a * denominator) for a in values])
    if not columns:
        assert expected_rank == 0 and not exponents
        return
    matrix = fmpz_mat(list(map(list, zip(*columns))))
    smith = matrix.snf()
    diagonal = [int(smith[i, i]) for i in range(min(matrix.nrows(), matrix.ncols()))]
    diagonal = [abs(a) for a in diagonal if a]
    assert len(diagonal) == expected_rank
    checked = []
    for a in diagonal:
        e = 0
        while a % 7 == 0:
            a //= 7
            e += 1
        if e:
            checked.append(e)
    assert sorted(checked) == exponents


def run(limit, output=None):
    start = monotonic()
    gens = generators(limit)
    check_recovery(gens)
    mons = formal_monomials(gens, limit)
    expected_dimensions = [1] + [0] * limit
    for weight in range(2, 8):
        for d in range(weight, limit + 1):
            expected_dimensions[d] += expected_dimensions[d - weight]
    poly, poly7 = {(): R.constant(1)}, {(): previous.S.constant(1)}
    kernels, selected, report = {0: []}, [], []
    for d in range(1, limit + 1):
        tick = monotonic()
        ms = mons[d]
        if not ms:
            kernels[d] = []
            assert expected_dimensions[d] == 0
            continue
        basis7, standard, nonstandard = {}, [], []
        for i, m in enumerate(ms):
            parent, g = m[:-1], m[-1]
            poly[m] = poly[parent] * gens[g][2]
            poly7[m] = poly7[parent] * gens[g][3]
            if previous.insert(basis7, poly7[m]):
                standard.append(i)
            else:
                nonstandard.append(i)
        assert len(standard) == expected_dimensions[d]
        if not nonstandard:
            kernels[d] = []
            assert d < 6
            continue
        coordinates = sorted(set(e for m in ms for e, _ in poly[m].terms()))
        assert len(coordinates) == len(standard)
        raw = [dict(poly[m].terms()) for m in ms]
        matrix = fmpq_mat([[raw[j].get(e, 0) for j in standard] for e in coordinates])
        rhs = fmpq_mat([[raw[j].get(e, 0) for j in nonstandard] for e in coordinates])
        solution = matrix.solve(rhs)
        assert matrix * solution == rhs
        rows = []
        for j, n in enumerate(nonstandard):
            row = {ms[n]: fmpq(1)}
            for i, s in enumerate(standard):
                a = -solution[i, j]
                if a:
                    assert int(a.q) % 7
                    row[ms[s]] = a
            rows.append(row)
        kernels[d] = rows
        decomposed, multiples = {}, []
        positions = {m: i for i, m in enumerate(ms)}
        for i, (w, *_) in enumerate(gens):
            if w >= d:
                break
            for row in kernels[d - w]:
                vector = {tuple(sorted(m + (i,))): a for m, a in row.items()}
                multiples.append(vector)
                insert_sparse(decomposed, {
                    positions[m]: residue(a) for m, a in vector.items() if residue(a)})
        decomposed_rank = len(decomposed)
        nonstandard_monomials = [ms[i] for i in nonstandard]
        nonstandard_positions = {m: j for j, m in enumerate(nonstandard_monomials)}
        lower = [[0] * len(multiples) for _ in nonstandard]
        for col, vector in enumerate(multiples):
            for m, a in vector.items():
                if m in nonstandard_positions:
                    lower[nonstandard_positions[m]][col] = residue(a, MODULUS)
        free = sum(w == d for w, *_ in gens) - (1 if 2 <= d <= 7 else 0)
        rational_rank = len(nonstandard) - free
        exponents = smith_mod(lower, rational_rank) if multiples else []
        if d <= 12:
            integer_smith_check(multiples, nonstandard_monomials, rational_rank, exponents)
        counts = Counter(exponents)
        smith = (free, counts[1], counts[2], counts[3])
        assert not any(e > 3 for e in exponents)
        assert smith == EXPECTED_SMITH[d]
        new = []
        for row in rows:
            if insert_sparse(decomposed, {
                    positions[m]: residue(a) for m, a in row.items() if residue(a)}):
                new.append(row)
                selected.append((d, row))
        assert len(decomposed) == len(nonstandard)
        assert len(new) == sum(smith) == len(nonstandard) - decomposed_rank
        report.append({'degree': d, 'formal_dimension': len(ms),
                       'image_dimension': len(standard), 'kernel_dimension': len(nonstandard),
                       'smith': smith, 'minimal_relations': len(new)})
        print('degree', d, 'P/R/I', (len(ms), len(standard), len(nonstandard)),
              'Smith (free,7,49,343)', smith, 'minimal', len(new),
              'seconds', round(monotonic() - tick, 3), flush=True)
    if output is not None:
        data = {'coefficient_ring': 'Z_(7)', 'root_degree_limit': limit,
                'generators': [(d, label) for d, label, _, _ in gens],
                'report': report,
                'selected_relations': [
                    {'degree': d, 'terms': [[list(m), str(a)] for m, a in row.items()]}
                    for d, row in selected]}
        Path(output).write_text(json.dumps(data, indent=2) + '\n')
    assert len(selected) == sum(sum(EXPECTED_SMITH[d]) for d in range(6, limit + 1))
    if limit == 24:
        totals = tuple(sum(EXPECTED_SMITH[d][i] for d in range(6, 25)) for i in range(4))
        assert totals == (40, 109, 56, 6)
        assert len(selected) == 211
        assert len(previous.EXPECTED_SELECTED) - 6 + sum(totals[1:]) == 270
        print('PASS: complete degree <=24 relation module, 211 local minimal relations.')
        print('PASS: Smith totals (free,7,49,343) =', totals)
        print('PASS: full relation-number lower bound 99+171 = 270.')
    else:
        print('PASS: explicitly partial relation window through root degree', limit)
    print('No complete all-degree defining ideal is asserted.')
    print('Total seconds', round(monotonic() - start, 3))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=24)
    parser.add_argument('--relations-json', default=None)
    args = parser.parse_args()
    if not 7 <= args.limit <= 24:
        parser.error('--limit must be between 7 and 24')
    run(args.limit, args.relations_json)


if __name__ == '__main__':
    main()
