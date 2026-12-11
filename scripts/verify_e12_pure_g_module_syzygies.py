#!/usr/bin/env python3
"""Exact minimal P-relations of the 170 pure-septic module generators.

P=F7[X1,...,X6], deg X=(2,4,6,12,30,42).  The input is the complete
1008-column polynomial residue matrix.  We select the established minimal
170 generators in exactly the degree/order used by the generator script,
retaining polynomial transformations in every image Buchberger reduction.
Zero S-pair reductions give actual coefficient vectors in the 170-source.
All pairs through degree 91 are processed.  The manuscript's Tor bound
shows that this window contains every minimal kernel generator.

Kernel generators are then independently minimized by homogeneous module
Buchberger division.  Every selected relation is substituted back into
the ORIGINAL residue columns.  Leading-cone Hilbert numerators are checked
against H_A and H_kernel; full numerator equality, when achieved, certifies
full Groebner bases without extrapolation from a finite window.

Module positions are labels, never variables that may be multiplied.
For the target they are six c-exponents.  For the source the exponent of
a single marker u labels an integer position.  Native polynomial division
is only performed when the largest position agrees, so all quotients are
in P.  Irreducible terms in that position are removed before proceeding.

Generated coefficient data and logs are reproducible build outputs.
--resolution continues the first kernel through all higher syzygies, with
the same independent substitution/Hilbert checks at every stage.  A saved
first-kernel JSON can be resumed with --continue-from instead of --matrix.
This script computes P-module relations, not the 105-variable algebra
defining ideal, integral Smith exponents, or an integral lift of relations.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import hashlib
import heapq
import json
from pathlib import Path
from time import monotonic

from flint import nmod_mpoly_ctx

from e12_pure_g_residue_matrix import (
    NORMAL, ZERO, PARAMETER_DEGREES, EXPECTED_MATRIX_SHA256,
    read_matrix, root_degree, parameter_code, parameter_exponent)
from verify_e12_pure_g_module_generators import (
    EXPECTED_DEGREES, expected_numerator, divides)


SOURCE = nmod_mpoly_ctx.get(('u',) + tuple(f'X{i}' for i in range(1, 7)),
                          7, 'lex')


@lru_cache(None)
def target_scalar(e):
    return NORMAL.from_dict({ZERO+e: 1})


@lru_cache(None)
def source_scalar(e):
    return SOURCE.from_dict({(0,)+e: 1})


def source_position(i):
    return SOURCE.from_dict({(i,)+ZERO: 1})


def source_quotient(q, position_size=6):
    """Convert a target quotient, checking that it lies in P exactly."""
    terms = {}
    for m, a in q.terms():
        assert tuple(m[:position_size]) == (0,)*position_size
        terms[(0,)+tuple(m[position_size:])] = int(a)
    return SOURCE.from_dict(terms)


class ModuleBasis:
    """Homogeneous position-over-term Buchberger with optional lifts."""

    def __init__(self, context, position_size, shift, limit, tracked=False):
        self.context = context
        self.position_size = position_size
        self.shift = shift
        self.limit = limit
        self.tracked = tracked
        self.vectors = []
        self.lifts = []
        self.leads = []
        self.rows = defaultdict(list)
        self.pairs = []
        self.pairs_processed = 0
        self.pair_remainders = 0
        self.zero_pairs = 0
        self.zero_lifts = []
        self.start = monotonic()

    def scalar(self, a):
        return (target_scalar(a) if self.position_size == 6 else
                source_scalar(a))

    def normal(self, f, lift=None):
        answer = self.context.constant(0)
        n = self.position_size
        while f:
            row = tuple(map(int, f.monomial(0)[:n]))
            reducers = self.rows[row]
            if reducers:
                while True:
                    previous = f
                    for i in reducers:
                        if lift is None:
                            f = f % self.vectors[i]
                        else:
                            q, f = divmod(f, self.vectors[i])
                            if q:
                                lift -= source_quotient(q, n)*self.lifts[i]
                    if previous == f:
                        break
            if not f:
                break
            if tuple(f.monomial(0)[:n]) != row:
                continue
            part = self.context.from_dict({m: int(a) for m, a in f.terms()
                                           if tuple(m[:n]) == row})
            assert part
            answer += part
            f -= part
        return answer, lift

    def add(self, f, lift=None):
        unit = pow(int(f.leading_coefficient()), -1, 7)
        f = f*unit
        if self.tracked:
            assert lift is not None
            lift = lift*unit
        index = len(self.vectors)
        m = tuple(map(int, f.monomial(0)))
        n = self.position_size
        row, a = m[:n], m[n:]
        for j in self.rows[row]:
            b = self.leads[j][n:]
            lcm = tuple(max(x, y) for x, y in zip(a, b))
            degree = self.shift(row)+sum(w*x for w, x in
                                         zip(PARAMETER_DEGREES, lcm))
            if degree <= self.limit:
                heapq.heappush(self.pairs, (degree, index, j, lcm))
        self.vectors.append(f)
        self.lifts.append(lift)
        self.leads.append(m)
        self.rows[row].append(index)

    def process_pairs(self, degree):
        n = self.position_size
        while self.pairs and self.pairs[0][0] <= degree:
            d, i, j, lcm = heapq.heappop(self.pairs)
            a, b = self.leads[i][n:], self.leads[j][n:]
            ai = tuple(x-y for x, y in zip(lcm, a))
            aj = tuple(x-y for x, y in zip(lcm, b))
            f = self.scalar(ai)*self.vectors[i]-self.scalar(aj)*self.vectors[j]
            lift = (source_scalar(ai)*self.lifts[i]-source_scalar(aj)*self.lifts[j]
                    if self.tracked else None)
            f, lift = self.normal(f, lift)
            self.pairs_processed += 1
            if f:
                self.add(f, lift)
                self.pair_remainders += 1
            else:
                self.zero_pairs += 1
                if self.tracked and lift:
                    self.zero_lifts.append((d, lift))
            if self.pairs_processed % 100 == 0:
                print('PAIRS', 'image' if self.tracked else 'kernel',
                      self.pairs_processed, 'degree', d,
                      'basis', len(self.vectors), 'pending', len(self.pairs),
                      'syzygies', len(self.zero_lifts),
                      'seconds', round(monotonic()-self.start, 3), flush=True)

    def leading_cones(self):
        n = self.position_size
        cones = {}
        for row, indices in self.rows.items():
            monomials = set(self.leads[i][n:] for i in indices)
            minimal = [a for a in monomials if not any(
                b != a and divides(b, a) for b in monomials)]
            if minimal:
                cones[row] = sorted(minimal)
        return cones

    def hilbert_numerator(self):
        numerator = Counter()
        for row, monomials in self.leading_cones().items():
            union = {}
            for a in monomials:
                update = {a: 1}
                for b, c in union.items():
                    lcm = tuple(max(x, y) for x, y in zip(a, b))
                    update[lcm] = update.get(lcm, 0)-c
                for lcm, c in update.items():
                    union[lcm] = union.get(lcm, 0)+c
                    if not union[lcm]:
                        del union[lcm]
            for a, c in union.items():
                degree = self.shift(row)+sum(w*x for w, x in
                                             zip(PARAMETER_DEGREES, a))
                numerator[degree] += c
        return {d: a for d, a in sorted(numerator.items()) if a}


def check_homogeneous(f, shifts, degree):
    assert all(shifts[m[0]]+sum(w*x for w, x in
               zip(PARAMETER_DEGREES, m[1:])) == degree for m, _ in f.terms())


def apply_source(f, originals, context=NORMAL, position_size=6):
    """Independent substitution into the selected ORIGINAL image columns."""
    coefficients = defaultdict(dict)
    for m, a in f.terms():
        coefficients[m[0]][(0,)*position_size+tuple(m[1:])] = int(a)
    answer = context.constant(0)
    for i, terms in coefficients.items():
        answer += context.from_dict(terms)*originals[i]
    return answer


def coefficient_record(degree, f):
    terms = sorted([int(m[0]), parameter_code(m[1:]), int(a)]
                   for m, a in f.terms())
    return {'degree': int(degree), 'terms': terms}


def record_polynomial(record):
    return SOURCE.from_dict({(i,)+parameter_exponent(a): c
                             for i, a, c in record['terms']})


def digest_records(records):
    raw = (json.dumps(records, sort_keys=True, separators=(',', ':'))+'\n').encode()
    return hashlib.sha256(raw).hexdigest()


def compute(columns, limit):
    start = monotonic()
    image = ModuleBasis(NORMAL, 6, root_degree, limit, tracked=True)
    image.add(NORMAL.constant(1), source_position(0))
    selected = [(0, 'unit')]
    originals = [NORMAL.constant(1)]
    shifts = [0]
    last_degree = -1
    for e, original in sorted(columns.items(),
                              key=lambda item: (root_degree(item[0]), item[0])):
        degree = root_degree(e)-6
        if not original:
            continue
        image.process_pairs(degree)
        remainder, _ = image.normal(original)
        if remainder:
            index = len(selected)
            check, lift = image.normal(original, source_position(index))
            assert check == remainder
            image.add(remainder, lift)
            selected.append((degree, e))
            originals.append(original)
            shifts.append(degree)
        if degree != last_degree:
            print('IMAGE_DEGREE', degree, 'selected', len(selected),
                  'basis', len(image.vectors), 'pairs', image.pairs_processed,
                  'relations', len(image.zero_lifts),
                  'seconds', round(monotonic()-start, 3), flush=True)
            last_degree = degree
    assert len(selected) == 170
    assert dict(Counter(shifts)) == EXPECTED_DEGREES
    assert selected[-1] == (69, (1, 1, 1, 2, 5, 6))
    image.process_pairs(limit)
    assert not image.pairs
    numerator_image = image.hilbert_numerator()
    expected_image = dict(sorted(expected_numerator().items()))
    assert all(numerator_image.get(d, 0) == expected_image.get(d, 0)
               for d in range(limit+1))
    print('IMAGE_HILBERT_FULL', numerator_image == expected_image, flush=True)
    print('RAW_SYZYGIES', len(image.zero_lifts), flush=True)

    # Every trace identity and every zero S-pair is checked in the original
    # 170-column map, not merely after setting the parameters equal to zero.
    for j, (f, lift) in enumerate(zip(image.vectors, image.lifts)):
        assert apply_source(lift, originals) == f, j
    print('PASS: every image GB transformation substitutes exactly.', flush=True)
    for j, (d, f) in enumerate(image.zero_lifts):
        check_homogeneous(f, shifts, d)
        assert not apply_source(f, originals), j
    print('PASS: every raw syzygy substitutes to zero.', flush=True)

    kernel = ModuleBasis(SOURCE, 1, lambda row: shifts[row[0]], limit)
    minimal = []
    for d, f in sorted(image.zero_lifts, key=lambda x: x[0]):
        kernel.process_pairs(d)
        remainder, _ = kernel.normal(f)
        if remainder:
            kernel.add(remainder)
            minimal.append((d, f))
    kernel.process_pairs(limit)
    assert not kernel.pairs
    numerator_kernel = kernel.hilbert_numerator()
    expected_kernel = Counter(shifts)
    expected_kernel.subtract(expected_image)
    expected_kernel = {d: n for d, n in sorted(expected_kernel.items()) if n}
    assert all(numerator_kernel.get(d, 0) == expected_kernel.get(d, 0)
               for d in range(limit+1))
    print('KERNEL_HILBERT_FULL', numerator_kernel == expected_kernel, flush=True)
    distribution = dict(sorted(Counter(d for d, _ in minimal).items()))
    records = [coefficient_record(d, f) for d, f in minimal]
    assert all(a != 0 for r in records for _, a, _ in r['terms'])
    digest = digest_records(records)
    result = {
        'characteristic': 7,
        'parameter_degrees': list(PARAMETER_DEGREES),
        'source_generator_count': len(selected),
        'source_generators': [[d, list(e) if isinstance(e, tuple) else e]
                              for d, e in selected],
        'kernel_degree_bound': limit,
        'raw_syzygy_count': len(image.zero_lifts),
        'image_groebner_vector_count': len(image.vectors),
        'image_pairs_processed': image.pairs_processed,
        'image_full_hilbert_numerator_match': numerator_image == expected_image,
        'image_hilbert_numerator': numerator_image,
        'image_leading_cones': [[list(row), [list(a) for a in ms]]
                                for row, ms in sorted(image.leading_cones().items())],
        'kernel_minimal_generator_count': len(minimal),
        'kernel_minimal_generator_degrees': distribution,
        'kernel_groebner_vector_count': len(kernel.vectors),
        'kernel_pairs_processed': kernel.pairs_processed,
        'kernel_full_hilbert_numerator_match': numerator_kernel == expected_kernel,
        'kernel_hilbert_numerator': numerator_kernel,
        'kernel_expected_hilbert_numerator': expected_kernel,
        'kernel_leading_cones': [[row[0], [list(a) for a in ms]]
                                 for row, ms in sorted(kernel.leading_cones().items())],
        'kernel_groebner_vectors': [coefficient_record(
            shifts[f.monomial(0)[0]]+sum(w*x for w, x in
            zip(PARAMETER_DEGREES, f.monomial(0)[1:])), f)
            for f in kernel.vectors],
        'relation_coefficients_sha256': digest,
        'relation_coefficients': records,
        'all_image_transformations_verified': True,
        'all_raw_relations_verified': True,
        'all_entries_in_positive_parameter_ideal': True,
        'complete_minimal_kernel': limit >= 91,
        'integral_relation_lift_computed': False,
        'algebra_defining_relations_computed': False,
    }
    print('KERNEL_MINIMAL_GENERATORS', len(minimal), flush=True)
    print('KERNEL_MINIMAL_DEGREES', json.dumps(distribution), flush=True)
    print('RELATION_COEFFICIENTS_SHA256', digest, flush=True)
    print('SYZYGY_CALCULATION_SECONDS', round(monotonic()-start, 3), flush=True)
    return result


def higher_stage(records, previous_shifts, expected_image, stage):
    """Kernel of a minimal relation matrix, with independent exactness checks."""
    limit = 90+stage
    shifts = [r['degree'] for r in records]
    originals = [record_polynomial(r) for r in records]
    image = ModuleBasis(SOURCE, 1, lambda row: previous_shifts[row[0]],
                        limit, tracked=True)
    for i, (degree, f) in enumerate(zip(shifts, originals)):
        image.process_pairs(degree)
        remainder, lift = image.normal(f, source_position(i))
        assert remainder, ('nonminimal input relation', stage, i)
        image.add(remainder, lift)
    image.process_pairs(limit)
    assert not image.pairs
    numerator_image = image.hilbert_numerator()
    assert all(numerator_image.get(d, 0) == expected_image.get(d, 0)
               for d in range(limit+1))
    for i, (f, lift) in enumerate(zip(image.vectors, image.lifts)):
        assert apply_source(lift, originals, SOURCE, 1) == f, (stage, i)
    for i, (degree, f) in enumerate(image.zero_lifts):
        check_homogeneous(f, shifts, degree)
        assert not apply_source(f, originals, SOURCE, 1), (stage, i)

    kernel = ModuleBasis(SOURCE, 1, lambda row: shifts[row[0]], limit)
    minimal = []
    for degree, f in sorted(image.zero_lifts, key=lambda x: x[0]):
        kernel.process_pairs(degree)
        remainder, _ = kernel.normal(f)
        if remainder:
            kernel.add(remainder)
            minimal.append((degree, f))
    kernel.process_pairs(limit)
    numerator_kernel = kernel.hilbert_numerator()
    expected_kernel = Counter(shifts)
    expected_kernel.subtract(expected_image)
    expected_kernel = {d: n for d, n in sorted(expected_kernel.items()) if n}
    assert all(numerator_kernel.get(d, 0) == expected_kernel.get(d, 0)
               for d in range(limit+1))
    output_records = [coefficient_record(d, f) for d, f in minimal]
    # A homogeneous differential with every entry in P_+ is minimal.
    assert all(a != 0 for r in output_records for _, a, _ in r['terms'])
    result = {
        'homological_degree': stage,
        'degree_bound': limit,
        'source_rank': len(records),
        'minimal_generator_count': len(minimal),
        'minimal_generator_degrees': dict(sorted(Counter(d for d, _ in minimal).items())),
        'image_groebner_vector_count': len(image.vectors),
        'image_pairs_processed': image.pairs_processed,
        'raw_syzygy_count': len(image.zero_lifts),
        'image_hilbert_numerator': numerator_image,
        'image_full_hilbert_numerator_match': numerator_image == expected_image,
        'image_leading_cones': [[row[0], [list(a) for a in ms]]
                                for row, ms in sorted(image.leading_cones().items())],
        'image_groebner_vectors': [coefficient_record(
            previous_shifts[f.monomial(0)[0]]+sum(w*x for w, x in
            zip(PARAMETER_DEGREES, f.monomial(0)[1:])), f)
            for f in image.vectors],
        'image_groebner_lifts': [coefficient_record(
            previous_shifts[f.monomial(0)[0]]+sum(w*x for w, x in
            zip(PARAMETER_DEGREES, f.monomial(0)[1:])), lift)
            for f, lift in zip(image.vectors, image.lifts)],
        'kernel_groebner_vector_count': len(kernel.vectors),
        'kernel_pairs_processed': kernel.pairs_processed,
        'kernel_hilbert_numerator': numerator_kernel,
        'kernel_expected_hilbert_numerator': expected_kernel,
        'kernel_full_hilbert_numerator_match': numerator_kernel == expected_kernel,
        'kernel_leading_cones': [[row[0], [list(a) for a in ms]]
                                 for row, ms in sorted(kernel.leading_cones().items())],
        'kernel_groebner_vectors': [coefficient_record(
            shifts[f.monomial(0)[0]]+sum(w*x for w, x in
            zip(PARAMETER_DEGREES, f.monomial(0)[1:])), f)
            for f in kernel.vectors],
        'relation_coefficients': output_records,
        'relation_coefficients_sha256': digest_records(output_records),
        'differential_composition_verified': True,
        'all_entries_in_positive_parameter_ideal': True,
    }
    print('RESOLUTION_STAGE', stage,
          'minimal_generators', len(minimal),
          'degrees', json.dumps(result['minimal_generator_degrees']),
          'image_full', result['image_full_hilbert_numerator_match'],
          'kernel_full', result['kernel_full_hilbert_numerator_match'], flush=True)
    return result


def continue_resolution(first):
    """Continue the checked first kernel to a complete minimal resolution."""
    assert first['residue_matrix_sha256'] == EXPECTED_MATRIX_SHA256
    assert first['complete_minimal_kernel']
    records = first['relation_coefficients']
    assert digest_records(records) == first['relation_coefficients_sha256']
    assert all(a != 0 for r in records for _, a, _ in r['terms'])
    shifts = [d for d, _ in first['source_generators']]
    expected = {int(d): n for d, n in first['kernel_expected_hilbert_numerator'].items()}
    stages = []
    betti = [first['source_generator_count'], len(records)]
    for stage in range(2, 6):
        result = higher_stage(records, shifts, expected, stage)
        stages.append(result)
        if not result['minimal_generator_count']:
            assert result['kernel_full_hilbert_numerator_match']
            break
        betti.append(result['minimal_generator_count'])
        shifts = [r['degree'] for r in records]
        records = result['relation_coefficients']
        expected = result['kernel_expected_hilbert_numerator']
    assert stages[-1]['minimal_generator_count'] == 0
    first['higher_resolution_stages'] = stages
    first['minimal_resolution_betti_numbers'] = betti
    first['complete_minimal_resolution'] = True
    first['resolution_certified_by_full_hilbert_numerators'] = (
        first['kernel_full_hilbert_numerator_match'] and
        all(s['image_full_hilbert_numerator_match'] and
            s['kernel_full_hilbert_numerator_match'] for s in stages))
    print('COMPLETE_MINIMAL_RESOLUTION_BETTI', betti, flush=True)
    return first


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--matrix', type=Path)
    parser.add_argument('--limit', type=int, default=91)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--resolution', action='store_true',
                        help='continue to all higher minimal syzygies')
    parser.add_argument('--continue-from', type=Path,
                        help='continue a checked first-kernel coefficient JSON')
    args = parser.parse_args()
    if args.limit < 69:
        parser.error('--limit must be at least 69 to include the full source')
    start = monotonic()
    if args.continue_from:
        result = json.loads(args.continue_from.read_text())
    else:
        if not args.matrix:
            parser.error('--matrix is required unless --continue-from is given')
        columns, window, digest = read_matrix(args.matrix)
        assert window == 75 and digest == EXPECTED_MATRIX_SHA256
        result = compute(columns, args.limit)
        result['residue_matrix_sha256'] = digest
    args.output.parent.mkdir(parents=True, exist_ok=True)
    # Preserve the expensive first kernel before any higher-stage work.
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True,
                                     default=int)+'\n')
    print('FIRST_KERNEL_CHECKPOINT', args.output, flush=True)
    if args.resolution or args.continue_from:
        result = continue_resolution(result)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True,
                                     default=int)+'\n')
    print('RESULT', args.output, flush=True)
    print('PASS: exact coefficient relations and '+
          ('complete' if result['complete_minimal_kernel'] else 'partial')+
          ' minimal P-module kernel.', flush=True)
    print('TOTAL_SECONDS', round(monotonic()-start, 3), flush=True)


if __name__ == '__main__':
    main()
