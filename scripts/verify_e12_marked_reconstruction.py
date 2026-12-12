#!/usr/bin/env python3
"""Finite exact inputs for the marked-moduli reconstruction arguments.

2026-12-12.  Checks integer intersection matrices, weighted monomial counts,
a dual-number example in characteristic three, Koszul cubes, the fixed
boundary truncation modules, and integral Weierstrass coordinate identities.
The modular ranks are
computed both by SymPy over GF(3) and by a separate integer-list elimination.
These checks do not prove geometric reconstruction, relative ampleness,
descent, or an equivalence of category moduli.
"""

from math import gcd

import sympy as sp
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def check_boundary_intersections():
    # Basis order: O, E_0, E_1, ..., E_8.
    gram = -2 * sp.eye(10)
    for a, b in ((0, 1), (1, 9), (9, 8), (8, 7), (7, 6),
                 (6, 5), (5, 4), (4, 2), (5, 3)):
        gram[a, b] = gram[b, a] = 1
    cartan = -gram[2:10, 2:10]
    r = sp.Matrix([46, 68, 91, 135, 110, 84, 57, 29])
    m = sp.Matrix([2, 3, 4, 6, 5, 4, 3, 2])
    require(cartan.det() == 1, "E8 is unimodular")
    require(cartan * r == sp.ones(8, 1), "E8 Weyl-vector coefficients")
    require((r.T * cartan * r)[0] == 620, "rho squared")
    require(sum(m) == 29, "infinity multiplicities")
    require(all(r[i] <= 23 * m[i] for i in range(8)), "horizontal bound")
    require(gram.det() == -1, "full boundary Gram determinant")

    section = sp.Matrix([1] + [0] * 9)
    fibre = sp.Matrix([0, 1, *list(m)])
    rho = sp.Matrix([0, 0, *list(r)])
    require(gram * fibre == section, "F.O=1 and F.E_i=0")
    require((fibre.T * gram * fibre)[0] == 0, "F squared")
    n = sp.Symbol("n", integer=True)
    hn = n * section + (2 * n + 1) * fibre - rho
    require(gram * hn == sp.Matrix([1, n - 29] + [1] * 8), "H_n intersections")
    square = sp.expand((hn.T * gram * hn)[0])
    require(sp.expand(square - 2 * n * (n + 1) + 620) == 0, "H_n squared")
    require(square.subs(n, 30) == 1240, "H_30 squared")
    require(square.subs(n, 32) == 1492, "H_32 squared")
    require(gcd(1240, 1492) == 4, "odd-prime polarization degrees")
    h_two = hn.subs(n, 31) + fibre
    require((h_two.T * gram * h_two)[0] == 1426, "characteristic-two degree")
    print("PASS: boundary Gram determinant -1, E8 data, all H_n intersections and squares")


def weighted_monomials(degree, weights=(1, 6, 14, 21)):
    if not weights:
        return [()] if degree == 0 else []
    return [(power, *tail)
            for power in range(degree // weights[0] + 1)
            for tail in weighted_monomials(degree - power * weights[0], weights[1:])]


def check_monomial_counts():
    expected = {1: 1, 6: 2, 14: 4, 21: 7, 42: 24}
    # Independent generating-function recurrence, without enumerating tuples.
    coefficients = [1] + [0] * 42
    for weight in (1, 6, 14, 21):
        for degree in range(weight, 43):
            coefficients[degree] += coefficients[degree - weight]
    for degree, count in expected.items():
        monomials = weighted_monomials(degree)
        require(len(monomials) == count == coefficients[degree],
                f"P_{degree} monomial count")
        # R=P/(W) has z-degree at most one in its monic normal form.
        normal_count = sum(powers[3] <= 1 for powers in monomials)
        require(normal_count == count - (degree == 42), f"R_{degree} normal forms")
    print("PASS: P-degrees 1,6,14,21,42 have 1,2,4,7,24 monomials; dim R_42=23")


def rank_mod_prime(rows, prime):
    """Gaussian elimination using only Python integers, independently of SymPy."""
    matrix = [[int(entry) % prime for entry in row] for row in rows]
    if not matrix:
        return 0
    pivot_row = 0
    for column in range(len(matrix[0])):
        pivot = next((r for r in range(pivot_row, len(matrix))
                      if matrix[r][column]), None)
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        inverse = pow(matrix[pivot_row][column], -1, prime)
        matrix[pivot_row] = [(entry * inverse) % prime for entry in matrix[pivot_row]]
        for row in range(pivot_row + 1, len(matrix)):
            multiple = matrix[row][column]
            matrix[row] = [(a - multiple * b) % prime
                           for a, b in zip(matrix[row], matrix[pivot_row])]
        pivot_row += 1
        if pivot_row == len(matrix):
            break
    return pivot_row


def check_characteristic_three():
    w, x, y, z, eps = sp.symbols("w x y z eps")
    f = z**2 - y**3 - y - x**7
    f_prime = f + eps * x**4

    def dual_remainder(expression):
        polynomial = sp.Poly(sp.expand(expression), eps, x, y, z, modulus=3)
        return {powers: int(coefficient) % 3
                for powers, coefficient in polynomial.terms()
                if powers[0] < 2 and int(coefficient) % 3}

    require(not dual_remainder(f_prime.subs(y, y + eps * x**4) - f),
            "f'(x,y+eps*x^4,z)=f in F3[eps]/eps^2")
    require(not dual_remainder(f.subs(y, y - eps * x**4) - f_prime),
            "inverse dual-number substitution")
    require(not dual_remainder(sp.diff(f, y) + 1), "f_y=-1")
    require(not dual_remainder(sp.diff(f_prime, y) + 1), "f'_y=-1")
    image_y = dual_remainder(y + eps * x**4)
    require(max(6 * a + 14 * b + 21 * c for _, a, b, c in image_y) == 24,
            "nilpotent leading coefficient still has polynomial weight 24")
    print("PASS: dual-number substitution/inverse over F3, f_y=-1, nilpotent term of weight 24")

    vector_fields = [(1, 0, 0)]
    vector_fields += [(0, x**i, 0) for i in range(3)]
    vector_fields += [(0, 0, x**i * y) for i in range(2)]
    vector_fields += [(0, 0, x**i) for i in range(4)]
    require(len(vector_fields) == 10, "ten triangular directions")
    gradient = [sp.diff(f, variable) for variable in (x, y, z)]
    directions = [-sum(component * derivative
                       for component, derivative in zip(field, gradient))
                  for field in vector_fields]
    homogeneous_f = z**2 - y**3 - y * w**28 - x**7
    scalar_direction = (w * sp.diff(homogeneous_f, w)).subs(w, 1)
    require(scalar_direction == -28 * y, "positive coefficient-scalar direction")

    # Monic z^2 makes z-degree <=1 a normal form over F3[x,y].
    groebner = sp.groebner([f], z, y, x, modulus=3)
    columns = [sp.Poly(groebner.reduce(sp.expand(expression))[1], x, y, z,
                       modulus=3).as_dict()
               for expression in [*directions, scalar_direction, x**4]]
    basis = sorted(set().union(*(set(column) for column in columns)))
    require(all(powers[2] <= 1 for powers in basis), "monic normal-form basis")
    rows = [[int(column.get(powers, 0)) % 3 for column in columns] for powers in basis]
    for length, expected_rank in ((10, 10), (11, 11), (12, 12)):
        selected = [row[:length] for row in rows]
        sympy_rank = DomainMatrix.from_Matrix(sp.Matrix(selected)).convert_to(GF(3)).rank()
        independent_rank = rank_mod_prime(selected, 3)
        require(sympy_rank == independent_rank == expected_rank,
                f"GF(3) rank for {length} columns")
    print("PASS: Lie ranks G=10, G+scalar=11, G+scalar+x^4=12 (two mod-3 methods)")



def exterior_operators(number):
    """Integer wedge/contraction matrices, with subsets in binary order."""
    size = 1 << number
    wedge, contract = [], []
    for index in range(number):
        e, iota = sp.zeros(size), sp.zeros(size)
        for mask in range(size):
            sign = (-1) ** ((mask & ((1 << index) - 1)).bit_count())
            if mask & (1 << index):
                iota[mask ^ (1 << index), mask] = sign
            else:
                e[mask | (1 << index), mask] = sign
        wedge.append(e)
        contract.append(iota)
    return wedge, contract


def check_koszul_cubes_and_shift():
    weights = (1, 6, 14, 21)
    subset_sums = [sum(weights[i] for i in range(4) if mask & (1 << i))
                   for mask in range(16)]
    require(sum(weights) == 42, "Koszul weight span")
    require(min(subset_sums[:-1]) == 0 and max(subset_sums[:-1]) == 41,
            "proper cube vertices lie in the preceding 42 twists")
    require(min(subset_sums[1:]) == 1 and max(subset_sums[1:]) == 42,
            "nonempty cube vertices lie in the following 42 twists")
    e, iota = exterior_operators(4)
    identity = sp.eye(16)
    for i in range(4):
        for j in range(4):
            require(iota[i] * e[j] + e[j] * iota[i] == (identity if i == j else sp.zeros(16)),
                    "integer Clifford relation")
            require(iota[i] * iota[j] + iota[j] * iota[i] == sp.zeros(16),
                    "Koszul differential squares to zero")
    coordinates = sp.symbols("w x y z")
    differential = sum((a * b for a, b in zip(coordinates, iota)), sp.zeros(16))
    for j in range(4):
        require(differential * e[j] + e[j] * differential == coordinates[j] * identity,
                "local contraction of the Koszul cube")
    x, y, z, w, v = sp.symbols("x y z w V")
    odd_z = iota[2] - e[2]
    require(odd_z * odd_z == -identity, "invertible odd z operator")
    for a in range(1, 7):
        for b in range(1, 3):
            delta = (x**a * iota[0] - x**(7-a) * e[0]
                     + y**b * iota[1] - y**(3-b) * e[1]
                     + z * (iota[2] + e[2]) + w * iota[3] + v * e[3])
            require(delta * odd_z + odd_z * delta == sp.zeros(16),
                    "odd z operator anticommutes for all twelve MF")
    print("PASS: 42-twist Koszul cubes and integer contractions; odd z shift for all twelve MF")


def boundary_truncation_matrices(cutoff):
    """The normal form in Z[x,y,z]/(z^2-y^3-x^7), with degree < cutoff."""
    basis = sorted((a, b, c) for a in range(cutoff // 6 + 1)
                   for b in range(cutoff // 14 + 1) for c in (0, 1)
                   if 6*a + 14*b + 21*c < cutoff)
    position = {term: index for index, term in enumerate(basis)}
    matrices = []
    for variable in range(3):
        matrix = sp.zeros(len(basis))
        for column, (a, b, c) in enumerate(basis):
            if variable == 0:
                terms = [(a+1, b, c)]
            elif variable == 1:
                terms = [(a, b+1, c)]
            elif c == 0:
                terms = [(a, b, 1)]
            else:
                terms = [(a, b+3, 0), (a+7, b, 0)]
            for term in terms:
                if term in position:
                    matrix[position[term], column] += 1
        matrices.append(matrix)
    return basis, matrices


def check_boundary_truncations():
    x, y, z = sp.symbols("x y z")
    largest = 0
    for cutoff in range(1, 44):
        basis, (xx, yy, zz) = boundary_truncation_matrices(cutoff)
        size = len(basis)
        zero, identity = sp.zeros(size), sp.eye(size)
        largest = max(largest, size)
        require(xx * yy == yy * xx and yy * zz == zz * yy and zz * xx == xx * zz,
                "commuting boundary multiplication matrices")
        require(zz**2 - yy**3 - xx**7 == zero, "integral boundary equation")
        dimensions = [0] * cutoff
        dimensions[0] = 1
        for weight in (6, 14):
            for degree in range(weight, cutoff):
                dimensions[degree] += dimensions[degree-weight]
        expected = sum(dimensions) + sum(dimensions[:max(0, cutoff-21)])
        require(size == expected, "boundary truncation rank")
        bx = -sum((x**(6-k) * xx**k for k in range(7)), zero)
        by = -sum((y**(2-k) * yy**k for k in range(3)), zero)
        bz = z * identity + zz
        potential = ((x * identity - xx) * bx
                     + (y * identity - yy) * by + (z * identity - zz) * bz)
        require(potential.applyfunc(sp.expand) == (z**2-y**3-x**7) * identity,
                "divided differences define the fixed Tate potential")
    require(largest == 23 and len(boundary_truncation_matrices(43)[0]) == 23,
            "maximum rank through cutoff 43")
    print("PASS: all 43 integral boundary truncations, commuting actions and Tate identities; max rank 23")


def check_global_weierstrass_normal_form():
    """Check finite algebraic inputs; Tate's algorithm remains a theorem input."""
    y, z = sp.symbols("y z")
    a1, a2, a3, a4, a6 = coefficients = sp.symbols("a1 a2 a3 a4 a6")
    r, s, q = sp.symbols("r s q")
    original = z**2 + a1*y*z + a3*z - y**3 - a2*y**2 - a4*y - a6
    substituted = sp.expand(original.subs({y: y+r, z: z+s*y+q}, simultaneous=True))
    expected = (
        a1 + 2*s,
        a2 - s*a1 + 3*r - s**2,
        a3 + r*a1 + 2*q,
        a4 - s*a3 + 2*r*a2 - (q+r*s)*a1 + 3*r**2 - 2*s*q,
        a6 + r*a4 + r**2*a2 + r**3 - q*a3 - r*q*a1 - q**2,
    )
    rebuilt = (z**2 + expected[0]*y*z + expected[2]*z - y**3
               - expected[1]*y**2 - expected[3]*y - expected[4])
    require(sp.expand(substituted-rebuilt) == 0,
            "five coordinate identities from direct integral substitution")
    variables = (*coefficients, r, s, q)
    # Section degrees on the original P1: a_i in O(2i), r/s/q in O(4/2/6).
    degrees = (2, 4, 6, 8, 12, 4, 2, 6)
    # Relative error after approximating r/s/q modulo pi^(5/3/7).
    valuations = (1, 2, 3, 4, 5, 5, 3, 5)
    lower_bounds = []
    for i, expression in zip((1, 2, 3, 4, 6), expected):
        polynomial = sp.Poly(expression, *variables, domain=sp.ZZ)
        require(all(sum(a*b for a, b in zip(powers, degrees)) == 2*i
                    for powers, _ in polynomial.terms()),
                f"global section degree for a_{i}")
        old = coefficients[(1, 2, 3, 4, 6).index(i)]
        difference = sp.Poly(expression-old, *variables, domain=sp.ZZ)
        lower_bounds.append(min(sum(a*b for a, b in zip(powers, valuations))
                                for powers, _ in difference.terms()))
    require(lower_bounds == [3, 4, 5, 6, 8], "all five jet-error bounds")

    rl, sl, ql, rg, sg, qg = sp.symbols("rl sl ql rg sg qg")
    dr, ds, dq = rg-rl, sg-sl, qg-ql-sl*(rg-rl)
    require(sp.expand((y+dr)+rl - (y+rg)) == 0, "relative y-coordinate")
    require(sp.expand((z+ds*y+dq)+sl*(y+dr)+ql - (z+sg*y+qg)) == 0,
            "relative z-coordinate including the cross term")
    er, eq, local_s = sp.symbols("er eq local_s")
    relative_q = sp.Poly(eq-local_s*er, er, eq, local_s, domain=sp.ZZ)
    relative_order = min(sum(a*b for a, b in zip(powers, (5, 7, 0)))
                         for powers, _ in relative_q.terms())
    require(relative_order == 5, "relative q has order >=5, not necessarily >=7")

    # The complete jets of sections of O(d) at infinity have basis 1,...,pi^d.
    for degree in (2, 4, 6):
        matrix = sp.Matrix([[int(row == degree-col) for col in range(degree+1)]
                            for row in range(degree+1)])
        require(abs(matrix.det()) == 1, f"integral full-jet matrix for O({degree})")

    coefficient_weights = (7, 14, 21, 28, 42)
    degree_bounds = (1, 2, 3, 4, 7)
    require(tuple(2*i-v for i, v in zip((1, 2, 3, 4, 6), (1, 2, 3, 4, 5)))
            == degree_bounds, "Tate valuations give the five degree bounds")
    require(tuple(weight//6 for weight in coefficient_weights) == degree_bounds,
            "weighted homogenisation has nonnegative w-exponents")
    require(sum(bound+1 for bound in degree_bounds)-1 == 21,
            "twenty-one parameters after fixing the x^7 coefficient")
    c, t = sp.symbols("c t", nonzero=True)
    leading = z**2-y**3-c*t**7
    normalised = c**6*leading.subs({t: t/c, y: y/c**2, z: z/c**3}, simultaneous=True)
    require(sp.expand(normalised-(z**2-y**3-t**7)) == 0,
            "root-free leading-coefficient normalisation")
    print("PASS: integral Weierstrass substitutions; jet errors (3,4,5,6,8); "
          "global degree bounds (1,2,3,4,7); root-free normalisation")


def main():
    check_boundary_intersections()
    check_monomial_counts()
    check_characteristic_three()
    check_koszul_cubes_and_shift()
    check_boundary_truncations()
    check_global_weierstrass_normal_form()
    print("Finite checks only; geometric reconstruction and moduli equivalences require the proofs.")


if __name__ == "__main__":
    main()
