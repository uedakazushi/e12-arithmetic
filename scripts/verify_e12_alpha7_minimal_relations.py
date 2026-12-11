#!/usr/bin/env python3
"""Minimal defining relations of the full quartic alpha_7 invariant algebra.

The previous certificate supplies a COMPLETE 437-relation presentation on
30 minimal generators.  Therefore I/(X)I is supported in its 135 indicated
bidegrees.  We compute it as H_1 of the Koszul complex of those generators
with coefficients in K.  K components are represented directly by the known
34-cone standard basis; the polynomial algebra in 30 variables is never
enumerated.  Every calculation is exact over F_7.

The largest boundary matrix has 2365 rows and 504 columns.  Candidate
relations are converted to Koszul cycles and a minimal subset is selected.
The same script verifies the thirty minimal ideal generators of ker(pi),
giving the full transfer algebra's minimal relations by adding delta times
these thirty generators.  These are algebra relations, distinct from the
30,7,1 Betti numbers over the five-parameter polynomial subring.

Dependencies: Python 3, SymPy, python-flint and the existing certificates.
--output FILE writes a regenerated sparse JSON list of all selected minimal
relations and all bidegree ranks.  No generated output is a required input.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
import json
import hashlib
from math import comb
from pathlib import Path
from time import monotonic

from flint import nmod_mat

import verify_e12_alpha7_relations as previous

EXPECTED_BETTI_BY_F = {
    6: 3, 7: 5, 8: 11, 9: 15, 10: 24, 11: 29, 12: 36,
    13: 38, 14: 40, 15: 35, 16: 32, 17: 23, 18: 18,
    19: 10, 20: 6, 21: 2, 22: 1,
}


def insert(basis, vector):
    p = vector.copy()
    while p:
        i = min(p)
        if i not in basis:
            basis[i] = previous.scale(p, pow(p[i], -1, 7))
            return True
        p = previous.add(p, basis[i], -p[i])
    return False


class MinimalRelations:
    def __init__(self):
        self.certificate = previous.Certificate()
        self.generators = self.certificate.generators
        self.degrees = [g[:2] for g in self.generators]
        self.full_relations = self.certificate.verify_presentation()[3]

    @lru_cache(None)
    def standard_basis(self, m, d):
        """Canonical cone representatives indexed by their ambient leaders."""
        if m < 0 or d < 0 or d > 4*m:
            return {}
        out = {}
        for i, lm in enumerate(self.certificate.leaders):
            e = previous.ambient_unpack(lm)
            mm = m-sum(e)
            dd = d-sum((4-j)*v for j, v in enumerate(e))
            if mm < 0 or dd < 0:
                continue
            for q5 in range(mm//7+1):
                for q4 in range((mm-7*q5)//6+1):
                    for q3 in range((mm-7*q5-6*q4)//2+1):
                        rest = dd-28*q5-18*q4-4*q3
                        if rest < 0 or rest % 2:
                            continue
                        q2 = rest//2
                        q1 = mm-7*q5-6*q4-2*q3-2*q2
                        if q1 < 0:
                            continue
                        powers = (q1, q2, q3, q4, q5)
                        leader = lm+previous.ambient_pack((7*q5, 6*q4, 2*q3, 2*q2, q1))
                        # The division certificate chooses the first cone.
                        out.setdefault(leader, (powers, i))
        return dict(sorted(out.items()))

    def coordinates(self, polynomial):
        normal = self.certificate.normal_form(polynomial)
        result = {}
        for (q1, q2, q3, q4, q5, i), coefficient in normal.items():
            leader = self.certificate.leaders[i]+previous.ambient_pack(
                (7*q5, 6*q4, 2*q3, 2*q2, q1))
            assert leader not in result
            result[leader] = coefficient
        return result

    @lru_cache(maxsize=32768)
    def multiply_generator(self, j, m, d, leader):
        powers, i = self.standard_basis(m, d)[leader]
        polynomial = self.certificate.module_polynomial(powers, i)
        return self.coordinates(previous.mul(self.certificate.g[j], polynomial))

    @lru_cache(maxsize=8192)
    def source_monomial_coordinates(self, monomial):
        p = self.certificate.evaluate_monomial(previous.source_unpack(monomial))
        return self.coordinates(p)

    def cycle(self, relation, row_index):
        """Write each formal monomial as X_i times a monomial, with no division."""
        vector = {}
        for monomial, coefficient in relation.items():
            e = previous.source_unpack(monomial)
            i = next(i for i, n in enumerate(e) if n)
            quotient = monomial-(1 << (previous.SOURCE_BITS*i))
            for leader, c in self.source_monomial_coordinates(quotient).items():
                row = row_index[(i, leader)]
                vector[row] = (vector.get(row, 0)+coefficient*c) % 7
                if not vector[row]:
                    del vector[row]
        return vector

    def boundary_rows(self, m, d, row_index):
        rows = []
        for i, j in combinations(range(30), 2):
            mi, di = self.degrees[i]
            mj, dj = self.degrees[j]
            mm, dd = m-mi-mj, d-di-dj
            for leader in self.standard_basis(mm, dd):
                vector = {}
                for e, c in self.multiply_generator(i, mm, dd, leader).items():
                    vector[row_index[(j, e)]] = c
                for e, c in self.multiply_generator(j, mm, dd, leader).items():
                    row = row_index[(i, e)]
                    vector[row] = (vector.get(row, 0)-c) % 7
                    if not vector[row]:
                        del vector[row]
                rows.append(vector)
        return rows

    def compute(self, independent_rank=True, quiet=False):
        # Verify the enumeration without deriving global generation from a
        # finite window: global generation is already the previous theorem.
        for m in range(27):
            actual = sum(len(self.standard_basis(m, d)) for d in range(4*m+1))
            correction = {0: 6, 1: 2, 2: 6}.get(m % 7, 0)
            assert 7*actual == comb(m+4, 4)+correction

        groups = defaultdict(list)
        for i, r in enumerate(self.full_relations):
            groups[r[2]].append(i)
        assert len(groups) == 135
        table, selected = [], []
        largest = (0, 0)
        for (m, d), indices in sorted(groups.items()):
            row_index = {}
            for i, (mi, di) in enumerate(self.degrees):
                for leader in self.standard_basis(m-mi, d-di):
                    row_index[(i, leader)] = len(row_index)
            n1 = len(row_index)
            boundaries = self.boundary_rows(m, d, row_index)
            n2 = len(boundaries)
            largest = max(largest, (n1, n2))
            matrix = nmod_mat(n2, n1, 7)
            for i, row in enumerate(boundaries):
                for j, c in row.items():
                    matrix[i, j] = c
            rref, rank = matrix.rref()
            inherited = {}
            for i in range(rank):
                row = {j: int(rref[i, j]) for j in range(n1) if rref[i, j]}
                inherited[min(row)] = row
            assert len(inherited) == rank
            if independent_rank:
                exact = {}
                for row in boundaries:
                    insert(exact, row)
                assert len(exact) == rank
            n0 = len(self.standard_basis(m, d))
            expected = n1-n0-rank
            assert expected >= 0
            new = []
            for i in indices:
                if insert(inherited, self.cycle(self.full_relations[i][3], row_index)):
                    new.append(i)
            assert len(new) == expected and len(inherited) == n1-n0
            selected.extend(new)
            table.append((m, d, n0, n1, n2, rank, expected))
            if not quiet and expected:
                print('MINIMAL_RELATIONS', (m, d), expected, 'KOSZUL', (n0, n1, n2, rank), flush=True)
        return selected, table, largest

    def tangent_quadratic_rank(self, selected):
        quadratics = []
        for i in selected:
            relation = self.full_relations[i][3]
            orders = {n: sum(previous.source_unpack(n)) for n in relation}
            assert min(orders.values()) == 2
            quadratics.append({n: c for n, c in relation.items() if orders[n] == 2})
        monomials = sorted(set().union(*(set(q) for q in quadratics)))
        index = {n: i for i, n in enumerate(monomials)}
        matrix = nmod_mat(len(quadratics), len(monomials), 7)
        exact = {}
        for i, q in enumerate(quadratics):
            insert(exact, q)
            for n, c in q.items():
                matrix[i, index[n]] = c
        rank = matrix.rank()
        assert rank == len(exact) == len(selected) == 328
        return rank

    def kernel_pi_generators(self):
        candidates = [(m, d, f'g{i+1}', self.certificate.g[i])
                      for i, (m, d) in enumerate(self.degrees) if i not in (0, 2, 19)]
        a, invariant = self.certificate.g[0], self.certificate.g[2]
        candidates += [(2, 0, 'A2', previous.mul(a, a)),
                       (3, 4, 'AI', previous.mul(a, invariant)),
                       (4, 8, 'I2', previous.mul(invariant, invariant))]
        candidates.sort(key=lambda x: x[:3])
        groups = defaultdict(list)
        for i, candidate in enumerate(candidates):
            groups[candidate[:2]].append(i)
        for (m, d), indices in sorted(groups.items()):
            inherited = {}
            for mi, di, _, polynomial in candidates:
                if mi >= m:
                    continue
                for powers, i in self.standard_basis(m-mi, d-di).values():
                    multiple = previous.mul(polynomial, self.certificate.module_polynomial(powers, i))
                    insert(inherited, self.coordinates(multiple))
            for i in indices:
                assert insert(inherited, self.coordinates(candidates[i][3]))
        assert len(candidates) == 30
        return [(m, d, label) for m, d, label, _ in candidates]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--quiet', action='store_true')
    parser.add_argument('--single-rank', action='store_true', help='omit independent sparse rank verification')
    args = parser.parse_args()
    start = monotonic()
    calculation = MinimalRelations()
    selected, table, largest = calculation.compute(not args.single_rank, args.quiet)
    tau = calculation.kernel_pi_generators()
    quadratic_rank = calculation.tangent_quadratic_rank(selected)
    relation_data = []
    for i in selected:
        _, _, (m, d), polynomial = calculation.full_relations[i]
        relation_data.append({'index_in_full_437': i, 'f_degree': m, 'root_degree': d,
                              'terms': [[list(previous.source_unpack(n)), c]
                                        for n, c in sorted(polynomial.items())]})
    assert len(relation_data) == 328
    assert dict(Counter(r['f_degree'] for r in relation_data)) == EXPECTED_BETTI_BY_F
    assert sum(row[-1] > 0 for row in table) == 98
    assert max(r['f_degree'] for r in relation_data) == 22
    assert max(r['root_degree'] for r in relation_data) == 66
    assert max(4*r['f_degree']+6*r['root_degree'] for r in relation_data) == 484
    additional = []
    for m, d, label in tau:
        monomial = [0]*31
        monomial[30] = 1
        if label.startswith('g'):
            monomial[int(label[1:])-1] = 1
        elif label == 'A2':
            monomial[0] = 2
        elif label == 'AI':
            monomial[0] = monomial[2] = 1
        elif label == 'I2':
            monomial[2] = 2
        else:
            raise AssertionError(label)
        additional.append({'f_degree': m, 'root_degree': d+42, 'terms': [[monomial, 1]]})
    assert len(additional) == 30
    assert max(r['root_degree'] for r in additional) == 75
    assert max(4*r['f_degree']+6*r['root_degree'] for r in additional) == 494
    data = {'field': 7, 'generator_order': [[g[2], g[0], g[1]] for g in calculation.generators],
            'minimal_K_relations': relation_data,
            'koszul_ranks': [{'f_degree': m, 'root_degree': d, 'K0': n0, 'K1': n1,
                             'K2': n2, 'rank_boundary': rank, 'minimal_relations': h1}
                            for m, d, n0, n1, n2, rank, h1 in table],
            'kernel_pi_minimal_generators': tau,
            'minimal_T_additional_relations': additional,
            'tangent_quadratic_rank_K': quadratic_rank,
            'tangent_Hilbert_initial_K': [1, 30, 465-quadratic_rank],
            'tangent_Hilbert_initial_T': [1, 31, 496-quadratic_rank-27],
            'rank_methods': ['flint_rref']+([] if args.single_rank else ['independent_sparse_elimination'])}
    canonical = json.dumps(data, sort_keys=True, separators=(',', ':'))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(canonical+'\n')
    print('PASS: full minimal relation module via all 135 possible bidegrees of the complete presentation.')
    print('MINIMAL_K_RELATION_COUNT', len(selected))
    print('MINIMAL_K_RELATION_F_DEGREES', sorted(Counter(r['f_degree'] for r in relation_data).items()))
    print('MINIMAL_K_RELATION_BIDEGREES', [(m, d, h1) for m, d, _, _, _, _, h1 in table if h1])
    print('MINIMAL_K_MAX_F_ROOT_WEIGHT', max(r['f_degree'] for r in relation_data),
          max(r['root_degree'] for r in relation_data),
          max(4*r['f_degree']+6*r['root_degree'] for r in relation_data))
    print('PASS: exactly 30 minimal K-ideal generators of ker(pi).')
    print('MINIMAL_T_RELATION_COUNT', len(selected)+30)
    print('MINIMAL_T_MAX_F_ROOT_WEIGHT', 22, 75, 494)
    print('TANGENT_HILBERT_INITIAL_K_T', data['tangent_Hilbert_initial_K'], data['tangent_Hilbert_initial_T'])
    print('LARGEST_KOSZUL_MATRIX', largest)
    print('PRESENTATION_SHA256', hashlib.sha256(canonical.encode()).hexdigest())
    print('SECONDS', round(monotonic()-start, 3))
    print('Completeness uses the established full 437-relation presentation, not a finite-window extrapolation.')


if __name__ == '__main__':
    main()
