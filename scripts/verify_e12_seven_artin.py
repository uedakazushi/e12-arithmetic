#!/usr/bin/env python3
"""A rank-four minor at the supersingular p=7 point, by direct summation.

W' = z^2-y^3-x^7+(1+x^2+4x^4)y+4x^3 on w=1.
The derivative adds +x^i, homogenized in weight 42.
Run with Python 3.9+ (standard library only).
"""
from itertools import permutations


def row(s, columns):
    q = 7**s
    k = q-1
    # v[n] = ord_7(n!), inv[n] = (n! / 7^v[n])^(-1) mod q.
    v, inv, power4 = [0], [1], [1]
    unit = 1
    for n in range(1, q):
        w = v[-1]
        while n % 7 == 0:
            n //= 7
            w += 1
        v.append(w)
        unit = unit*n % q
        inv.append(pow(unit, -1, q))
        power4.append(4*power4[-1] % q)
    numerator = unit*inv[k//2] % q
    order = v[k] - v[k//2]
    power7 = [7**v0 for v0 in range(s)]
    result = []
    for i in columns:
        residue = 0
        # a,b,c,d,e,f count y,x^2y,x^4y,x^3,x^7,y^3, respectively.
        # z^2 occurs k/2 times and the distinguished x^i occurs once.
        for f in range(k//3 + 1):
            A = k - 3*f  # a+b+c
            D = k//2 - 1 - A - f  # d+e
            if D < 0 or (k - i - 3*D) % 2:
                continue
            for e in range(D+1):
                d = D-e
                T = (k - i - 3*d - 7*e)//2  # b+2c
                if not 0 <= T <= 2*A:
                    continue
                w = order - v[d] - v[e] - v[f]
                coef = numerator*inv[d]*inv[e]*inv[f] % q
                if (e+f) % 2:
                    coef = -coef
                for c in range(max(0, T-A), T//2+1):
                    b = T-2*c
                    a = A-b-c
                    j = w-v[a]-v[b]-v[c]
                    assert j >= 0
                    if j < s:
                        residue += coef*power4[c+d]*inv[a]*inv[b]*inv[c]*power7[j]
        r = residue % q
        assert r % (q//7) == 0
        result.append(r//(q//7))
    return result


def determinant(matrix):
    n = len(matrix)
    result = 0
    for p in permutations(range(n)):
        term = 1
        for i, j in enumerate(p):
            term *= matrix[i][j]
            for h in p[:i]:
                if h > j:
                    term = -term
        result += term
    return result


if __name__ == "__main__":
    columns = [6, 1, 0, 5]
    matrix = [row(s, columns) for s in range(1, 5)]
    assert matrix == [[4, 0, 0, 0], [0, 4, 0, 2], [4, 0, 3, 0], [0, 4, 0, 5]]
    assert determinant(matrix) % 7 == 4
    print(f"p=7 columns={columns} matrix={matrix} determinant=4 mod 7")
