#!/usr/bin/env python3
"""Exact P-polynomial matrix of the pure-septic residue in characteristic 7.

P=F7[X1,...,X6] has degrees (2,4,6,12,30,42).  Under Xi=Hi(c),
E=F7[c1,...,c6] is P-free on the 1008 monomials with exponents below
(2,2,2,3,6,7).  The matrix computed here is

    L(h) = [t^6] h(C1(t),...,C6(t)) mod q(t),
    q(t) = t^7+c1*t^6+...+c6*t.

The manuscript proves P-freeness and identifies im(L) with the conductor.
This script computes every matrix coefficient, rather than a specialization
of the matrix.  It checks the complete trace/residue identity and L^2=0.
Its two numerical ranks are ranks of specialized matrices only.  In
particular rank(L mod P_+) is NOT claimed to equal dim(im(L)/P_+im(L))
or dim(A/P_+A); tensoring an image inclusion need not remain injective.

The weighted c-order is implemented by an injective monomial embedding

 c^e X^a -> w^d prod(v_i^(d-e_i)) c^e X^a,  d=sum(i*e_i).

Lex order first compares d and then -e_1,...,-e_6.  Retaining the original
c exponents makes divisibility by each pure c-power equivalent to its
original divisibility.  Thus ordinary FLINT divisions perform exact
P-coefficient reductions without any numerical parameter evaluation.

The default is the entire box.  --limit gives an explicitly partial window.
--output build/pure-g-residue-matrix.jsonl.gz writes a reproducible sparse
matrix; --load reads it for further matrix calculations.  Large generated
matrices are rebuildable outputs, not required source assets.

Dependencies: python-flint, SymPy, and the existing trace certificates.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import gzip
import hashlib
from itertools import product
import json
from pathlib import Path
from time import monotonic

from flint import nmod_mat, nmod_mpoly_ctx
import sympy as sp

import verify_e12_pure_g_minimal_generators as old
from verify_e12_trace_parameters import POWERS
from verify_e12_trace_reduction import X, root_degree, trace_inputs


PARAMETER_DEGREES = (2, 4, 6, 12, 30, 42)
ZERO = (0,) * 6
BOX = tuple(sorted(product(*(range(p) for p in POWERS)),
                   key=lambda e: (root_degree(e), e)))
BOX_INDEX = {e: i for i, e in enumerate(BOX)}
NORMAL = nmod_mpoly_ctx.get(old.S.names() + tuple(f'X{i}' for i in range(1, 7)),
                          7, 'lex')
NG = NORMAL.gens()
EMBEDDED = nmod_mpoly_ctx.get(
    ('w',) + tuple(f'v{i}' for i in range(1, 7)) + NORMAL.names(), 7, 'lex')
RADIX = 64
EXPECTED_MATRIX_SHA256 = (
    'aa77d2cfeadd3d431e56e7dadfb12a5032c18aa8ff8a2571d5bb821947e4dcd9')


def embedded_exponent(e, a=ZERO):
    d = root_degree(e)
    return (d,) + tuple(d-v for v in e) + e + a


def embed_raw(f):
    return EMBEDDED.from_dict({embedded_exponent(e): int(a)
                               for e, a in f.terms()})


def extract_residue(f):
    return old.S.from_dict({m[1:]: int(a) for m, a in f.terms() if m[0] == 6})


class NormalForms:
    """Monic P-normal form using the six pairwise-coprime leading powers."""

    def __init__(self):
        traces, delta = trace_inputs()
        self.parameters = tuple(old.S.from_dict({e: int(a) % 7 for e, a in
                                sp.Poly(f, *X, modulus=7).terms()})
                                for f in traces[:5] + [delta])
        self.rules = []
        for i, h in enumerate(self.parameters):
            f = embed_raw(h) - EMBEDDED.gens()[13+i]
            target = tuple(POWERS[i] if j == i else 0 for j in range(6))
            assert f.monomial(0)[7:13] == target
            # Earlier parameter degrees are smaller.  Reducing their
            # powers in this tail leaves the same pure-power leading term.
            f, _ = self.reduce_embedded(f)
            assert f.monomial(0)[7:13] == target
            self.rules.append(f)
        assert self.parameters[0] == old.cs[0]**2
        assert old.C[0] == old.cq[0]
        self.c1_rule = NG[0]**2-NG[6]

    def reduce_embedded(self, f):
        cycles = 0
        while True:
            previous = f
            for g in self.rules:
                f = f % g
            cycles += 1
            if f == previous:
                return f, cycles

    def raw(self, f):
        f, cycles = self.reduce_embedded(embed_raw(f))
        terms = {}
        for m, a in f.terms():
            e, parameters = m[7:13], m[13:]
            assert m == embedded_exponent(e, parameters)
            assert e in BOX_INDEX
            terms[e+parameters] = int(a)
        return NORMAL.from_dict(terms), cycles

    def c1(self, f):
        return (NG[0]*f) % self.c1_rule

    def check_parameter_invariance(self):
        # Independent exact substitution of all six complete polynomials.
        for i, h in enumerate(self.parameters):
            moved = h.compose(*old.C, ctx=old.Q) % old.q
            fixed = h.project_to_context(old.Q)
            assert moved == fixed, i
        print('PASS: all six parameter polynomials are invariant modulo q.',
              flush=True)


def parameter_code(a):
    assert all(0 <= v < RADIX for v in a)
    return sum(int(v)*RADIX**i for i, v in enumerate(a))


def parameter_exponent(code):
    answer = []
    for _ in range(6):
        answer.append(code % RADIX)
        code //= RADIX
    assert code == 0
    return tuple(answer)


def sparse_record(e, f):
    terms = [[BOX_INDEX[m[:6]], parameter_code(m[6:]), int(a)]
             for m, a in f.terms()]
    terms.sort()
    return {'input': list(e), 'terms': terms}


def record_bytes(record):
    return (json.dumps(record, separators=(',', ':'), sort_keys=True)+'\n').encode()


def header(limit):
    return {'format': 'e12-pure-g-residue-matrix-v1', 'characteristic': 7,
            'parameter_degrees': list(PARAMETER_DEGREES),
            'box_powers': list(POWERS), 'box_order': 'root-degree-then-lex',
            'parameter_radix': RADIX, 'input_degree_limit': limit,
            'complete': limit == 75, 'rows': len(BOX),
            'columns': sum(root_degree(e) <= limit for e in BOX)}


def open_matrix(path, mode):
    return gzip.open(path, mode) if str(path).endswith('.gz') else open(path, mode)


def build_matrix(limit, output=None):
    start = monotonic()
    nf = NormalForms()
    nf.check_parameter_invariance()
    print('Reduced parameter-rule term counts:', [len(f) for f in nf.rules],
          flush=True)
    columns = {}
    products = {ZERO: old.Q.constant(1)}
    sha = hashlib.sha256()
    writer = None
    if output:
        Path(output).parent.mkdir(parents=True, exist_ok=True)
        writer = open_matrix(output, 'wb')
        writer.write(record_bytes(header(limit)))
    total_terms = 0
    trace_checks = 0
    try:
        for e in BOX:
            d = root_degree(e)
            if d > limit:
                break
            if e[0]:
                parent = (0,) + e[1:]
                # C1(t)=c1, H1=c1^2; no uncomputed polynomial is suppressed.
                f = nf.c1(columns[parent])
                cycles = 0
            else:
                if e != ZERO:
                    j = next(i for i in range(6) if e[i])
                    parent = list(e)
                    parent[j] -= 1
                    products[e] = (products[tuple(parent)]*old.C[j]) % old.q
                remainder = products[e]
                raw = extract_residue(remainder)
                # Newton traces and coefficient-of-t^6 residues use different
                # linear functionals on the full seven-term remainder.
                assert old.trace_remainder(remainder) == extract_residue(
                    (remainder*old.C[5]) % old.q), e
                trace_checks += 1
                f, cycles = nf.raw(raw)
            for m, a in f.terms():
                assert m[:6] in BOX_INDEX
                assert root_degree(m[:6]) + sum(x*w for x, w in
                                               zip(m[6:], PARAMETER_DEGREES)) == d-6
            columns[e] = f
            total_terms += len(f)
            record = record_bytes(sparse_record(e, f))
            sha.update(record)
            if writer:
                writer.write(record)
            if len(columns) % 100 == 0 or e == BOX[-1]:
                if writer:
                    writer.flush()
                print('MATRIX', len(columns), '/', header(limit)['columns'],
                      'input-degree', d, 'column-terms', len(f),
                      'terms', total_terms, 'cycles', cycles,
                      'seconds', round(monotonic()-start, 3), flush=True)
    finally:
        if writer:
            writer.close()
    expected = {e for e in BOX if root_degree(e) <= limit}
    assert set(columns) == expected
    assert trace_checks == sum(e[0] == 0 for e in expected)
    # For the c1-multiple half, both trace and residue commute with c1 by the
    # exact identity C1(t)=c1 checked above.  This covers every input column.
    print('PASS: trace= L o m_c6 on every input, using', trace_checks,
          'direct checks and the exact c1 factorization.', flush=True)
    print('MATRIX_SHA256', sha.hexdigest(), flush=True)
    print('MATRIX_BUILD_SECONDS', round(monotonic()-start, 3), flush=True)
    return columns, nf, sha.hexdigest()


def read_matrix(path):
    start = monotonic()
    sha = hashlib.sha256()
    columns = {}
    with open_matrix(path, 'rb') as reader:
        metadata = json.loads(next(reader))
        assert metadata == header(metadata['input_degree_limit'])
        for line in reader:
            sha.update(line)
            record = json.loads(line)
            e = tuple(record['input'])
            assert e not in columns and e in BOX_INDEX
            terms = {BOX[row]+parameter_exponent(code): a
                     for row, code, a in record['terms']}
            assert len(terms) == len(record['terms'])
            f = NORMAL.from_dict(terms)
            assert all(root_degree(m[:6]) + sum(x*w for x, w in
                       zip(m[6:], PARAMETER_DEGREES)) == root_degree(e)-6
                       for m, _ in f.terms())
            columns[e] = f
    assert set(columns) == {e for e in BOX if root_degree(e) <=
                            metadata['input_degree_limit']}
    print('LOADED', len(columns), 'columns in',
          round(monotonic()-start, 3), 'seconds', flush=True)
    print('MATRIX_SHA256', sha.hexdigest(), flush=True)
    return columns, metadata['input_degree_limit'], sha.hexdigest()


def apply_matrix(f, columns):
    """Apply the P-linear matrix to an arbitrary normal-form vector."""
    coefficients = defaultdict(dict)
    for m, a in f.terms():
        coefficients[m[:6]][ZERO+m[6:]] = int(a)
    answer = NORMAL.constant(0)
    for e, terms in coefficients.items():
        assert e in columns
        if columns[e]:
            answer += NORMAL.from_dict(terms)*columns[e]
    return answer


def verify_square_zero(columns, limit):
    start = monotonic()
    direct = 0
    c1_rule = NG[0]**2-NG[6]
    for e, f in columns.items():
        if e[0]:
            parent = (0,)+e[1:]
            assert f == (NG[0]*columns[parent]) % c1_rule
            # This also checks commutation on the other half of the box,
            # where multiplication by c1 is multiplication by X1.
            assert (NG[0]*f) % c1_rule == NG[6]*columns[parent]
        else:
            assert not apply_matrix(f, columns), e
            direct += 1
            if direct % 50 == 0:
                print('SQUARE_ZERO', direct, 'direct columns', 'input-degree',
                      root_degree(e), 'seconds', round(monotonic()-start, 3),
                      flush=True)
    print('PASS: L^2=0 on all', len(columns), 'columns via', direct,
          'direct polynomial products and exact c1 commutation.', flush=True)
    print('SQUARE_ZERO_SECONDS', round(monotonic()-start, 3), flush=True)


def specialized_rank(columns, parameters):
    matrix = nmod_mat(len(BOX), len(columns), 7)
    powers = [[pow(a, n, 7) for n in range(40)] for a in parameters]
    for j, f in enumerate(columns.values()):
        for m, a in f.terms():
            value = int(a)
            for i, n in enumerate(m[6:]):
                value = value*powers[i][n] % 7
                if not value:
                    break
            if value:
                row = BOX_INDEX[m[:6]]
                matrix[row, j] = (int(matrix[row, j])+value) % 7
    return matrix.rank()


def matrix_statistics(columns):
    degrees = Counter()
    nnz = 0
    max_terms = 0
    zero_columns = 0
    for e, f in columns.items():
        if not f:
            zero_columns += 1
        else:
            degrees[root_degree(e)-6] += 1
        nnz += len({m[:6] for m, _ in f.terms()})
        max_terms = max(max_terms, len(f))
    statistics = {
        'columns': len(columns), 'rows': len(BOX),
        'polynomial_nonzero_entries': nnz,
        'coefficient_monomials': sum(len(f) for f in columns.values()),
        'maximum_column_terms': max_terms, 'zero_columns': zero_columns,
        'nonzero_columns_by_output_degree': dict(sorted(degrees.items()))
    }
    print('MATRIX_STATISTICS', json.dumps(statistics, sort_keys=True), flush=True)
    ranks = []
    for values in [(0,)*6, (1, 2, 3, 4, 5, 6)]:
        rank = specialized_rank(columns, values)
        ranks.append(rank)
        print('SPECIALIZED_RANK', values, rank, flush=True)
    print('These are specialized matrix ranks, not minimal P-module '
          'generator counts.', flush=True)
    return statistics, ranks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=75,
                        help='maximum input root degree; 75 is the entire box')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--load', type=Path)
    parser.add_argument('--skip-square', action='store_true')
    args = parser.parse_args()
    if not 0 <= args.limit <= 75:
        parser.error('--limit must be between 0 and 75')
    if args.load and args.output:
        parser.error('--load and --output cannot be combined')
    start = monotonic()
    if args.load:
        columns, args.limit, digest = read_matrix(args.load)
    else:
        columns, _, digest = build_matrix(args.limit, args.output)
    if not args.skip_square:
        verify_square_zero(columns, args.limit)
    else:
        print('L^2 check explicitly skipped.', flush=True)
    statistics, ranks = matrix_statistics(columns)
    if args.limit == 75:
        assert len(columns) == 1008
        assert digest == EXPECTED_MATRIX_SHA256
        assert statistics['polynomial_nonzero_entries'] == 183582
        assert statistics['coefficient_monomials'] == 3009364
        assert statistics['maximum_column_terms'] == 28881
        assert statistics['zero_columns'] == 20
        assert ranks == [112, 144]
        print('PASS: complete 1008-column P-polynomial residue matrix.',
              flush=True)
    else:
        print('PASS: explicitly partial input-degree window through', args.limit,
              '; no claim about the omitted columns.', flush=True)
    print('No full module kernel or minimal P-generator count is asserted.',
          flush=True)
    print('TOTAL_SECONDS', round(monotonic()-start, 3), flush=True)


if __name__ == '__main__':
    main()
