#!/usr/bin/env python3
"""Exact minimal generators of the pure-septic normalization in characteristic 7.

Let A be the mod-seven reduction of the integral pure-septic invariant ring,
and C=(Sym_F7(A6))^S7 its normalization.  The manuscript proves
C=A[c1] and C/A=F7[Delta]*[c1], where deg(c1)=1 and deg(Delta)=42.
Since c1 is invariant, C/(c1) embeds in F7[c2,...,c6].  Minimal generators
other than c1 can therefore be determined in this five-variable quotient.

We reuse only the existing expansion of the complete 313 candidate family;
the integral 105-generator calculation is NOT run.  The finite computation
through root degree 61 covers every candidate and hence every possible
indecomposable.  Exact polynomial arithmetic over F7 and the full Hilbert
dimensions check each homogeneous component.  No random evaluation is used.

Dependencies: Python 3, python-flint, SymPy, and the existing trace-reduction
and pure-g generator scripts.  --output exports the complete minimal family,
its full coefficient polynomials, all degree counts, and all rank records.
"""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from time import monotonic

from flint import nmod_mpoly_ctx
from verify_e12_pure_g_minimal_generators import (
    EXPECTED_SELECTED as MOD7_MINIMAL_FAMILY, S, all_candidates, cs, insert,
)


MODULUS = 7
SOURCE_BOUND = 61
QUOTIENT = nmod_mpoly_ctx.get(S.names()[1:], MODULUS, "lex")
EXPECTED_Q = {
    1: 1, 4: 1, 6: 2, 8: 1, 9: 1, 10: 1, 11: 1, 12: 2,
    14: 2, 15: 1, 16: 1, 17: 2, 18: 2, 19: 1, 20: 2,
    21: 1, 22: 1, 23: 2, 24: 2, 25: 1, 26: 2, 27: 1,
    28: 1, 29: 2, 30: 2, 31: 1, 32: 2, 33: 1, 34: 1,
    35: 3, 36: 1, 37: 2, 38: 2, 39: 1, 40: 1, 41: 2,
    42: 2, 43: 2, 44: 1, 45: 1, 47: 2, 49: 1, 50: 1,
    53: 1, 55: 1,
}
# The first five entries are exponents of c1,...,c5; the values are the
# allowed exponents of c6.  Together these give the 63 minimal traces.
TRACE_GROUPS = {
    (0, 0, 0, 0, 0): (1, 2, 3, 4, 5),
    (0, 0, 0, 0, 1): (1, 2, 3, 5),
    (0, 0, 0, 0, 2): (0, 1, 2, 3, 4, 5),
    (0, 0, 0, 0, 3): (0, 1, 2, 3, 4, 5),
    (0, 0, 0, 0, 4): (0, 1, 2, 3, 4, 5),
    (0, 0, 0, 0, 5): (0, 1, 2, 3, 4, 5),
    (0, 0, 0, 1, 0): (0,),
    (0, 0, 0, 1, 1): (0,),
    (0, 0, 0, 1, 2): (0,),
    (0, 0, 0, 1, 3): (0,),
    (0, 0, 0, 2, 0): (0, 1, 2, 3, 4, 5),
    (0, 0, 0, 2, 1): (4, 5),
    (0, 0, 1, 0, 4): (0, 1, 2, 3, 4, 5),
    (0, 0, 1, 1, 1): (0, 1, 2, 3, 4, 5),
    (0, 0, 1, 1, 2): (0, 2, 3, 4, 5),
    (0, 1, 0, 1, 0): (0,),
}


def modulo_c1(poly):
    """Exact quotient by the invariant non-zero-divisor c1, not a sample."""
    return QUOTIENT.from_dict({
        exponents[1:]: int(coefficient)
        for exponents, coefficient in poly.terms() if exponents[0] == 0
    })


def hilbert_dimensions(limit):
    """H_C=prod_(j=2)^7(1-t^j)^(-1)+t/(1-t^42); H_(C/c1)=(1-t)H_C."""
    integral = [1] + [0] * limit
    for degree in range(2, 8):
        for n in range(degree, limit + 1):
            integral[n] += integral[n - degree]
    normalization = [integral[n] + int(n % 42 == 1)
                     for n in range(limit + 1)]
    quotient = [normalization[0]] + [
        normalization[n] - normalization[n - 1]
        for n in range(1, limit + 1)
    ]
    assert all(n >= 0 for n in quotient)
    return integral, normalization, quotient


def polynomial_terms(poly):
    return [[[int(e) for e in exponents], int(coefficient)]
            for exponents, coefficient in poly.terms()]


def compute(limit=SOURCE_BOUND, quiet=False):
    started = monotonic()
    original = all_candidates()
    assert len(original) == 313
    assert max(degree for degree, _, _ in original) == SOURCE_BOUND
    candidates = [(int(degree), label, modulo_c1(poly), index, poly)
                  for index, (degree, label, poly) in enumerate(original)]
    integral, normalization, expected = hilbert_dimensions(limit)
    candidates_by_degree = {}
    for item in candidates:
        candidates_by_degree.setdefault(item[0], []).append(item)

    # The formal monomials retained here are products of the selected
    # generators, not merely row-reduced vectors in the ambient polynomial
    # ring.  Their complement is a monomial ideal for the displayed order.
    standard = {0: {(): QUOTIENT.constant(1)}}
    generators = []
    selected = []
    records = []
    for degree in range(1, limit + 1):
        tick = monotonic()
        basis = {}
        border = {}
        for index, (gd, _, poly, _, _) in enumerate(generators):
            for monomial, value in standard[degree - gd].items():
                product = tuple(sorted(monomial + (index,)))
                if product in border:
                    continue
                if any(product[:j] + product[j + 1:]
                       not in standard[degree - generators[product[j]][0]]
                       for j in range(len(product))):
                    continue
                border[product] = poly * value

        def monomial_order(monomial):
            exponents = [0] * len(generators)
            for index in monomial:
                exponents[index] += 1
            return tuple(reversed(exponents))

        accepted = {}
        for monomial, value in sorted(border.items(), key=lambda item: monomial_order(item[0])):
            if insert(basis, value):
                accepted[monomial] = value
        decomposable_rank = len(basis)
        added = 0
        for item in candidates_by_degree.get(degree, []):
            gd, label, poly, old_index, original_poly = item
            if insert(basis, poly):
                accepted[(len(generators),)] = poly
                generators.append(item)
                selected.append({
                    "root_degree": gd,
                    "label": label,
                    "candidate_index_0_based": old_index,
                    "polynomial_in_c1_to_c6": polynomial_terms(original_poly),
                    "image_modulo_c1": polynomial_terms(poly),
                })
                added += 1
        standard[degree] = accepted
        assert len(basis) == len(accepted) == expected[degree], (
            degree, len(basis), expected[degree])
        assert expected[degree] - decomposable_rank == added
        assert added + int(degree == 1) == EXPECTED_Q.get(degree, 0)
        records.append({
            "root_degree": degree,
            "dimension_A": integral[degree],
            "dimension_C": normalization[degree],
            "dimension_C_mod_c1": expected[degree],
            "border_products": len(border),
            "decomposable_rank_mod_c1": decomposable_rank,
            "indecomposables_C_mod_c1": added,
            "indecomposables_C": added + int(degree == 1),
            "candidates_in_degree": len(candidates_by_degree.get(degree, [])),
        })
        if not quiet:
            print("degree", degree, "dim(C/c1)", expected[degree],
                  "border", len(border), "dec", decomposable_rank,
                  "Q(C)", added + int(degree == 1),
                  "seconds", round(monotonic() - tick, 3), flush=True)

    selected.insert(0, {
        "root_degree": 1,
        "label": "c1",
        "candidate_index_0_based": None,
        "polynomial_in_c1_to_c6": polynomial_terms(cs[0]),
        "image_modulo_c1": [],
    })
    counts = sorted(Counter(item["root_degree"] for item in selected).items())
    assert all((item["root_degree"], item["label"]) in MOD7_MINIMAL_FAMILY
               for item in selected[1:])
    if limit == SOURCE_BOUND:
        assert len(selected) == 65
        assert sum(EXPECTED_Q.values()) == 65
        assert max(item["root_degree"] for item in selected) == 55
        assert sum(item["label"] == "Delta" for item in selected) == 1
        assert sum(isinstance(item["label"], tuple) for item in selected) == 63
        assert {item["label"] for item in selected if isinstance(item["label"], tuple)} == {
            prefix + (last,) for prefix, values in TRACE_GROUPS.items() for last in values
        }
        assert all(item["label"][0] == 0 for item in selected
                   if isinstance(item["label"], tuple))
        assert selected[-1]["label"] == (0, 0, 0, 0, 5, 5)
        assert sum(bool(item[2]) for item in candidates) == 204
    data = {
        "coefficient_field": "F7",
        "ambient_variables": list(S.names()),
        "ambient_root_degrees": list(range(1, 7)),
        "source_family": "313 complete pure-g candidates together with c1",
        "source_degree_bound": SOURCE_BOUND,
        "verified_through_root_degree": limit,
        "complete": limit == SOURCE_BOUND,
        "nonzero_candidate_images_modulo_c1": sum(bool(item[2]) for item in candidates),
        "minimal_generator_count": len(selected),
        "highest_minimal_generator_root_degree": max(item["root_degree"] for item in selected),
        "minimal_generator_counts_by_root_degree": counts,
        "minimal_generators": selected,
        "degree_records": records,
        "conductor_minimal_generator_count_over_C": 64 if limit == SOURCE_BOUND else None,
        "conductor_generators_over_C": "c1^2 and the 63 selected trace generators",
        "Hilbert_series_C": "1/prod(j=2..7,1-t^j)+t/(1-t^42)",
        "Hilbert_series_C_mod_c1": "(1-t)*(1/prod(j=2..7,1-t^j)+t/(1-t^42))",
    }
    print("Selected", len(selected), "normalization generators; Q table:", counts, flush=True)
    print("Highest root degree:", data["highest_minimal_generator_root_degree"], flush=True)
    print("Elapsed seconds:", round(monotonic() - started, 3), flush=True)
    print("PASS:", "complete finite candidate coverage" if data["complete"]
          else "explicitly partial degree window", flush=True)
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=SOURCE_BOUND)
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not 1 <= args.limit <= SOURCE_BOUND:
        parser.error("--limit must be between 1 and 61")
    data = compute(args.limit, args.quiet)
    # The expanded family has over 100000 terms.  Compact JSON keeps this
    # optional, deterministically regenerable output reasonably small.
    encoded = (json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
               + "\n").encode()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(encoded)
        print("JSON:", args.output, "bytes:", len(encoded), "SHA256:", sha256(encoded).hexdigest())


if __name__ == "__main__":
    main()
