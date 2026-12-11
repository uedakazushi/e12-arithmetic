#!/usr/bin/env python3
"""Finite weighted Betti, arithmetic, and specialization checks (v0.15).

The manuscript supplies the structural inputs: the lower local cohomology
of A_g/Delta and C_g/Delta, Buchsbaumness and the resulting Koszul formula,
and the transfer lemma annihilating integral parameter homology by seven.
This script checks the finite polynomial identities and exact degree tables
following from those theorems.  It does not prove those structural inputs,
recompute a module Groebner basis, or expand an integral Smith matrix.

The default compares the A_g table with the existing, independently
computed minimal-generator table, derives the C_g table by Euler's
identity, and checks all integral parameter-homology profiles by UCT.
--matrix independently streams the complete residue matrix at X=0 and
checks exact field ranks, including the added unit.  Its integral Smith
interpretation uses the manuscript's transfer/saturation proof.
--resolution compares a saved coefficient certificate with the theoretical
Betti tables, coefficient hashes, homogeneity, and minimal entries.  It
does not by itself repeat substitution into the original residue matrix.
--verify-compositions requires both inputs and independently checks all
polynomial differential compositions, higher image-GB transformations,
and full leading-cone Hilbert numerators.  It uses scalar polynomials in
six parameter variables with free-module positions stored separately,
and never imports the producer's composition or Groebner routines.

Dependencies are the existing generator helper (python-flint and SymPy).
The optional matrix input is a reproducible build output, not source data.
"""

from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
import gzip
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
from time import monotonic

from verify_e12_pure_g_module_generators import (
    EXPECTED_DEGREES, expected_numerator, integral_parameter_quotient)
from e12_pure_g_residue_matrix import (
    EXPECTED_MATRIX_SHA256, PARAMETER_DEGREES)


S_DEGREES = PARAMETER_DEGREES[:-1]
LOWER_LOCAL_COHOMOLOGY = {1: (1,), 2: (1, 7), 3: (7, 8), 4: (8, 14)}


def clean(p):
    return {int(d): int(a) for d, a in sorted(p.items()) if a}


def combine(*terms):
    answer = Counter()
    for scalar, polynomial in terms:
        for d, a in polynomial.items():
            answer[d] += scalar*a
    return clean(answer)


def multiply(p, q):
    answer = Counter()
    for d, a in p.items():
        for e, b in q.items():
            answer[d+e] += a*b
    return clean(answer)


def weighted_betti(lower, numerator):
    koszul = [Counter(sum(e) for e in combinations(S_DEGREES, j))
              for j in range(6)]
    positive = {}
    for i in range(1, 5):
        value = Counter()
        for q, shifts in lower.items():
            if i+q <= 5:
                for shift in shifts:
                    for degree, count in koszul[i+q].items():
                        value[degree+shift] += count
        if value:
            positive[i] = clean(value)
    b0 = combine((1, numerator), *(
        (1 if i % 2 else -1, value) for i, value in positive.items()))
    assert all(a > 0 for a in b0.values())
    betti = [b0]+[positive[i] for i in range(1, max(positive)+1)]
    assert combine(*(((-1)**i, b) for i, b in enumerate(betti))) == numerator
    return betti


def homological_data():
    free = clean(expected_numerator())
    delta_quotient_numerator = {1: 1}
    for degree in S_DEGREES:
        delta_quotient_numerator = multiply(
            delta_quotient_numerator, {0: 1, degree: -1})
    c_numerator = combine((1, free), (1, delta_quotient_numerator))
    a_betti = weighted_betti(LOWER_LOCAL_COHOMOLOGY, free)
    c_betti = weighted_betti(
        {q: values for q, values in LOWER_LOCAL_COHOMOLOGY.items() if q > 1},
        c_numerator)
    assert a_betti[0] == EXPECTED_DEGREES
    assert [sum(b.values()) for b in a_betti] == [170, 42, 22, 7, 1]
    assert [sum(b.values()) for b in c_betti] == [166, 32, 12, 2]
    # An independent expression for the change of the degree-zero table.
    assert c_betti[0] == combine(
        (1, a_betti[0]), (1, {1: 1}),
        (-1, Counter(1+d for d in S_DEGREES)))

    arithmetic = integral_parameter_quotient(a_betti[0])
    h0 = combine((1, a_betti[0]), (-1, free))
    assert h0 == arithmetic['torsion_factor_counts_by_degree']
    homology = [h0]
    for b in a_betti[1:]:
        h = combine((1, b), (-1, homology[-1]))
        assert all(n > 0 for n in h.values())
        homology.append(h)
    assert homology[-1] == {}
    homology.pop()
    assert [sum(h.values()) for h in homology] == [26, 16, 6, 1]
    assert homology[1] == clean(Counter((
        13, 19, 21, 23, 31, 37, 39, 41, 45, 47, 49, 49, 55, 57, 59, 62)))
    assert homology[2] == {d: 1 for d in (25, 43, 49, 51, 53, 61)}
    assert homology[3] == {55: 1}

    reg_p = len(PARAMETER_DEGREES)-sum(PARAMETER_DEGREES)
    assert reg_p == -90
    for betti in (a_betti, c_betti):
        assert max(max(b)-i+reg_p for i, b in enumerate(betti)) == -21
        assert betti[0][69] == 1 and max(betti[1]) == 68
    assert [max(b) for b in a_betti] == [69, 68, 62, 61, 55]
    assert [max(b) for b in c_betti] == [69, 68, 62, 61]
    return {
        'format': 'e12-pure-g-homological-data-v1',
        'parameter_degrees': list(PARAMETER_DEGREES),
        'lower_local_cohomology_degrees_of_A_mod_Delta': LOWER_LOCAL_COHOMOLOGY,
        'A_betti_degree_profiles': a_betti,
        'A_betti_numbers': [sum(b.values()) for b in a_betti],
        'C_betti_degree_profiles': c_betti,
        'C_betti_numbers': [sum(b.values()) for b in c_betti],
        'A_Hilbert_numerator': free,
        'C_Hilbert_numerator': c_numerator,
        'integral_parameter_quotient': arithmetic,
        'integral_parameter_homology_torsion_degree_profiles': homology,
        'integral_parameter_homology_torsion_dimensions': [sum(h.values()) for h in homology],
        'integral_parameter_homology_exponent': 1,
        'integral_parameter_homology_vanishes_from_homological_degree': 4,
        'regularity_A_and_C': -21,
        'split_free_summand_degree': 69,
        'structural_inputs_proved_by_this_script': False,
        'integral_matrix_entries_computed': False,
    }


def specialized_data(path, data):
    """Independent streamed field ranks, plus transfer-derived Smith data."""
    from flint import nmod_mat

    powers = (2, 2, 2, 3, 6, 7)
    degree = lambda e: sum((i+1)*a for i, a in enumerate(e))
    box = sorted(product(*(range(p) for p in powers)), key=lambda e: (degree(e), e))
    index = {e: i for i, e in enumerate(box)}
    n = len(box)
    matrix, augmented = nmod_mat(n, n, 7), nmod_mat(n, n+1, 7)
    digest, seen = hashlib.sha256(), set()
    opener = gzip.open if str(path).endswith('.gz') else open
    with opener(path, 'rb') as inp:
        header = json.loads(next(inp))
        assert header['format'] == 'e12-pure-g-residue-matrix-v1'
        assert header['complete'] and header['input_degree_limit'] == 75
        assert header['rows'] == header['columns'] == n == 1008
        assert header['characteristic'] == 7
        assert header['parameter_degrees'] == list(PARAMETER_DEGREES)
        assert header['box_powers'] == list(powers)
        for line in inp:
            digest.update(line)
            record = json.loads(line)
            e = tuple(record['input'])
            assert e in index and e not in seen
            seen.add(e)
            j = index[e]
            for row, parameter, coefficient in record['terms']:
                if parameter == 0:
                    assert degree(box[row]) == degree(e)-6
                    matrix[row, j] = coefficient
                    augmented[row, j] = coefficient
    assert len(seen) == n and digest.hexdigest() == EXPECTED_MATRIX_SHA256
    assert matrix.rank() == 112
    assert all(matrix[0, j] == 0 for j in range(n))
    augmented[0, n] = 1
    assert augmented.rank() == 113

    ranks = {}
    for d in range(70):
        rows = [i for i, e in enumerate(box) if degree(e) == d]
        columns = [j for j, e in enumerate(box) if degree(e) == d+6]
        block = nmod_mat([[int(matrix[i, j]) for j in columns] for i in rows], 7)
        rank = block.rank()
        if rank:
            ranks[d] = rank
    assert sum(ranks.values()) == 112
    free = data['A_Hilbert_numerator']
    residue_torsion = combine((1, free), (-1, ranks))
    inclusion_torsion = combine((1, residue_torsion), (-1, {0: 1}))
    assert all(n > 0 for n in residue_torsion.values())
    assert all(n > 0 for n in inclusion_torsion.values())
    assert sum(residue_torsion.values()) == 32
    assert sum(inclusion_torsion.values()) == 31
    assert 170-113 == 26+31
    return {
        'residue_matrix_sha256': digest.hexdigest(),
        'residue_rank_mod_seven': 112,
        'inclusion_rank_mod_seven': 113,
        'residue_rank_profiles_mod_seven': ranks,
        'residue_cokernel_seven_factor_degrees': residue_torsion,
        'inclusion_cokernel_seven_factor_degrees': inclusion_torsion,
        'inclusion_kernel_dimension_mod_seven': 57,
        'integral_residue_Smith_counts': {'unit': 112, 'seven': 32, 'zero': 864},
        'Smith_exponents_source': 'manuscript transfer and saturation lemma',
        'integral_Smith_matrix_expanded': False,
    }


def compare_resolution(path, data):
    """Check coefficient encoding/degree tables, not polynomial exactness."""
    saved = json.loads(path.read_text())
    assert saved['residue_matrix_sha256'] == EXPECTED_MATRIX_SHA256
    assert saved['characteristic'] == 7
    assert saved['parameter_degrees'] == list(PARAMETER_DEGREES)
    betti = data['A_betti_degree_profiles']
    shifts = [d for d, _ in saved['source_generators']]
    assert len(shifts) == saved['source_generator_count'] == 170
    assert clean(Counter(shifts)) == betti[0]
    for d, label in saved['source_generators']:
        if label == 'unit':
            assert d == 0
        else:
            assert len(label) == 6
            assert all(0 <= a < p for a, p in zip(label, (2, 2, 2, 3, 6, 7)))
            assert sum((i+1)*a for i, a in enumerate(label))-6 == d

    def check_records(records, expected_digest, previous, expected):
        raw = (json.dumps(records, sort_keys=True, separators=(',', ':'))+'\n').encode()
        assert hashlib.sha256(raw).hexdigest() == expected_digest
        assert clean(Counter(r['degree'] for r in records)) == expected
        for record in records:
            seen = set()
            assert record['terms'] == sorted(record['terms'])
            for position, code, coefficient in record['terms']:
                assert 0 <= position < len(previous)
                assert 0 < coefficient < 7 and code > 0
                assert (position, code) not in seen
                seen.add((position, code))
                exponents, remainder = [], code
                for _ in range(6):
                    exponents.append(remainder % 64)
                    remainder //= 64
                assert remainder == 0
                assert previous[position]+sum(w*a for w, a in
                       zip(PARAMETER_DEGREES, exponents)) == record['degree']
        return [r['degree'] for r in records]

    assert saved['complete_minimal_kernel']
    assert {int(d): n for d, n in saved['kernel_minimal_generator_degrees'].items()} == betti[1]
    shifts = check_records(saved['relation_coefficients'],
                           saved['relation_coefficients_sha256'], shifts, betti[1])
    stages = saved.get('higher_resolution_stages', [])
    checked = [1]
    for stage in stages:
        i = stage['homological_degree']
        assert i == checked[-1]+1
        expected = betti[i] if i < len(betti) else {}
        assert i <= len(betti)
        assert stage['source_rank'] == len(shifts)
        assert {int(d): n for d, n in stage['minimal_generator_degrees'].items()} == expected
        shifts = check_records(stage['relation_coefficients'],
                               stage['relation_coefficients_sha256'], shifts, expected)
        assert stage['minimal_generator_count'] == len(shifts)
        checked.append(i)
    complete = saved.get('complete_minimal_resolution', False)
    if complete:
        assert checked == [1, 2, 3, 4, 5] and shifts == []
        assert saved['minimal_resolution_betti_numbers'] == data['A_betti_numbers']
    return {
        'checked_homological_degrees': checked,
        'complete_resolution_present': complete,
        'weighted_Betti_tables_match': True,
        'coefficient_hashes_homogeneity_and_minimal_entries_checked': True,
        'polynomial_substitutions_recomputed': False,
    }


def verify_compositions(matrix_path, resolution_path, data):
    """Independent exact polynomial audit, with known source generation.

    Mathematical inputs are the established generation by the170 source
    columns and H_A=1/product_{d=2}^7(1-t^d).  The leading-cone checks then
    certify exactness of the displayed differential matrices inductively.
    """
    from collections import defaultdict
    from flint import nmod_mpoly_ctx

    start = monotonic()
    scalar = nmod_mpoly_ctx.get(tuple('X'+str(i) for i in range(1, 7)), 7, 'lex')
    zero = scalar.constant(0)

    @lru_cache(None)
    def exponent(code):
        answer = []
        for _ in range(6):
            answer.append(code % 64)
            code //= 64
        assert code == 0
        return tuple(answer)

    def degree(e):
        return sum(w*a for w, a in zip(PARAMETER_DEGREES, e))

    def native_vector(record, shifts, minimal=False):
        pieces = defaultdict(dict)
        for position, code, coefficient in record['terms']:
            assert 0 <= position < len(shifts) and 0 < coefficient < 7
            if minimal:
                assert code > 0
            e = exponent(code)
            assert shifts[position]+degree(e) == record['degree']
            assert e not in pieces[position]
            pieces[position][e] = coefficient
        return {i: scalar.from_dict(terms) for i, terms in pieces.items()}

    def apply(columns, vector):
        # Positions are dictionary keys.  Only scalar P-polynomials are
        # multiplied; no position variable can enter a product.
        answer, products = {}, 0
        for i, coefficient in vector.items():
            assert i < len(columns)
            for row, value in columns[i].items():
                total = answer.get(row, zero)+coefficient*value
                if total:
                    answer[row] = total
                else:
                    answer.pop(row, None)
                products += 1
        return answer, products

    def zero_composition(left, right, name):
        products = 0
        for j, column in enumerate(right):
            value, count = apply(left, column)
            assert not value, (name, j)
            products += count
        print('PASS:', name, 'zero columns', len(right), flush=True)
        return {'columns': len(right), 'scalar_polynomial_products': products}

    def transformations(columns, lifts, images, name):
        assert len(lifts) == len(images)
        products = 0
        for j, (lift, image) in enumerate(zip(lifts, images)):
            value, count = apply(columns, lift)
            assert value == image, (name, j)
            products += count
        return {'transformations': len(lifts), 'scalar_polynomial_products': products}

    def leading_hilbert(records, shifts):
        # Direct subset inclusion-exclusion, independent of the producer's
        # incremental LCM-union implementation.  This certificate needs
        # at most four minimal leading monomials in a fixed position.
        groups = defaultdict(set)
        for record in records:
            position, power = max((i, exponent(code)) for i, code, _ in record['terms'])
            groups[position].add(power)
        numerator, max_group = Counter(), 0
        for position, monomials in groups.items():
            minimal = [a for a in monomials if not any(
                a != b and all(x <= y for x, y in zip(b, a)) for b in monomials)]
            max_group = max(max_group, len(minimal))
            assert len(minimal) <= 12
            for length in range(1, len(minimal)+1):
                for subset in combinations(minimal, length):
                    lcm = tuple(max(e[i] for e in subset) for i in range(6))
                    numerator[shifts[position]+degree(lcm)] += (-1)**(length+1)
        return clean(numerator), max_group

    raw = resolution_path.read_bytes()
    saved = json.loads(raw)
    assert saved['complete_minimal_resolution']
    assert saved['residue_matrix_sha256'] == EXPECTED_MATRIX_SHA256
    assert [s['homological_degree'] for s in saved['higher_resolution_stages']] == [2, 3, 4, 5]
    shifts0 = [int(d) for d, _ in saved['source_generators']]
    assert len(shifts0) == 170 and saved['source_generators'][0] == [0, 'unit']
    selected = {tuple(label): i for i, (_, label) in
                enumerate(saved['source_generators']) if label != 'unit'}
    assert len(selected) == 169
    root_degree = lambda e: sum((i+1)*a for i, a in enumerate(e))
    box = sorted(product(*(range(n) for n in (2, 2, 2, 3, 6, 7))),
                 key=lambda e: (root_degree(e), e))
    box_shifts = [root_degree(e) for e in box]
    original_columns = [None]*170
    original_columns[0] = {0: scalar.constant(1)}
    digest, seen = hashlib.sha256(), set()
    opener = gzip.open if str(matrix_path).endswith('.gz') else open
    with opener(matrix_path, 'rb') as inp:
        header = json.loads(next(inp))
        assert header['complete'] and header['columns'] == 1008
        for line in inp:
            digest.update(line)
            record = json.loads(line)
            e = tuple(record['input'])
            assert e not in seen
            seen.add(e)
            if e in selected:
                i = selected[e]
                record['degree'] = shifts0[i]
                original_columns[i] = native_vector(record, box_shifts)
    assert len(seen) == 1008 and digest.hexdigest() == EXPECTED_MATRIX_SHA256
    assert all(vector for vector in original_columns)

    records = saved['relation_coefficients']
    differential = [native_vector(r, shifts0, True) for r in records]
    checks = {'d0_d1': zero_composition(original_columns, differential, 'd0*d1')}
    expected_image = combine((1, Counter(shifts0)), (-1, data['A_Hilbert_numerator']))
    first_gb = saved['kernel_groebner_vectors']
    first_numerator, size = leading_hilbert(first_gb, shifts0)
    assert first_numerator == expected_image
    assert first_numerator == {int(d): n for d, n in saved['kernel_hilbert_numerator'].items()}
    same_first_basis = first_gb == saved['higher_resolution_stages'][0]['image_groebner_vectors']
    if not same_first_basis:
        checks['first_kernelGB'] = zero_composition(original_columns,
            [native_vector(r, shifts0, True) for r in first_gb], 'first_kernelGB')
    # If the bases agree, the following stage2 image-lift check certifies
    # every first-kernel GB vector as a combination of the42 relations.
    cones = [{'name': 'first_kernel', 'vectors': len(first_gb),
              'max_minimal_leads_in_position': size, 'full_numerator_match': True}]
    ambient_shifts = shifts0
    current_shifts = [int(r['degree']) for r in records]
    lift_checks = []
    for stage in saved['higher_resolution_stages']:
        i = stage['homological_degree']
        image_records = stage['image_groebner_vectors']
        image_vectors = [native_vector(r, ambient_shifts) for r in image_records]
        image_lifts = [native_vector(r, current_shifts) for r in stage['image_groebner_lifts']]
        lift_checks.append(transformations(differential, image_lifts, image_vectors,
                                          'stage'+str(i)+'_image_lifts'))
        image_numerator, size = leading_hilbert(image_records, ambient_shifts)
        assert image_numerator == expected_image
        assert image_numerator == {int(d): n for d, n in stage['image_hilbert_numerator'].items()}
        cones.append({'name': 'stage'+str(i)+'_image', 'vectors': len(image_records),
                      'max_minimal_leads_in_position': size, 'full_numerator_match': True})
        expected_kernel = combine((1, Counter(current_shifts)), (-1, expected_image))
        kernel_records = stage['kernel_groebner_vectors']
        kernel_numerator, size = leading_hilbert(kernel_records, current_shifts)
        assert kernel_numerator == expected_kernel
        assert kernel_numerator == {int(d): n for d, n in stage['kernel_hilbert_numerator'].items()}
        cones.append({'name': 'stage'+str(i)+'_kernel', 'vectors': len(kernel_records),
                      'max_minimal_leads_in_position': size, 'full_numerator_match': True})
        next_records = stage['relation_coefficients']
        next_differential = [native_vector(r, current_shifts, True) for r in next_records]
        name = 'd'+str(i-1)+'_d'+str(i)
        checks[name] = zero_composition(differential, next_differential, name)
        checks['stage'+str(i)+'_kernelGB'] = zero_composition(differential,
            [native_vector(r, current_shifts, True) for r in kernel_records],
            'stage'+str(i)+'_kernelGB')
        ambient_shifts, current_shifts = current_shifts, [int(r['degree']) for r in next_records]
        differential, expected_image = next_differential, expected_kernel
    assert not differential and not expected_image
    print('PASS: all polynomial compositions, image-GB lifts, and full kernel numerators.', flush=True)
    return {
        'certificate_sha256': hashlib.sha256(raw).hexdigest(),
        'residue_matrix_sha256': digest.hexdigest(),
        'module_positions_stored_separately_from_scalar_polynomials': True,
        'producer_verification_routines_imported': False,
        'differential_compositions': checks,
        'higher_image_GB_transformations': lift_checks,
        'actual_leading_cone_Hilbert_checks': cones,
        'first_kernel_GB_equals_verified_stage2_image_GB': same_first_basis,
        'terminal_kernel_zero': True,
        'mathematical_inputs': ['the established170-source generates A_g',
                                'H_A=1/product_{d=2}^7(1-t^d)'],
        'seconds': round(monotonic()-start, 3),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--matrix', type=Path)
    parser.add_argument('--resolution', type=Path)
    parser.add_argument('--verify-compositions', action='store_true',
                        help='independently verify full polynomial coefficient certificate')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.verify_compositions and not (args.matrix and args.resolution):
        parser.error('--verify-compositions requires both --matrix and --resolution')
    start = monotonic()
    result = homological_data()
    print('PASS: weighted A/C Betti tables, Euler identities, and UCT profiles.')
    print('A_BETTI', result['A_betti_numbers'], 'C_BETTI', result['C_betti_numbers'])
    print('INTEGRAL_PARAMETER_HOMOLOGY_TORSION', result['integral_parameter_homology_torsion_dimensions'])
    print('REGULARITY_A_AND_C', result['regularity_A_and_C'])
    if args.matrix:
        result['matrix_specialization'] = specialized_data(args.matrix, result)
        print('PASS: streamed specialization ranks112/113 and derived Smith profiles32/31.')
    if args.resolution:
        result['resolution_comparison'] = compare_resolution(args.resolution, result)
        print('PASS: saved coefficient certificate agrees with the weighted tables.')
    if args.verify_compositions:
        result['independent_polynomial_certificate'] = verify_compositions(
            args.matrix, args.resolution, result)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
        print('RESULT', args.output)
    print('Structural theorems are manuscript inputs; no integral Smith matrix is expanded.')
    print('TOTAL_SECONDS', round(monotonic()-start, 3))


if __name__ == '__main__':
    main()
