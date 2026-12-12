#!/usr/bin/env python3
"""Finite algebra checks for the integral period and Tate orientation in E12.

These do not count holomorphic discs or determine the raw A-side sign.
"""
from collections import defaultdict
from itertools import product
from math import factorial

import sympy as sp


def check_ordered_period():
    # Each input is a Fourier character with exponent in Z^2.
    # Non-zero total exponent contributes zero, so choose a0 by conservation.
    grid = list(product(range(-2, 3), repeat=2))

    def add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def p(x, y):
        return x[0] * y[1]

    def h(x):
        return x[0] * x[1]

    for a, b, c in product(grid, repeat=3):
        assert p(b, c) - p(add(a, b), c) + p(a, add(b, c)) - p(a, b) == 0
    for a, b in product(grid, repeat=2):
        assert h(b) - h(add(a, b)) + h(a) == -p(a, b) - p(b, a)
    for a in grid:
        b = (-a[0], -a[1])
        assert p(a, b) - p(b, a) == 0
    assert h((0, 0)) == 0
    # The alternating bar representative of dlog x wedge dlog y.
    det = p((1, 0), (0, 1)) - p((0, 1), (1, 0))
    assert det == 1 and det % 2 == 1
    print(f"PASS: P b on {len(grid)**3} tuples; P B, homotopy and integral orientation")


def check_period_series():
    # All 13 raw coefficients equal t, without mirror corrections.
    # Solve f(Z)=0 and compute -xy/f_z independently of the factorial formula.
    order = 12
    xy = {(1, 0): 1, (2, 0): 1, (3, 0): 1, (4, 0): 1, (5, 0): 1,
          (6, 0): 1, (7, 0): 1, (0, 0): 1, (0, 1): 1, (0, 2): 1, (0, 3): 1}

    def coeff(prev, factor, extra):
        # coefficient of t^n in t * (extra + prev + factor*Z*prev)/(x*y)
        result = defaultdict(int)
        for poly in (extra, prev[-1]):
            for (i, j), value in poly.items():
                result[i - 1, j - 1] += value
        for k in range(1, len(prev)):
            for (i, j), l in z[k].items():
                for (p, q), r in prev[-1 - k].items():
                    result[i + p - 1, j + q - 1] += factor * l * r
        return dict(result)

    z = [{}]
    ratio = [{(0, 0): 1}]
    for n in range(1, order + 1):
        z.append(coeff(z, 1, xy if n == 1 else {}))
        ratio.append(coeff(ratio, 2, {}))
    ct = [r.get((0, 0), 0) for r in ratio]

    # Each non-Fermat term uses nu_a,nu_b,nu_c and one more factor.
    cols = [(21 - 3*j, 14 - 2*j, 6 - j) for j in range(7)]
    cols += [(14, 9, 4), (7, 4, 2), (10, 7, 3)]
    expected = [0] * (order + 1)
    for ns in product(*(range(order // (1 + sum(c)) + 1) for c in cols)):
        counts = [sum(n * c[j] for c, n in zip(cols, ns)) for j in range(3)]
        counts.extend(ns)
        n = sum(counts)
        if n <= order:
            weight = factorial(n)
            for i in counts:
                weight //= factorial(i)
            expected[n] += weight
    assert ct == expected
    print("PASS: -xy/f_z vs period through t^12", {i: a for i, a in enumerate(ct) if a})


def check_tate():
    v = sp.symbols("w x y z")
    w, x, y, z = v
    t = sp.Symbol("T", nonzero=True)
    a, b, c, *rest = sp.symbols("a b c g0:7 d e h")
    gs, d, e, h = rest[:7], *rest[7:]
    coefs = [a, b, c, *rest]
    # F = v^t C v.  We keep the (-wxyz) term in C_wx.
    C = sp.zeros(4)
    C[0, 1] = -y*z
    C[3, 3], C[2, 2], C[1, 1] = a, b*y, c*x**5
    C[0, 0] = sum(g*w**(40-6*j)*x**j for j, g in enumerate(gs))
    C[0, 0] += d*w**26*y + e*w**12*y**2 + h*w**19*z
    B = C * sp.Matrix(v)
    F = sp.Matrix(v).dot(B)
    eps = [sp.zeros(16) for _ in v]
    for k in range(4):
        for mask in range(16):
            bit = 1 << k
            if not mask & bit:
                eps[k][mask | bit, mask] = (-1)**((mask & (bit-1)).bit_count())
    iota = [op.T for op in eps]
    differential = sum((v[i]*iota[i]+t*B[i]*eps[i] for i in range(4)), sp.zeros(16))
    assert (differential**2 - t*F*sp.eye(16)).expand().is_zero_matrix
    alpha = sp.eye(16)
    for i in range(4):
        ell = iota[i] - t*sum((C[i, j]*eps[j] for j in range(4)), sp.zeros(16))
        assert (differential*ell + ell*differential).expand().is_zero_matrix
        alpha = ell * alpha
    alpha = alpha / t
    assert alpha[0, 15] == 1/t
    assert (alpha*differential - differential*alpha).expand().is_zero_matrix

    # Complete to ordinary truncation. Column (mask,s) represents e_I u^[s].
    a0 = alpha.subs(dict.fromkeys(coefs, 0))
    outputs = {3: {}, 4: {}}
    for n in outputs:
        for source in range(16):
            k = n - source.bit_count()
            if k < 0 or k % 2:
                continue
            for target in range(16):
                val = a0[target, source]
                if not val:
                    continue
                exponent = int(val.as_powers_dict()[t])
                s = k//2 - exponent
                assert s >= 0 and target.bit_count() + 2*s == n-2
                outputs[n][source, target, s] = val / t**exponent
    assert outputs[3] == {(13, 1, 0): y*z}
    assert all(target == 0 and s == 1 for _, target, s in outputs[4])
    # Cech s_ijk = -e_ijk/(v_i v_j v_k); augmentation e_w -> w.
    triple = -outputs[3][13, 1, 0]*w/(w*y*z)
    omitted = 1  # x is the second variable
    image = (-1)**omitted * triple / (-w*x*y*z)
    assert sp.cancel(image*w*x*y*z) == -1
    assert -sp.cancel(image*w*x*y*z) == 1  # shift [1]
    print("PASS: universal 16x16 Tate identities, truncation, Cech sign -1, shifted trace +1")


if __name__ == "__main__":
    check_ordered_period()
    check_period_series()
    check_tate()
