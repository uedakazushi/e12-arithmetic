#!/usr/bin/env python3
"""Exact arithmetic for the initial term of F_504 along the integral ray.

The all-characteristic geometric argument in the paper is essential:
it proves that the initial form is a single signed monomial. These eleven
integer evaluations identify its sign and exponents, not its uniqueness.
Standard library only. Polynomials below have ascending coefficients.
"""


def add(*polys):
    out = [0] * max(map(len, polys))
    for poly in polys:
        for i, c in enumerate(poly):
            out[i] += c
    return out


def mul(*polys):
    result = [1]
    for poly in polys:
        if isinstance(poly, int):
            poly = [poly]
        out = [0] * (len(result) + len(poly) - 1)
        for i, c in enumerate(result):
            for j, d in enumerate(poly):
                out[i+j] += c*d
        result = out
    return result


def exact_div(a, b):
    q, r = divmod(a, b)
    assert r == 0
    return q


def determinant(matrix):
    """Fraction-free elimination with row swaps."""
    sign = prev = 1
    n = len(matrix)
    for i in range(n - 1):
        if not matrix[i][i]:
            pivot = next((j for j in range(i+1, n) if matrix[j][i]), None)
            if pivot is None:
                return 0
            matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
            sign *= -1
        cur = matrix[i][i]
        for j in range(i+1, n):
            for k in range(i+1, n):
                matrix[j][k] = exact_div(cur*matrix[j][k] - matrix[j][i]*matrix[i][k], prev)
        prev = cur
    return sign * matrix[-1][-1]


def resultant(f, g):
    rows = []
    for poly, n in [(f, len(g)-1), (g, len(f)-1)]:
        for i in range(n):
            rows.append([0]*i + poly[::-1] + [0]*(n-1-i))
    return determinant(rows)


def valuation(n, p):
    assert n != 0
    i = 0
    while n % p == 0:
        n //= p
        i += 1
    return i, n % p


a, b, c = 11, 7, 11
g = (8, 2, 1, 1, 2, 4, 7)
d, e, h = 6, 6, 9
kappa = 21*a + 14*b + 6*c
L = 3*a + 2*b + c
B = 7*a + 5*b + 2*c
C = 11*a + 7*b + 3*c
heights = [kappa - L*j + gj for j, gj in enumerate(g)]
heights.extend([kappa - B + d, kappa - 2*B + e, kappa - C + h])
assert heights == [403, 339, 280, 222, 165, 109, 54, 267, 133, 201]
assert L == 58

# Substitute x=T^L X, then scale A_i by T^(-iL) before evaluation.
# This shortens the integers in the Sylvester matrices.
def scaled_resultants(T, units, heights=heights, L=L):
    shifts = [6-j for j in range(7)] + [4, 2, 3]
    *G, D, E, H = [u*T**(w-i*L) for u, w, i in zip(units, heights, shifts)]
    A6 = [(-1)**(j+1)*v for j, v in enumerate(G)] + [T**L]
    b2 = [-4*E, 0, 1]
    b4 = [2*D, -H]
    b6 = add([H*H], mul(4, A6))
    b8 = [exact_div(v, 4) for v in add(mul(b2, b6), mul(-1, b4, b4))]
    c4 = add(mul(b2, b2), mul(-24, b4))
    c6 = add(mul(-1, b2, b2, b2), mul(36, b2, b4), mul(-216, b6))
    Delta = add(mul(-1, b2, b2, b8), mul(-8, b4, b4, b4), mul(-27, b6, b6),
                mul(9, b2, b4, b6))
    assert len(Delta) == 15 and len(c4) == 5 and len(c6) == 8
    assert add(mul(c4, c4, c4), mul(-1, c6, c6)) == mul(1728, Delta)
    derivative = [i*c for i, c in enumerate(Delta)][1:]
    disc = exact_div(-resultant(Delta, derivative), Delta[-1])  # (-1)^91
    return disc, resultant(c4, c6)


# Original D and R equal scaled D and R times these respective powers of T.
d_shift = (12*26 - 14*13)*L
r_shift = (4*7 + 6*4 - 4*7)*L
assert d_shift - 3*r_shift == 58*L
if __name__ == "__main__":
    p = 101
    powers = [pow(2, j, p) for j in range(100)]
    assert len(set(powers)) == 100
    exponents = []
    for i in range(-1, 10):
        units = [2 if j == i else 1 for j in range(10)]
        disc, res = scaled_resultants(p, units)
        dv, du = valuation(disc, p)
        rv, ru = valuation(res, p)
        order = d_shift + dv - 3*(r_shift + rv)
        initial = 2**36 * 3**18 * du * pow(ru, -3, p) % p
        assert (dv, rv, order) == (1612, 210, 4346)
        assert initial == (1 if i == -1 else 4)
        assert order < 100*min(heights)
        if i >= 0:
            exponents.append(powers.index(initial))
    assert exponents == [2]*10 and sum(e*w for e, w in zip(exponents, heights)) == order
    print("Heights of G_0,...,G_6,D_0,E_0,H_0:", heights)
    print("11 exact discriminant and resultant evaluations at T = 101 passed")
    print("Initial monomial of F_504: order", order, "sign +, exponents", exponents)
