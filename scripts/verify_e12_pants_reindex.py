#!/usr/bin/env python3
"""Finite checks for the four-line cover and the grading shift.

Use the project virtualenv.  No disk counts, analytic continuation or
comparison in the derived category are certified by these computations.
"""
from itertools import product, permutations
from math import gcd
import sympy as sp


def cover():
    weights = (1, 6, 14, 21)
    assert sum(weights) == 42
    orders = tuple(42 // gcd(k, 42) for k in weights)
    assert orders == (42, 7, 3, 2)
    assert sum(tuple(orders[i] for i in perm) == orders
               for perm in permutations(range(4))) == 1
    # After extracting t^(-j) on the affine charts, Delta^21 clears
    # the worst possible growth on any boundary component.
    assert max(k*j for k in weights for j in range(42)) < 21*42
    z = sp.Symbol("z")
    phi = sp.Poly(sp.cyclotomic_poly(42, z), z, domain=sp.ZZ)
    for j in range(42):
        total = sum(z**((i*j) % 42) for i in range(42))
        assert sp.Poly(total - 42*(j == 0), z, domain=sp.ZZ).rem(phi).is_zero
    residues = {}
    for mask in range(16):
        q = sum(k for i, k in enumerate(weights) if mask & (1 << i))
        residues.setdefault(q % 42, []).append(mask)
        if mask not in (0, 15):
            assert 0 < q < 42
    assert residues[0] == [0, 15]
    assert residues[1] == [1]
    assert residues[21] == [7, 8]
    assert len(residues) == 14
    for a, b in product(range(1, 42), repeat=2):
        for m, n in product(residues.get(a, ()), residues.get(b, ())):
            if a + b == 42 and not m & n:
                assert m | n == 15
                assert m.bit_count() + n.bit_count() == 4
    print("branch orders", orders, "DFT characters 42, nonempty proper subsets 14")


def quadratic():
    # R is free of rank two on 1,z.  Z denotes multiplication by z.
    b, c = sp.symbols("B C")
    Z = sp.Matrix([[0, -b], [1, c]])
    I = sp.eye(2)
    assert (Z*Z - c*Z + b*I).expand() == sp.zeros(2)
    # R tensor_P R in the basis 1 tensor R, z tensor R.
    action = sp.kronecker_product(Z, I)
    kernel = (-Z).col_join(I)
    mult = I.row_join(Z)
    assert mult * kernel == sp.zeros(2)
    assert (action*kernel - kernel*(c*I-Z)).expand() == sp.zeros(4, 2)
    splitting = I.col_join(sp.zeros(2))
    assert splitting.row_join(kernel).det() == 1
    print("quadratic kernel on bimodules, integral splitting det 1")


def coxeter():
    def shift(n):
        return sp.Matrix(n, n, lambda i, j: -1 if i == 0 else int(i == j+1))

    def upper(n):
        return sp.Matrix(n, n, lambda i, j: 1 if i <= j else 0)

    I = sp.eye(12)
    p = sp.kronecker_product(sp.eye(2), shift(6))
    q = sp.kronecker_product(shift(2), sp.eye(6))
    assert p*q == q*p
    # D=D^21 D^(-6) D^(-14). Verify each relation without using W.
    D = -p*q
    assert D**21 == -I and D**36 == p and D**28 == q
    U = sp.kronecker_product(upper(2), upper(6))
    G = U + U.T
    W = I
    for j in range(12):
        W = W * (I - I[:, j]*G[j, :])
    assert W*D == I
    assert D.T*G*D == G
    x = sp.Symbol("X")
    assert D.charpoly(x).as_expr() == sp.cyclotomic_poly(42, x)
    assert len({tuple(D**j * I[:, 0]) for j in range(42)}) == 42
    # Check the two rectangular sums of the translated residue vector.
    for j, i in product(range(2), range(6)):
        vector = sum((p**a*q**b*I[:, 0] for a in range(i+1)
                      for b in range(j+1)), sp.zeros(12, 1))
        assert vector == I[:, 6*j+i]
    print("12 integral classes, distinct translates 42, D*W=1, charpoly Phi_42")


if __name__ == "__main__":
    cover()
    quadratic()
    coxeter()
