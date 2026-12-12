#!/usr/bin/env python3
"""Integral checks for the E12 primitive Nygaard columns and circle skeleta.

No geometry is inferred from these tests. Inputs are the ten-root graph,
the logarithmic connection formula and the coefficient maps of BMS.
"""
from sympy import Matrix, diag, eye, zeros


def graph():
    # central vertex 0, arms of lengths 1, 2, 6
    form = -2 * eye(10)
    for arm in ([1], [2, 3], [4, 5, 6, 7, 8, 9]):
        for x, y in zip([0, *arm], arm):
            form[x, y] = form[y, x] = 1
    assert form.det() == -1
    return form


def infinitesimal(form, i):
    # f', v'_0,...,v'_9, e'
    out = zeros(12)
    out[i + 1, 0] = 1
    out[11, 1:11] = -form[i, :]
    return out


def coefficient_pair(p, k):
    # can, phi on the basis of TC^-_{2k}(R), from u and v separately
    return (p**k, 1) if k >= 0 else (1, p**(-k))


def check(p):
    form = graph()
    gram = diag(1, form, 1)
    gram[0, 0] = gram[11, 11] = 0
    gram[0, 11] = gram[11, 0] = 1
    weights = [2] + [1] * 10 + [0]
    frob = diag(*(p**a for a in weights))
    assert frob.T * gram * frob == p**2 * gram
    mats = [infinitesimal(form, i) for i in range(10)]
    top = zeros(12)
    top[11, 0] = 1
    for i, m in enumerate(mats):
        assert m * frob == p * frob * m
        assert m.T * gram + gram * m == zeros(12)
        assert all(x % p == 0 for x in m**p)
        for j, n in enumerate(mats):
            assert m * n == -form[i, j] * top
            assert m * n * m == zeros(12)
    assert mats[0] * mats[1] == -top

    fixed = []
    for j in range(-7, 8):
        i = j + 1
        pairs = [coefficient_pair(p, j - (a - 1)) for a in weights]
        # Indices are signed, so compare without dividing by a negative power.
        for a, (can, phi) in zip(weights, pairs):
            assert can == p**max(0, i-a)
            assert phi * p**max(0, i) == can * p**(a + max(0, -i))
            assert (can == phi) == (i == a)
            if i != a:
                assert (can - phi) % p
        if any(c == f for c, f in pairs):
            fixed.append((2*j, sum(c == f for c, f in pairs)))
    assert fixed == [(-2, 1), (0, 10), (2, 1)]

    for n in range(1, 13):
        for a in weights:
            # Count non-zero cell quotients at degree -2 directly in THH.
            source = sum(k >= a for k in range(n))
            target = n
            assert source == max(0, n - a)
            assert n + 2 - a >= n
            assert source + a >= target
            # The degree -2 map from a source residue is multiplication by p^a.
            for x in (0, 1, p**n - 1):
                assert p**a * (x % p**source) % p**target == p**a * x % p**n
        assert sum(n >= a for a in weights) == (11 if n == 1 else 12)
    print(f"p={p} fixed degrees/ranks {fixed}, Nygaard and skeleta n=1..12 OK")


if __name__ == "__main__":
    for prime in (2, 3, 5, 7, 11, 13, 17, 19):
        check(prime)
