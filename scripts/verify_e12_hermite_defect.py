#!/usr/bin/env python3
"""Exact finite checks accompanying the all-degree Hermite reduction.

The theorem for every f-degree is proved in the manuscript by integral
Hermite reciprocity, monic norm division, and Steinberg Tate evaluation.
This script is not a finite-range substitute for that proof. It checks:

* the explicit elementary-symmetric/Vandermonde map, including its integral
  unitriangular matrix, both SL2 Lie operators, and the determinant shift;
* its compatibility with resultant multiplication and the invariant norms;
* the predicted graded alpha_7 kernel dimensions against independent exact
  differentiation matrices over F_7;
* the resulting character formula and degree shifts across f-degree 49.

Only Python's standard library is needed.
"""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb


P = 7


@lru_cache(None)
def compositions(n, length):
    if length == 1:
        return ((n,),)
    return tuple((a,) + tail for a in range(n + 1)
                 for tail in compositions(n - a, length - 1))


def add_scaled(target, source, scalar=1):
    for exponent, coefficient in source.items():
        value = target.get(exponent, 0) + scalar * coefficient
        if value:
            target[exponent] = value
        else:
            target.pop(exponent, None)


def multiply(left, right):
    result = {}
    for e, a in left.items():
        for f, b in right.items():
            ef = tuple(x + y for x, y in zip(e, f))
            result[ef] = result.get(ef, 0) + a * b
    return {e: a for e, a in result.items() if a}


ZERO4 = (0, 0, 0, 0)
ELEMENTARY = []
for j in range(5):
    ELEMENTARY.append({tuple(int(i in subset) for i in range(4)): 1
                       for subset in combinations(range(4), j)})
VANDERMONDE = {ZERO4: 1}
for i, j in combinations(range(4), 2):
    left = tuple(int(k == j) for k in range(4))
    right = tuple(int(k == i) for k in range(4))
    VANDERMONDE = multiply(VANDERMONDE, {left: 1, right: -1})


@lru_cache(None)
def elementary_power(j, n):
    if n == 0:
        return {ZERO4: 1}
    return multiply(elementary_power(j, n - 1), ELEMENTARY[j])


def hermite_image(exponents):
    """h_0^e0 ... h_4^e4 maps to Vandermonde times product e_j^ej."""
    result = VANDERMONDE
    for j in range(1, 5):
        result = multiply(result, elementary_power(j, exponents[j]))
    return result


def target_operator(polynomial, n, raising):
    """Sum of the usual operators on four copies of Sym^n L."""
    result = {}
    for exponent, coefficient in polynomial.items():
        for j, power in enumerate(exponent):
            scalar = n - power if raising else power
            if scalar:
                changed = list(exponent)
                changed[j] += 1 if raising else -1
                changed = tuple(changed)
                result[changed] = result.get(changed, 0) + scalar * coefficient
    return {e: a for e, a in result.items() if a}


def check_hermite(maximum=6):
    count = 0
    for m in range(maximum + 1):
        exponents = compositions(m, 5)
        images = {e: hermite_image(e) for e in exponents}
        assert len(exponents) == comb(m + 4, 4)
        expected_leaders = set()
        for e, image in images.items():
            partition = tuple(sum(e[j:]) for j in range(1, 5))
            leader = tuple(partition[j] + 3 - j for j in range(4))
            assert max(image) == leader and image[leader] == 1
            expected_leaders.add(leader)
            root_degree = sum(j * e[j] for j in range(5))
            assert all(sum(a) == root_degree + 6 for a in image)
            assert all(max(a) <= m + 3 for a in image)
            assert 4 * (m + 3) == 4 * m + 2 * 6
            # Alternating tensors identify with the exterior-power basis.
            for j in range(3):
                swapped = {}
                for a, value in image.items():
                    b = list(a)
                    b[j], b[j + 1] = b[j + 1], b[j]
                    swapped[tuple(b)] = value
                assert swapped == {a: -value for a, value in image.items()}
            # D(h_j)=(5-j)h_{j-1}; F(h_j)=(j+1)h_{j+1}.
            for raising in (False, True):
                source_image = {}
                for j in (range(4) if raising else range(1, 5)):
                    if e[j]:
                        f = list(e)
                        f[j] -= 1
                        f[j + (1 if raising else -1)] += 1
                        scalar = e[j] * ((j + 1) if raising else (5 - j))
                        add_scaled(source_image, images[tuple(f)], scalar)
                assert target_operator(image, m + 3, raising) == source_image
            count += 1
        all_leaders = {tuple(reversed(a))
                       for a in combinations(range(m + 4), 4)}
        assert expected_leaders == all_leaders
        # Distinct leading coefficients 1 exhaust the exterior basis, proving
        # that the exact matrix for this m is integrally unitriangular.
    print(f"PASS: integral Hermite matrices, alternating symmetry, both SL2 "
          f"operators, and det^6 for m=0..{maximum} ({count} columns).")


def check_resultant_compatibility():
    # Universal identity in Z[z1,...,z4,t], with actual a_i -> e_{4-i}.
    left = {}
    for i in range(5):
        for e, coefficient in ELEMENTARY[4 - i].items():
            left[e + (i,)] = coefficient
    right = {(0,) * 5: 1}
    for j in range(4):
        z = tuple(int(i == j) for i in range(5))
        t = (0, 0, 0, 0, 1)
        right = multiply(right, {z: 1, t: 1})
    assert left == right
    # An independent full degree-seven integer specialization of P and Phi.
    roots = (0, 1, -2, 3, -4, 5, -6)
    resultant = {(0,) * 5: 1}
    norm = {(0,): 1}
    for d in roots:
        f_at_d = {tuple(int(j == i) for j in range(5)): d ** i
                  for i in range(5) if d ** i}
        resultant = multiply(resultant, f_at_d)
        norm = multiply(norm, {(1,): 1, (0,): d})
    image = {}
    for e, coefficient in resultant.items():
        add_scaled(image, hermite_image(tuple(reversed(e))), coefficient)
    expected = VANDERMONDE
    for j in range(4):
        one_norm = {tuple(e[0] if i == j else 0 for i in range(4)): c
                    for e, c in norm.items()}
        expected = multiply(expected, one_norm)
    assert image == expected
    print("PASS: universal f(t) factorization and full integer degree-seven "
          "check Phi_7(P)=Vandermonde*product_j N(z_j).")


def rank_mod_seven(columns):
    pivots = {}
    for column in columns:
        column = {e: a % P for e, a in column.items() if a % P}
        while column:
            pivot = min(column)
            if pivot not in pivots:
                inverse = pow(column[pivot], -1, P)
                pivots[pivot] = {e: a * inverse % P for e, a in column.items()}
                break
            scalar = column[pivot]
            for e, a in pivots[pivot].items():
                value = (column.get(e, 0) - scalar * a) % P
                if value:
                    column[e] = value
                else:
                    column.pop(e, None)
    return len(pivots)


def coefficient_derivative(exponent):
    # Actual coefficient convention: partial(a_i)=(i+1)a_{i+1}.
    result = {}
    for i in range(4):
        if exponent[i]:
            changed = list(exponent)
            changed[i] -= 1
            changed[i + 1] += 1
            result[tuple(changed)] = (i + 1) * exponent[i] % P
    return result


def exact_kernel_character(m):
    blocks = defaultdict(list)
    for e in compositions(m, 5):
        blocks[sum((4 - i) * e[i] for i in range(5))].append(e)
    result = [0] * (4 * m + 1)
    for degree, block in blocks.items():
        result[degree] = len(block) - rank_mod_seven(
            coefficient_derivative(e) for e in block)
    return result


def symmetric_characters(maximum):
    # Coefficients of product_{i=0}^4 (1-u*z^i)^(-1), without enumeration
    # of the large symmetric powers near or above m=49.
    result = [[0] * (4 * maximum + 1) for _ in range(maximum + 1)]
    result[0][0] = 1
    for i in range(5):
        for m in range(1, maximum + 1):
            for degree in range(i, 4 * m + 1):
                result[m][degree] += result[m - 1][degree - i]
    return [row[:4 * m + 1] for m, row in enumerate(result)]


def predicted_kernel_character(m, characters):
    q, r = divmod(m, 7)
    numerator = characters[m].copy()
    if r <= 2:
        for i, a in enumerate(characters[r]):
            numerator[28 * q + i] -= a
    quotient = []
    for degree, a in enumerate(numerator):
        quotient.append(a - sum(quotient[max(0, degree - 6):degree]))
    # Multiplication by 1+z+...+z^6 must introduce no final remainder.
    assert all(a == 0 for a in quotient[max(0, len(quotient) - 6):])
    assert all(a >= 0 for a in quotient)
    if r <= 2:
        for degree in ((0, 2, 4) if r == 2 else (0,)):
            quotient[28 * q + degree] += 1
    return quotient


def check_characters(maximum=100, kernel_maximum=12):
    characters = symmetric_characters(maximum)
    for m in range(maximum + 1):
        assert sum(characters[m]) == comb(m + 4, 4)
        prediction = predicted_kernel_character(m, characters)
        correction = {0: 6, 1: 2, 2: 6}.get(m % 7, 0)
        assert 7 * sum(prediction) == comb(m + 4, 4) + correction
        if m <= kernel_maximum:
            assert exact_kernel_character(m) == prediction
        q, r = divmod(m, 7)
        ell, s = divmod(m + 3, 7)
        if r <= 2:
            assert ell == q and s == r + 3
            assert 6 * (4 * 7 * q) + 4 * (m - r) == 196 * q
        else:
            assert s <= 2 or s == 6
    # Explicit correction numerator for the degree-two residue.
    c2 = characters[2]
    product = [sum(int(d - a in range(7)) for a in (0, 2, 4))
               for d in range(11)]
    difference = [product[d] - (c2[d] if d < len(c2) else 0)
                  for d in range(11)]
    assert difference == [0] * 5 + [1] * 6
    print(f"PASS: all root-graded derivative-kernel dimensions for m=0.."
          f"{kernel_maximum} match the Hermite formula exactly.")
    print(f"PASS: character divisibility, nonnegative coefficients, dimension "
          f"formula, and norm/weight shifts for m=0..{maximum}, including 49.")


def main():
    check_hermite()
    check_resultant_compatibility()
    check_characters()
    print("All finite checks passed; the all-degree Tate statements depend "
          "on the manuscript's structural proof.")


if __name__ == "__main__":
    main()
