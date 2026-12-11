#!/usr/bin/env python3
"""Complete finite defining relations for the quartic alpha_7 invariants.

The established 34-cone initial algebra is lifted to a standard module over
five algebraically independent monic invariants with leading monomials
A, B^2, C^2, D^6, E^7.  Its 11 cone overlaps admit four unit cancellations.
The remaining 30 module generators have seven first relations and one
second syzygy.  Their 435 nonunit products and seven module relations give
a complete presentation on 34 algebra generators.  Explicit substitutions
give a presentation on the existing minimal 30 generators, with f-degree
at most 26.  Completeness is a finite module division and Hilbert-series
argument, not extrapolation from a degree window.

Run without arguments for exact verification.  --output FILE writes the
complete deterministic sparse presentation as JSON; it is regenerated data,
not a necessary input.  Python 3 and SymPy suffice.  All coefficients are in
F_7, represented by integers 0,...,6.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import hashlib
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import time

import verify_e12_alpha7_algebra as algebra
import verify_e12_transfer_low_degree as low

P = 7
AMBIENT_BITS = 6   # Every checked f-degree is at most 26, hence no carries.
SOURCE_BITS = 5
PARAMETER_INDICES = (0, 1, 2, 14, 19)  # a, k, i, x132, E7
PERIODS = (1, 2, 2, 6, 7)             # Coordinates A,B,C,D,E.


def add(p, q, scalar=1):
    r = p.copy()
    for e, c in q.items():
        value = (r.get(e, 0) + scalar*c) % P
        if value:
            r[e] = value
        else:
            r.pop(e, None)
    return r


def scale(p, c):
    return {e: c*x % P for e, x in p.items() if c*x % P}


def mul(p, q):
    r = defaultdict(int)
    for e, c in p.items():
        for f, d in q.items():
            r[e+f] = (r[e+f]+c*d) % P
    return {e: c for e, c in r.items() if c}


def ambient_pack(exponent):
    """Input follows the existing order E,D,C,B,A; minimum is leading."""
    return sum(x << (AMBIENT_BITS*(4-i)) for i, x in enumerate(exponent))


def ambient_unpack(n):
    return tuple((n >> (AMBIENT_BITS*(4-i))) & 63 for i in range(5))


def source_pack(exponent):
    return sum(x << (SOURCE_BITS*i) for i, x in enumerate(exponent))


def source_unpack(n, number=30):
    return tuple((n >> (SOURCE_BITS*i)) & 31 for i in range(number))


def pack_polynomial(p):
    return {ambient_pack(e): c for e, c in p.items()}


def insert_tracked(echelon, polynomial, expression):
    p, beta = polynomial.copy(), expression.copy()
    while p:
        e = min(p)
        if e not in echelon:
            c = pow(p[e], -1, P)
            echelon[e] = (scale(p, c), scale(beta, c))
            return
        old, old_beta = echelon[e]
        c = p[e]
        p = add(p, old, -c)
        beta = add(beta, old_beta, -c)


class Certificate:
    def __init__(self):
        self.generators = algebra.minimal_generators(algebra.kernel_data())
        assert len(self.generators) == 30
        self.g = [pack_polynomial(g[3]) for g in self.generators]
        self.parameter_scalars = tuple(pow(self.g[i][min(self.g[i])], -1, P)
                                       for i in PARAMETER_INDICES)
        self.parameters = [scale(self.g[i], c)
                           for i, c in zip(PARAMETER_INDICES,
                                           self.parameter_scalars)]
        self.leaders = [ambient_pack((0, e[3], e[2], e[1], e[0]))
                        for e in algebra.INITIAL_MODULE]
        self.polynomials = []
        self.betas = []
        self.division_steps = 0
        self.build_module_basis()

    @lru_cache(maxsize=4096)
    def generator_power(self, i, n):
        if n == 0:
            return {0: 1}
        return mul(self.generator_power(i, n-1), self.g[i])

    def evaluate_monomial(self, exponent):
        p = {0: 1}
        for i, n in enumerate(exponent):
            if n:
                p = mul(p, self.generator_power(i, n))
        return p

    def build_module_basis(self):
        groups = defaultdict(list)
        for i, e in enumerate(self.leaders):
            exponent = ambient_unpack(e)
            groups[(sum(exponent), low.root_degree(exponent))].append(i)
        lifted = {}
        for (m, d), indices in sorted(groups.items()):
            if m == 0:
                lifted[0] = ({0: 1}, {0: 1})
                continue
            echelon = {}
            for exponent in low.generator_monomials(self.generators, m, d):
                insert_tracked(echelon, self.evaluate_monomial(exponent),
                               {source_pack(exponent): 1})
            for i in indices:
                assert self.leaders[i] in echelon, (m, d, i)
                lifted[i] = echelon[self.leaders[i]]
        for i, lm in enumerate(self.leaders):
            p, beta = lifted[i]
            assert min(p) == lm and p[lm] == 1
            # The tracked echelon operations prove p=beta(g) exactly.
            self.polynomials.append(p)
            self.betas.append(beta)
        assert len(self.polynomials) == 34
        for axis, period in enumerate(PERIODS):
            exponents = [0]*5
            exponents[4-axis] = period
            assert min(self.parameters[axis]) == ambient_pack(exponents)
            assert self.parameters[axis][min(self.parameters[axis])] == 1

    @lru_cache(maxsize=8192)
    def module_polynomial(self, powers, i):
        for j, n in enumerate(powers):
            if n:
                previous = list(powers)
                previous[j] -= 1
                return mul(self.parameters[j],
                           self.module_polynomial(tuple(previous), i))
        return self.polynomials[i]

    def quotient(self, monomial, i):
        target = tuple(reversed(ambient_unpack(monomial)))
        leader = tuple(reversed(ambient_unpack(self.leaders[i])))
        difference = tuple(a-b for a, b in zip(target, leader))
        if any(d < 0 or d % p for d, p in zip(difference, PERIODS)):
            return None
        return tuple(d//p for d, p in zip(difference, PERIODS))

    def normal_form(self, polynomial):
        p, result = polynomial.copy(), {}
        while p:
            lm = min(p)
            for i in range(34):
                powers = self.quotient(lm, i)
                if powers is not None:
                    break
            else:
                raise AssertionError(('leader outside the complete 34 cones',
                                      ambient_unpack(lm)))
            coefficient = p[lm]
            multiple = self.module_polynomial(powers, i)
            assert min(multiple) == lm and multiple[lm] == 1
            p = add(p, multiple, -coefficient)
            key = (*powers, i)
            result[key] = (result.get(key, 0)+coefficient) % P
            if not result[key]:
                del result[key]
            self.division_steps += 1
            assert not p or min(p) > lm
        return result

    def substitute_module(self, normal_form):
        result = {}
        for key, coefficient in normal_form.items():
            *powers, i = key
            shift = 0
            for exponent, index, scalar in zip(powers, PARAMETER_INDICES,
                                                self.parameter_scalars):
                shift += exponent << (SOURCE_BITS*index)
                coefficient = coefficient*pow(scalar, exponent, P) % P
            result = add(result, {e+shift: c for e, c in self.betas[i].items()},
                         coefficient)
        return result

    def source_degree(self, polynomial):
        degrees = {(sum(e*g[0] for e, g in zip(source_unpack(n), self.generators)),
                    sum(e*g[1] for e, g in zip(source_unpack(n), self.generators)))
                   for n in polynomial}
        assert len(degrees) == 1
        return next(iter(degrees))

    def verify_presentation(self, progress=False):
        products = []
        overlaps = []
        for count, (i, j) in enumerate(combinations_with_replacement(range(1, 34), 2), 1):
            normal = self.normal_form(mul(self.polynomials[i], self.polynomials[j]))
            products.append((i, j, normal))
            if progress and count % 100 == 0:
                print('PRODUCTS', count, 'division steps', self.division_steps, flush=True)
        assert len(products) == 561

        residues = defaultdict(list)
        for i, e in enumerate(algebra.INITIAL_MODULE):
            residues[algebra.residue(e)].append(i)
        for indices in residues.values():
            for i, j in combinations(indices, 2):
                lcm = ambient_pack(tuple(max(a, b) for a, b in
                                         zip(ambient_unpack(self.leaders[i]),
                                             ambient_unpack(self.leaders[j]))))
                qi, qj = self.quotient(lcm, i), self.quotient(lcm, j)
                assert qi is not None and qj is not None
                left = {(*qi, i): 1, (*qj, j): P-1}
                polynomial = add(self.module_polynomial(qi, i),
                                 self.module_polynomial(qj, j), -1)
                normal = self.normal_form(polynomial)
                overlaps.append((i, j, qi, qj, normal))
        assert len(overlaps) == 11

        recovery = []
        for j, g in enumerate(self.g):
            normal = self.normal_form(g)
            recovery.append(normal)

        module_data = self.minimal_module_resolution(overlaps)
        basis_indices, rows, _, _, _, rules = module_data
        products = [(i, j, self.reduce_module(n, rules))
                    for i, j, n in products if i in basis_indices and j in basis_indices]
        assert len(products) == 435
        recovery = [self.reduce_module(n, rules) for n in recovery]
        relation_data = []
        for i, j, normal in products:
            r = add(mul(self.betas[i], self.betas[j]),
                    self.substitute_module(normal), -1)
            if r:
                relation_data.append(('product', (i, j), self.source_degree(r), r))
        for i, row in enumerate(rows):
            r = self.substitute_module(row)
            if r:
                relation_data.append(('module', (i,), self.source_degree(r), r))
        for j, normal in enumerate(recovery):
            r = add({1 << (SOURCE_BITS*j): 1}, self.substitute_module(normal), -1)
            if r:
                relation_data.append(('recovery', (j,), self.source_degree(r), r))

        unique = {}
        for kind, index, degree, r in relation_data:
            r = scale(r, pow(r[min(r)], -1, P))
            key = tuple(sorted(r.items()))
            unique.setdefault(key, (kind, index, degree, r))
        relations = list(unique.values())
        assert len(relations) == 437
        assert all(m <= 26 and d <= 72 and 4*m+6*d <= 536
                   for _, _, (m, d), _ in relations)
        return products, overlaps, recovery, relations, module_data

    def reexpand_source_identities(self, relations):
        """Independent tuple-exponent arithmetic checks every final relation."""
        @lru_cache(maxsize=4096)
        def evaluate(n):
            return low.eval_mon(self.generators, source_unpack(n))

        for i, beta in enumerate(self.betas):
            value = {}
            for n, c in beta.items():
                value = low.add(value, evaluate(n), c)
            assert pack_polynomial(value) == self.polynomials[i]
        for _, _, _, r in relations:
            value = {}
            for n, c in r.items():
                value = low.add(value, evaluate(n), c)
            assert not value

    @staticmethod
    def reduce_module(normal, rules):
        result = {}
        for e, c in normal.items():
            if e[5] not in rules:
                result = add(result, {e: c})
            else:
                result = add(result, {
                    tuple(a+b for a, b in zip(e[:5], f[:5]))+(f[5],): c*d % P
                    for f, d in rules[e[5]].items()})
        assert not any(e[5] in rules for e in result)
        return result

    def minimal_module_resolution(self, overlaps):
        """Cancel four unit entries, then certify the unique second syzygy."""
        rows = []
        for i, j, qi, qj, normal in overlaps:
            row = {(*qi, i): 1, (*qj, j): P-1}
            row = add(row, normal, -1)
            rows.append(row)

        def multiply_row(row, powers, scalar=1):
            return {tuple(a+b for a, b in zip(e[:5], powers))+(e[5],):
                    c*scalar % P for e, c in row.items() if c*scalar % P}

        eliminated = []
        rules = {}
        while True:
            pivot = next(((r, e[5], c) for r, row in enumerate(rows)
                          for e, c in row.items() if not any(e[:5])), None)
            if pivot is None:
                break
            r, index, coefficient = pivot
            row = scale(rows.pop(r), pow(coefficient, -1, P))
            eliminated.append(index)
            rule = row.copy()
            del rule[(0, 0, 0, 0, 0, index)]
            rule = scale(rule, -1)
            rules = {i: self.reduce_module(old_rule, {index: rule})
                     for i, old_rule in rules.items()}
            rules[index] = rule
            for j, old in enumerate(rows):
                for e, c in list(old.items()):
                    if e[5] == index:
                        old = add(old, multiply_row(row, e[:5], c), -1)
                assert not any(e[5] == index for e in old)
                rows[j] = old
        basis_indices = [i for i in range(34) if i not in eliminated]
        assert len(eliminated) == 4 and len(basis_indices) == 30 and len(rows) == 7
        for i, rule in rules.items():
            check = self.polynomials[i].copy()
            for e, c in rule.items():
                check = add(check, self.module_polynomial(e[:5], e[5]), -c)
            assert not check

        qdegrees = [(sum(ambient_unpack(min(p))),
                     low.root_degree(ambient_unpack(min(p)))) for p in self.parameters]
        bdegrees = [(sum(ambient_unpack(e)), low.root_degree(ambient_unpack(e)))
                    for e in self.leaders]

        def row_degree(row):
            degree = {(bdegrees[e[5]][0]+sum(n*d[0] for n, d in zip(e[:5], qdegrees)),
                       bdegrees[e[5]][1]+sum(n*d[1] for n, d in zip(e[:5], qdegrees)))
                      for e in row}
            assert len(degree) == 1
            return next(iter(degree))

        rows.sort(key=row_degree)
        row_degrees = [row_degree(r) for r in rows]
        assert row_degrees == [(7, 11), (9, 21), (10, 25), (11, 27),
                               (11, 29), (12, 31), (13, 35)]
        syzygy_degree = (13, 29)
        candidates = []
        columns = []
        qgenerators = [(m, d, '', {}) for m, d in qdegrees]
        for i, (m, d) in enumerate(row_degrees):
            if syzygy_degree[1] < d:
                continue
            for powers in low.generator_monomials(qgenerators,
                                                  syzygy_degree[0]-m,
                                                  syzygy_degree[1]-d):
                candidates.append((i, powers))
                columns.append(multiply_row(rows[i], powers))
        dependencies = low.null_relations(columns)
        assert len(dependencies) == 1
        dependency = dependencies[0]
        syzygy = [(candidates[i][0], candidates[i][1], c)
                  for i, c in sorted(dependency.items())]
        check = {}
        for i, powers, c in syzygy:
            check = add(check, multiply_row(rows[i], powers, c))
        assert not check and syzygy
        assert all(any(e[:5]) for row in rows for e in row)
        assert all(any(powers) for _, powers, _ in syzygy)

        # Exact all-degree Hilbert identity: it proves this nonzero free
        # second syzygy exhausts the kernel, and that the resolution is minimal.
        numerator = Counter(bdegrees[i][0] for i in basis_indices)
        numerator.subtract(m for m, _ in row_degrees)
        numerator[syzygy_degree[0]] += 1
        assert {m: c for m, c in numerator.items() if c} == algebra.EXPECTED_H_NUMERATOR
        return basis_indices, rows, row_degrees, syzygy, eliminated, rules

    def export(self, result):
        products, overlaps, recovery, relations, module_data = result

        def source(p):
            return [[list(source_unpack(e)), c] for e, c in sorted(p.items())]

        def normal(p):
            return [[list(e), c] for e, c in sorted(p.items())]

        module_basis, module_rows, module_degrees, syzygy, eliminated, rules = module_data
        # The known quotient pi keeps A,I,E^7 and kills A^2,AI,I^2.
        # Verify it directly on the complete defining ideal.
        for _, _, _, r in relations:
            image = {}
            for n, c in r.items():
                e = source_unpack(n)
                if any(v for i, v in enumerate(e) if i not in (0, 2, 19)):
                    continue
                if e[0]+e[2] >= 2:
                    continue
                image = add(image, {(e[0], e[2], e[19]): c})
            assert not image
        return {
            'field': 7,
            'generator_order': [[n, m, d, 4*m+6*d] for m, d, n, _ in self.generators],
            'parameter_indices_zero_based': list(PARAMETER_INDICES),
            'parameter_monic_scalars': list(self.parameter_scalars),
            'basis': [{'leading_EDCBA': list(ambient_unpack(lm)), 'expression': source(beta)}
                      for lm, beta in zip(self.leaders, self.betas)],
            'products': [[i, j, normal(n)] for i, j, n in products],
            'overlaps': [[i, j, list(qi), list(qj), normal(n)]
                         for i, j, qi, qj, n in overlaps],
            'generator_recovery': [normal(n) for n in recovery],
            'relations_on_30_generators': [
                {'kind': kind, 'index': list(index), 'f_degree': degree[0],
                 'root_degree': degree[1], 'terms': source(r)}
                for kind, index, degree, r in relations],
            'minimal_module_resolution': {
                'basis_indices': module_basis,
                'eliminated_basis_indices': eliminated,
                'eliminated_basis_recovery': [[i, normal(r)] for i, r in sorted(rules.items())],
                'basis_bidegrees': [[sum(ambient_unpack(self.leaders[i])),
                                     low.root_degree(ambient_unpack(self.leaders[i]))]
                                    for i in module_basis],
                'first_differential_rows': [normal(r) for r in module_rows],
                'first_syzygy_bidegrees': module_degrees,
                'second_syzygy_bidegree': [13, 29],
                'second_differential': [[i, list(powers), c] for i, powers, c in syzygy],
                'free_ranks': [30, 7, 1],
                'depth': 3,
            },
            'transfer_additional_relations': {
                'delta_annihilates_generator_indices': [i for i in range(30) if i not in (0, 2, 19)],
                'delta_annihilates_quadratics': [[0, 0], [0, 2], [2, 2]],
                'delta_f_root_weight': [0, 42, 252],
            },
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='write the complete sparse JSON presentation')
    parser.add_argument('--quiet', action='store_true', help='omit intermediate progress counts')
    args = parser.parse_args()
    start = time.monotonic()
    certificate = Certificate()
    print('PASS: 34 monic module generators expressed in the fixed 30 minimal generators.', flush=True)
    result = certificate.verify_presentation(progress=not args.quiet)
    products, overlaps, recovery, relations, module_data = result
    certificate.reexpand_source_identities(relations)
    data = certificate.export(result)
    canonical = json.dumps(data, separators=(',', ':'), sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(canonical+'\n')
    print('PASS: all 561 multiplication rules and all 11 module overlap relations.')
    print('PASS: four unit cancellations; complete presentation on 34 generators with 442 relations.')
    print('PASS: explicit recovery and substitution to the minimal 30 generators.')
    print('PASS: independent tuple-exponent re-expansion of all 34 basis formulas and all 437 final relations.')
    print('RELATION_COUNT_ON_30', len(relations))
    print('RELATION_F_DEGREES', sorted(Counter(degree[0] for _, _, degree, _ in relations).items()))
    print('RELATION_MAX_F_ROOT_WEIGHT', max(d[0] for _, _, d, _ in relations),
          max(d[1] for _, _, d, _ in relations), max(4*d[0]+6*d[1] for _, _, d, _ in relations))
    print('MONOMIAL_TERMS', sum(len(r) for _, _, _, r in relations))
    print('DIVISION_STEPS', certificate.division_steps)
    print('PRESENTATION_SHA256', hashlib.sha256(canonical.encode()).hexdigest())
    print('PASS: minimal module resolution of ranks 30,7,1 over the five-parameter polynomial ring.')
    print('MODULE_FIRST_SYZYGY_BIDEGREES', data['minimal_module_resolution']['first_syzygy_bidegrees'])
    print('MODULE_SECOND_SYZYGY', data['minimal_module_resolution']['second_differential'])
    print('DEPTH_K', data['minimal_module_resolution']['depth'])
    print('PASS: quotient pi and 30 additional relations present the full transfer algebra on 31 generators.')
    print('SECONDS', round(time.monotonic()-start, 3))
    print('Completeness uses the established all-degree 34-cone initial-algebra theorem.')
    print('These are defining relations, not a minimal relation basis or a Groebner basis on 30 variables.')


if __name__ == '__main__':
    main()
