#!/usr/bin/env python3
"""Exact cyclic-gap complexes for T_2(Z[A6] tensor Z[A2]), v0.23.

2026-12-12 / v0.23. Requires only the Python standard library.

This only uses integer arithmetic and unit chain contractions.  The comparison
with a split square-zero Hochschild sector is a separate mathematical input.
For r dual factors, cochain internal degree is 2-2r.  Under the LU effective
geometric action, the corresponding positive coefficient weight is r-1.

Default: audit every finite initial value required by the integral Serre-period
proof, preserve the earlier sectors 2,3,4,7, and check the complete HH^2/HH^3
weight tables from the proved all-sector formula.  Sector 8 is an optional
independent direct check (about 20 seconds and 650 MiB in the reference run).
The all-sector theorem uses integral Serre periodicity and the fixed-basis
Lefschetz formula; finite enumeration alone does not prove its unbounded scope.
"""
from collections import defaultdict
from heapq import heappush, heappop
from itertools import combinations
from math import gcd
from pathlib import Path
from time import monotonic
import argparse
import hashlib
import json


def add_scaled(target, source, factor):
    for row, coefficient in source.items():
        value = target.get(row, 0) + factor * coefficient
        if value:
            target[row] = value
        else:
            target.pop(row, None)


def apply_matrix(matrix, vector):
    answer = {}
    for col, coefficient in vector.items():
        add_scaled(answer, matrix[col], coefficient)
    return answer


def assert_complex(matrices):
    for degree in range(2, len(matrices)):
        for column in matrices[degree].values():
            assert not apply_matrix(matrices[degree - 1], column)


def gap_bases(n, r):
    """Enumerate admissible cycles, not the n^r 2^r ambient tuples."""
    bases = [[] for _ in range(r + 1)]

    def extend(starts, eps):
        if len(starts) == r:
            for last in (0, 1):
                if 0 <= starts[0] - last <= starts[-1]:
                    e = tuple(eps + [last])
                    bases[sum(e)].append((tuple(starts), e))
            return
        for e in (0, 1):
            for following in range(e, min(n, starts[-1] + e + 1)):
                extend(starts + [following], eps + [e])

    for initial in range(n):
        extend([initial], [])
    for basis in bases:
        basis.sort()
    return bases


def gap_complex(n, r):
    bases = gap_bases(n, r)
    indices = [{item: i for i, item in enumerate(b)} for b in bases]
    differentials = [{} for _ in bases]
    rotations = [{} for _ in bases]
    for degree, basis in enumerate(bases):
        for col, (starts, eps) in enumerate(basis):
            boundary = {}
            for i, e in enumerate(eps):
                if not e:
                    continue
                new_eps = list(eps)
                new_eps[i] = 0
                new_eps = tuple(new_eps)
                sign = (-1) ** sum(eps[:i])
                first = (starts, new_eps)
                if first in indices[degree - 1]:
                    row = indices[degree - 1][first]
                    boundary[row] = boundary.get(row, 0) + sign
                new_starts = list(starts)
                new_starts[(i + 1) % r] -= 1
                second = (tuple(new_starts), new_eps)
                if second in indices[degree - 1]:
                    row = indices[degree - 1][second]
                    boundary[row] = boundary.get(row, 0) - sign
            differentials[degree][col] = {
                row: value for row, value in boundary.items() if value
            }
            shifted = (starts[1:] + starts[:1], eps[1:] + eps[:1])
            sign = (-1) ** (eps[0] * sum(eps[1:]))
            rotations[degree][col] = (indices[degree][shifted], sign)
    assert_complex(differentials)
    for degree in range(1, r + 1):
        for col, boundary in differentials[degree].items():
            rotated_col, sign = rotations[degree][col]
            left = {row: sign * value for row, value in
                    differentials[degree][rotated_col].items()}
            right = {}
            for row, value in boundary.items():
                new_row, row_sign = rotations[degree - 1][row]
                right[new_row] = right.get(new_row, 0) + row_sign * value
            assert left == {i: a for i, a in right.items() if a}
    for rotation in rotations:
        for start in rotation:
            position, sign = start, 1
            for _ in range(r):
                position, new_sign = rotation[position]
                sign *= new_sign
            assert (position, sign) == (start, 1)
    return bases, differentials, rotations


def unit_reduce(differentials, homology_degree):
    """Sparse Schur cancellations at integer units, with contraction history.

    Keep only the records needed to lift/project degree homology_degree vectors.
    No averaging over the cyclic group, finite-field rank, or division by a
    nonunit is used.
    """
    matrices = [{j: dict(c) for j, c in d.items()} for d in differentials]
    incidence = [defaultdict(dict) for _ in matrices]
    for k, d in enumerate(matrices):
        for j, col in d.items():
            for i, a in col.items():
                incidence[k][i][j] = a
    history = []
    pivot_records = []
    max_entry = 1
    began = monotonic()
    for degree in range(1, len(matrices)):
        d, rows = matrices[degree], incidence[degree]
        heap = []
        versions = defaultdict(int)

        def refresh(col):
            versions[col] += 1
            if col not in d:
                return
            candidates = ((
                (len(d[col]) - 1) * (len(rows[row]) - 1),
                len(rows[row]), row, value,
            ) for row, value in d[col].items() if abs(value) == 1)
            best = min(candidates, default=None)
            if best is not None:
                score, row_length, row, value = best
                heappush(heap, (score, row_length, col, row,
                                versions[col], value))

        for col in d:
            refresh(col)
        stage_pivots = 0
        while heap:
            _, _, source, target, version, unit = heappop(heap)
            if source not in d or versions[source] != version:
                continue
            assert d[source][target] == unit and abs(unit) == 1
            pivot_column = dict(d[source])
            pivot_row = dict(rows[target])
            if degree in (homology_degree, homology_degree + 1):
                history.append((degree, source, target, unit,
                                pivot_row if degree == homology_degree
                                else pivot_column))
            pivot_records.append((degree, source, target, unit))
            affected_rows = set(pivot_column)
            affected_cols = set(pivot_row)
            # Replace every other column j by j - d[target,j]/unit * source.
            for col, entry in pivot_row.items():
                if col == source:
                    continue
                for row, value in pivot_column.items():
                    result = d[col].get(row, 0) - entry * unit * value
                    if result:
                        d[col][row] = result
                        rows[row][col] = result
                        max_entry = max(max_entry, abs(result))
                    else:
                        d[col].pop(row, None)
                        rows[row].pop(col, None)
            for row in pivot_column:
                rows[row].pop(source, None)
            del d[source]
            assert not rows[target]
            rows.pop(target)
            # Chain contraction changes adjacent maps only by deletion.
            for row in matrices[degree - 1][target]:
                incidence[degree - 1][row].pop(target)
            del matrices[degree - 1][target]
            if degree + 1 < len(matrices):
                for col in incidence[degree + 1].pop(source, {}):
                    matrices[degree + 1][col].pop(source)
            for row in affected_rows:
                affected_cols.update(rows.get(row, {}))
            for col in affected_cols:
                refresh(col)
            stage_pivots += 1
        assert_complex(matrices)
        print(f"degree {degree}: {stage_pivots} unit cancellations; "
              f"remaining {[len(m) for m in matrices]}; "
              f"{monotonic()-began:.2f}s", flush=True)
    return matrices, history, pivot_records, max_entry


def lift_homology(vector, history, degree):
    answer = dict(vector)
    for k, source, target, unit, row_or_col in reversed(history):
        if k == degree:
            value = -unit * sum(a * answer.get(j, 0)
                               for j, a in row_or_col.items() if j != source)
            assert source not in answer
            if value:
                answer[source] = value
        else:
            assert k == degree + 1 and target not in answer
    return answer


def project_homology(vector, history, degree):
    answer = dict(vector)
    for k, source, target, unit, row_or_col in history:
        if k == degree:
            answer.pop(source, None)
        else:
            assert k == degree + 1
            value = answer.pop(target, 0)
            if value:
                add_scaled(answer, {i: a for i, a in row_or_col.items()
                                    if i != target}, -unit * value)
    return answer


def determinant(matrix):
    """Exact Bareiss determinant, including the empty determinant."""
    a = [list(row) for row in matrix]
    n, denominator, sign = len(a), 1, 1
    if not n:
        return 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = value * a[i][j] - a[i][k] * a[k][j]
                assert numerator % denominator == 0
                a[i][j] = numerator // denominator
            a[i][k] = 0
        denominator = value
    return sign * a[-1][-1]


def smith_by_minors(matrix):
    n = len(matrix)
    determinantal_divisors = [1]
    for size in range(1, n + 1):
        divisor = 0
        for rows in combinations(range(n), size):
            for cols in combinations(range(n), size):
                minor = [[matrix[i][j] for j in cols] for i in rows]
                divisor = gcd(divisor, determinant(minor))
                if divisor == 1:
                    break
            if divisor == 1:
                break
        determinantal_divisors.append(divisor)
    invariants = [determinantal_divisors[i] // determinantal_divisors[i - 1]
                  if determinantal_divisors[i - 1] else 0
                  for i in range(1, n + 1)]
    return invariants, determinantal_divisors


def matrix_product(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def gap_homology_formula(n, m):
    """The theorem's integral initial values + S^(n+1)=[n-1]."""
    assert n in (2, 6) and m >= 1
    p = n + 1
    divisible = int(m % p == 0)
    return m - 1 - 2 * (m // p) + divisible, n if divisible else 1


def sector_formula(m):
    """Proved all-sector model, not a substitute for its mathematical proof."""
    assert m >= 1
    h = sum(gap_homology_formula(n, m)[0] for n in (2, 6))
    q = h - m + 1
    g = gcd(m, 21)
    if g == 1:
        differential = 0 if m % 2 else 2
    elif g in (3, 7) and m % 2:
        differential = g
    else:
        differential = None
    cohomology = {}
    if differential == 0:
        cohomology[q] = {"free_rank": 1, "cyclic_torsion": []}
        cohomology[q + 1] = {"free_rank": 1, "cyclic_torsion": []}
    elif differential is not None:
        cohomology[q + 1] = {"free_rank": 0, "cyclic_torsion": [differential]}
    return {
        "dual_factors": m, "coefficient_weight": m - 1,
        "internal_degree": 2 - 2*m, "q": q, "gcd_m_21": g,
        "minimal_differential": differential,
        "integral_cohomology": cohomology,
    }


def all_weights_certificate():
    """Finite arithmetic consequences of the proved formula and q>=m/21-1."""
    hh2 = {"free": [], "2_torsion": [], "3_torsion": [], "7_torsion": []}
    hh3 = []
    hh1 = []
    for m in range(2, 85):
        data = sector_formula(m)
        q, groups = data["q"], data["integral_cohomology"]
        assert 21 * (q + 1) >= m
        assert q >= 1
        if 1 in groups:
            hh1.append(m-1)
        if 2 in groups:
            assert m <= 63
            group = groups[2]
            if group["free_rank"]:
                hh2["free"].append(m-1)
            for p in group["cyclic_torsion"]:
                hh2[f"{p}_torsion"].append(m-1)
        if 3 in groups:
            assert groups[3] == {"free_rank": 1, "cyclic_torsion": []}
            hh3.append(m-1)
    expected = {
        "free": [4, 10, 12, 16, 18, 22, 24, 28, 30, 36, 42],
        "2_torsion": [1, 3, 7, 9, 15, 21],
        "3_torsion": [2, 8, 14],
        "7_torsion": [6],
    }
    assert hh2 == expected
    assert hh3 == hh2["free"]
    assert not hh1
    for m in range(1, 43):
        old, new = sector_formula(m), sector_formula(m + 42)
        assert new["q"] == old["q"] + 2
        assert new["minimal_differential"] == old["minimal_differential"]
    return {
        "proof_inputs": [
            "Groth-Stovicek arXiv:1409.5003 Cor5.20, Rem5.21, Thm7.7, Rem7.8",
            "Integral gap initial values n=6,m=1..6 and n=2,m=1..2",
            "supertrace(rho_m^k)=Euler(D_n,gcd(m,k)); no cyclic averaging",
            "tensor rotation characteristic polynomial Phi_gcd(m,21)",
            "prime/unit determinants determine the integer Smith invariants",
        ],
        "odd_internal_cochain_complex_zero": True,
        "HH2_search_bound_from_proved_inequality": 63,
        "HH3_search_bound_from_proved_inequality": 84,
        "HH1_all_negative_internal_over_Z": 0,
        "HH2_weights_over_Z": hh2,
        "HH3_free_rank_one_weights_over_Z": hh3,
        "q_first_21_values": [sector_formula(m)["q"] for m in range(1, 22)],
        "weight_period": 42,
        "cohomological_degree_change_per_period": 2,
    }


def audit_factor(n, r, expected_degree, expected_rank, full_certificate=False):
    began = monotonic()
    bases, d, rotations = gap_complex(n, r)
    print(f"A{n}, r={r}: built and audited dimensions "
          f"{[len(b) for b in bases]} in {monotonic()-began:.2f}s", flush=True)
    residual, history, pivots, max_entry = unit_reduce(d, expected_degree)
    dimensions = [len(m) for m in residual]
    assert dimensions == [expected_rank if k == expected_degree else 0
                          for k in range(r + 1)]
    assert not any(col for m in residual for col in m.values())
    survivors = sorted(residual[expected_degree])
    homology_rotation = []
    cycles = []
    for survivor in survivors:
        cycle = lift_homology({survivor: 1}, history, expected_degree)
        assert not apply_matrix(d[expected_degree], cycle)
        assert project_homology(cycle, history, expected_degree) == {survivor: 1}
        cycles.append(cycle)
        rotated = {}
        for col, value in cycle.items():
            row, sign = rotations[expected_degree][col]
            rotated[row] = rotated.get(row, 0) + sign * value
        image = project_homology(rotated, history, expected_degree)
        assert set(image).issubset(survivors)
        homology_rotation.append([image.get(i, 0) for i in survivors])
    homology_rotation = [list(row) for row in zip(*homology_rotation)]
    identity = [[int(i == j) for j in range(expected_rank)]
                for i in range(expected_rank)]
    power = identity
    for _ in range(r):
        power = matrix_product(power, homology_rotation)
    assert power == identity
    chain_traces = [sum(sign for j, (i, sign) in rho.items() if i == j)
                    for rho in rotations]
    supertrace = sum((-1)**k * trace for k, trace in enumerate(chain_traces))
    assert supertrace == (-1)**expected_degree * sum(
        homology_rotation[i][i] for i in range(expected_rank))
    answer = {
        "path_vertices": n, "dual_factors": r,
        "chain_dimensions": [len(b) for b in bases],
        "boundary_nonzero_entries": [sum(map(len, matrix.values())) for matrix in d],
        "unit_cancellation_count": len(pivots),
        "largest_entry_during_cancellation": max_entry,
        "remaining_chain_dimensions": dimensions,
        "homology_degree": expected_degree, "homology_rank": expected_rank,
        "surviving_original_basis_indices": survivors,
        "homology_cycles": [{str(k): a for k, a in sorted(c.items())} for c in cycles],
        "rotation_on_homology": homology_rotation,
        "chain_rotation_traces": chain_traces,
        "rotation_supertrace": supertrace,
        "unit_pivots_sha256": hashlib.sha256(
            json.dumps(pivots, separators=(",", ":")).encode()).hexdigest(),
    }
    if full_certificate:
        answer["unit_pivots"] = pivots
    print(f"A{n}, r={r}: homology rotation {homology_rotation}; "
          f"total {monotonic()-began:.2f}s", flush=True)
    return answer


def audit_sector(r, full_certificate=False):
    specifications = [(n, *gap_homology_formula(n, r)) for n in (6, 2)]
    factors = [audit_factor(n, r, degree, rank, full_certificate)
               for n, degree, rank in specifications]
    homology_degree = sum(f["homology_degree"] for f in factors)
    rho1, rho2 = [f["rotation_on_homology"] for f in factors]
    rho = [[rho1[i][j] * rho2[k][ell]
            for j in range(len(rho1)) for ell in range(len(rho2))]
           for i in range(len(rho1)) for k in range(len(rho2))]
    rank = len(rho)
    cone_matrix = [[int(i == j) - (-1)**(r-1) * rho[i][j]
                    for j in range(rank)] for i in range(rank)]
    smith, divisors = smith_by_minors(cone_matrix)
    predicted = sector_formula(r)
    minimal_differential = predicted["minimal_differential"]
    expected_smith = ([1] * rank if minimal_differential is None else
                      [1] * (rank - 1) + [minimal_differential])
    assert smith == expected_smith
    chain_low = homology_degree + r - 1
    internal = 2 - 2*r
    assert chain_low + internal == predicted["q"]
    groups = predicted["integral_cohomology"]
    def group_label(degree):
        group = groups.get(degree)
        if group is None:
            return 0
        if group["free_rank"] == 1 and not group["cyclic_torsion"]:
            return "Z"
        assert group["free_rank"] == 0 and len(group["cyclic_torsion"]) == 1
        return f"Z/{group['cyclic_torsion'][0]}"

    answer = {
        "A_grading": "B in degree0, DB in degree2",
        "LU_effective_geometric_weight": r-1,
        "Hochschild_internal_degree": internal,
        "dual_chain_internal_degree": 2*r,
        "number_of_dual_factors": r,
        "gap_factors": factors,
        "tensor_homology_degree": homology_degree,
        "tensor_homology_rank": rank,
        "tensor_rotation": rho,
        "square_zero_comparison": f"Cone(1-(-1)^{r-1}*rotation)[{r-1}]",
        "reduced_chain_degrees": [chain_low+1, chain_low],
        "reduced_cochain_total_degrees": [chain_low+internal, chain_low+1+internal],
        "chain_boundary": cone_matrix,
        "determinantal_divisors": divisors,
        "Smith_invariants": smith,
        "HH_total1_over_Z": group_label(1),
        "HH_total2_over_Z": group_label(2),
        "HH_total3_over_Z": group_label(3),
        "computation": "Exact integral unit chain contractions; no finite-field rank inference",
        "formal_proof_assistant_used": False,
    }
    print(json.dumps({k: v for k, v in answer.items() if k != "gap_factors"},
                     ensure_ascii=False, indent=2))
    return answer


def audit_weight_six_rectangles():
    """New compact initial values + proved integral Serre period.

    This verifies the finite inputs, not the Serre-period theorem itself.
    At m=7 a rank-one integral rotation satisfying rho^7=1 is +1.
    The r=6 rotation and determinant use the direct existing m=7 certificate.
    """
    import contextlib
    import io
    initial_specs = [(1, 1, 0, 1), (2, 1, 0, 1),
                     (3, 3, 2, 1), (4, 2, 1, 1),
                     (5, 1, 0, 1), (6, 7, 5, 6)]
    initial = []
    for n, m, h, rank in initial_specs:
        with contextlib.redirect_stdout(io.StringIO()):
            initial.append(audit_factor(n, m, h, rank))
    h_at_seven = {}
    for n, m, h, rank in initial_specs:
        assert (7 - m) % (n + 1) == 0
        h_at_seven[n] = h + ((7 - m) // (n + 1)) * (n - 1)
        assert rank == (6 if n == 6 else 1)
    assert h_at_seven == {1: 0, 2: 2, 3: 4, 4: 4, 5: 4, 6: 5}
    rho7 = initial[-1]['rotation_on_homology']
    cone7 = [[int(i == j) - rho7[i][j] for j in range(6)] for i in range(6)]
    smith, divisors = smith_by_minors(cone7)
    assert smith == [1, 1, 1, 1, 1, 7]
    rectangles = []
    for r in range(1, 7):
        for s in range(1, 3):
            q = h_at_seven[r] + h_at_seven[s] - 6
            scalar = 7 if r == 6 else 0
            proper = (r, s) != (6, 2)
            if proper:
                assert q + 1 < 2  # Universal vanishing after any base change.
            rectangles.append({
                'r': r, 's': s, 'low_total_degree': q,
                'high_total_degree': q + 1, 'minimal_differential': scalar,
                'proper_rectangle': proper,
                'HH2_zero_over_every_base_ring': proper,
                'HH1_over_Z': 'Z' if scalar == 0 and q == 0 else 0,
            })
    return {
        'research_version': 'v0.23',
        'coefficient_ring': 'Z',
        'internal_degree': -12,
        'dual_factors': 7,
        'proof_input': 'Integral Serre bimodule period D_(n,m+n+1)=D_(n,m)[n-1]',
        'finite_initial_values': initial,
        'homology_degrees_at_m7': h_at_seven,
        'r6_cone_smith': smith,
        'r6_cone_determinantal_divisors': divisors,
        'rectangles': rectangles,
        'scope': 'Full subcategories I x J only; no assertion for nonrectangular subsets.',
        'formal_proof_assistant_used': False,
    }



def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--factors", type=int, choices=range(2, 9), nargs="+",
                        default=(2, 3, 4, 5, 6, 7))
    parser.add_argument("--output")
    parser.add_argument("--rectangles", action="store_true",
                        help="audit the weight-six restriction to every rectangular full subcategory")
    parser.add_argument("--check", "--check-certificate", dest="check",
                        help="compare the exact regenerated JSON data")
    parser.add_argument("--full-certificate", action="store_true",
                        help="also save every reproducible integer unit pivot")
    args = parser.parse_args()
    if args.output is None:
        args.output = ("build/ams_hh_rectangles.json" if args.rectangles
                       else "build/ams_hh_sectors.json")
    answer = audit_weight_six_rectangles() if args.rectangles else {
        "certificate_version": 2,
        "research_version": "v0.23",
        "coefficient_ring": "Z",
        "m1_initial_factors": [audit_factor(n, 1, 0, 1, args.full_certificate)
                               for n in (6, 2)],
        "sectors": [audit_sector(r, args.full_certificate) for r in args.factors],
        "all_negative_internal_formula": all_weights_certificate(),
    }
    if args.check:
        with open(args.check) as source:
            assert json.load(source) == answer, "saved certificate disagrees"
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w") as out:
        json.dump(answer, out, ensure_ascii=False, separators=(",", ":"))
        out.write("\n")
    print("PASS:", args.output)
    if args.check:
        print("Exact saved-certificate comparison PASS:", args.check)


if __name__ == "__main__":
    main()
