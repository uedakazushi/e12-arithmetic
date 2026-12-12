"""Check six matrix deformations, six separating arcs and the radical.

Compile the C++ companion and pass the resulting executable as an argument.
No deformations of the section equations are used. Only the two previously
published construction scripts and the Python standard library are needed.
"""
import argparse
from io import StringIO
from math import factorial
import subprocess

from verify_e12_section_mf import Z, F, apply, generate, scaled
from verify_e12_section_modules import (
    add, det, inner, mul, neg, power, rank_mod_three, section, sub
)

PAIRS = [(103, 546), (143, 273), (140, 468), (71, 655),
         (119, 656), (143, 275), (131, 78), (145, 80),
         (142, 614), (49, 656), (43, 328), (104, 273)]
LABELS = (1, 2, 3, 4, 5, 8)
ORDERS = (1, 1, 2, 4, 10, 28)
# Each tuple is (order in t, x exponent, y exponent, signed coefficient).
ARCS = [
    [(1, 2, 2, 1)],
    [(1, 1, 2, 1)],
    [(1, 5, 0, 1), (1, 0, 2, 1)],
    [(1, 5, 0, 1), (1, 2, 1, 1)],
    [(1, 4, 1, 1), (1, 0, 2, 1), (2, 1, 2, -1)],
    [(1, 5, 0, 1)]
]


def matrices():
    stream = StringIO()
    for label in LABELS:
        t, c = PAIRS[label-1]
        weights, blocks = generate(t, c, 6)
        # D0' = epsilon D0 = z + T, D1' = D1 epsilon = z - T.
        sign = [blocks[0][i][i, Z] for i in range(22)]
        assert all(v in (1, 2) for v in sign)
        T = {}
        for i, col in blocks[0].items():
            T[i] = {}
            for (j, m), v in col.items():
                if m == Z:
                    assert i == j
                else:
                    assert m[3] == 0
                    T[i][j, m] = mul(v, sign[j])
            other = scaled(blocks[1][i], sign[i])
            assert other.pop((i, Z)) == 1 and other == scaled(T[i], 2)
        for i, col in T.items():
            assert apply(T, col) == {(i, m): v for m, v in F.items()}
        print(label, *weights, sum(map(len, T.values())), file=stream)
        for i, col in T.items():
            for (j, (w, x, y, _)), v in col.items():
                print(j, i, w, x, y, v, file=stream)
    return stream.getvalue()


def constant_term(arc, n, j):
    """[t^n (wxyz)^k] W(t)^k, k=3^j-1, computed over Z."""
    k = 3**j-1

    def recurse(l, remaining, x, y, slots, denominator, sign):
        if l == len(arc):
            if remaining or x < 0 or x % 7 or y < 0:
                return 0
            # The remaining slots contain x^7, y^3 and w^28 y.
            y3 = (y-slots+x//7)//2
            y1 = y-3*y3
            if min(y1, y3) < 0 or y1+y3+x//7 != slots:
                return 0
            den = (denominator*factorial(k//2)*factorial(x//7)
                   * factorial(y1)*factorial(y3))
            assert factorial(k) % den == 0
            return sign * (-1)**(x//7+y3) * (factorial(k)//den)
        order, i, h, a = arc[l]
        return sum(recurse(l+1, remaining-m*order, x-m*i, y-m*h, slots-m,
                           denominator*factorial(m), sign*a**m)
                   for m in range(remaining//order+1))

    return recurse(0, n, k, k, k//2, 1, 1)


def height_matrix():
    result = []
    for arc, n in zip(ARCS, ORDERS):
        row = []
        for j in range(1, 7):
            values = [constant_term(arc, d, j) % (3**j) for d in range(n+1)]
            assert not any(values[:-1])
            q = 3**(j-1)
            assert values[-1] % q == 0
            row.append(values[-1]//q)
        result.append(row)
    diag = [2, 2, 1, 2, 2, 2]
    assert result == [[c*int(i == j) for j in range(6)]
                      for i, c in enumerate(diag)]
    return diag


def determinant(matrix):
    mat = [row[:] for row in matrix]
    d = 1
    for i in range(6):
        j = next(k for k in range(i, 6) if mat[k][i])
        if j != i:
            mat[j], mat[i] = mat[i], mat[j]
            d = neg[d]
        d = mul(d, mat[i][i])
        for k in range(i+1, 6):
            c = mul(mat[k][i], power(mat[i][i], -1))
            mat[k] = [sub(a, mul(c, b)) for a, b in zip(mat[k], mat[i])]
    return d


def radical_table():
    """Map D/3N to F_729 by the orbit of delta_1 under x -> zeta x."""
    basis = [section(*p) for p in PAIRS]
    gram = [[inner(i, j) for j in basis] for i in basis]
    assert det(gram) == 729 and rank_mod_three(gram) == 6

    def vector(t, c):
        s, q = section(t, c), section(t, add(c, 1))
        row = [inner(s, h)-inner(q, h) for h in basis]
        nums = [det(gram[:i]+[row]+gram[i+1:]) for i in range(12)]
        assert all(n % 729 == 0 for n in nums) and all(x % 3 == 0 for x in row)
        return tuple((v//729) % 3 for v in nums)

    table = {(0,)*12: 0}
    t0 = PAIRS[0][0]
    u0 = neg[power(t0, -243)]
    assert u0 == 414
    for j in range(6):
        # zeta has field code 3.
        key = vector(mul(t0, power(3, 2*j)), PAIRS[0][1])
        image = mul(u0, power(3, 4*j))
        for old, v in list(table.items()):
            for x in (1, 2):
                new = tuple((a+x*b) % 3 for a, b in zip(old, key))
                assert new not in table
                table[new] = add(v, mul(x, image))
    assert len(set(table.values())) == len(table) == 729
    count = 0
    for t in range(1, 729):
        if power(t, 252) != add(add(power(t, 224), power(t, 168)), 1):
            continue
        rhs = power(add(power(t, 7), power(t, -21)), 2)
        for c in range(729):
            if sub(power(c, 3), c) == rhs:
                u = table[vector(t, c)]
                assert mul(power(u, 3), t) == 2
                count += 1
    assert count == 756
    return [table[vector(*PAIRS[i-1])] for i in LABELS]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", help="compiled verify_e12_mf_jets.cpp")
    args = parser.parse_args()
    result = subprocess.run([args.executable], input=matrices(), text=True,
                            stdout=subprocess.PIPE, check=True)
    lines = result.stdout.splitlines()
    assert len(lines) == 6
    matrix = []
    for label, line in zip(LABELS, lines):
        name, *values = line.split()
        assert name == 'delta'+str(label) and len(values) == 13
        print(line)
        row = []
        for index, order in zip((9, 8, 10, 11, 12, 2), ORDERS):
            degree, value = map(int, values[index].split(':'))
            assert order == degree
            row.append(value)
        matrix.append(row)
    diagonal = height_matrix()
    us = radical_table()
    assert us == [414, 34, 513, 174, 326, 374]
    assert determinant(matrix) == 565
    for row, u in zip(matrix, us):
        assert row == [mul(neg[c], power(u, 3**j-3))
                       for j, c in enumerate(diagonal)]
    print("det = 565, height diagonal", diagonal)
    print("u =", us, "verified the character on all 756 short labels")


if __name__ == "__main__":
    main()
