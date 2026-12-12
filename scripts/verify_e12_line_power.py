"""Finite checks for thm:ams-line-power and cor:ams-line-classification.

Run python3 scripts/verify_e12_line_power.py. No third-party dependencies.
The moment comparison is exact through t^D on the specialization where
every letter and the extra z map to t. Vanishing only checks this jet.
The graph check uses the original independent letters.
"""
from collections import deque
from fractions import Fraction
from itertools import product
from math import gcd

D = 24


def graph(blocks, p):
    """All reachable states, least costs and all vulnerable interior points."""
    digits = []
    for row in product(*(tuple(product(range(p), repeat=len(b))) for b in blocks)):
        v = sum(u*x for b, w in zip(blocks, row) for x, u in zip(b, w))
        digits.append((v, tuple(map(sum, row))))
    start = (0, (0,)*len(blocks))
    queue, cost, hit = deque([start]), {start: 0}, set()
    while queue:
        state = queue.popleft()
        m, carry = state
        for v, w in digits:
            if (m+v) % p:
                continue
            n = (m+v)//p
            nxt = n, tuple((a+b)//p for a, b in zip(carry, w))
            d = cost[state]+sum(nxt[1])-1
            if d < 0 and n:
                hit.add(n)
            if nxt not in cost or cost[nxt] > max(0, d):
                cost[nxt] = max(0, d)
                queue.append(nxt)
    lo = sum(min(0, *b) for b in blocks)
    hi = sum(max(0, *b) for b in blocks)
    assert hit == set(range(lo+1, hi))-{0}, (blocks, p, hit)


def add_to(a, b, scale=1):
    for i, x in b.items():
        a[i] = a.get(i, 0) + scale*x
        if not a[i]:
            del a[i]


def multiply(a, b):
    ans = {}
    for i, x in a.items():
        for j, y in b.items():
            ans[i+j] = ans.get(i+j, 0)+x*y
    return {i: x for i, x in ans.items() if x}


def split(f):
    """Unique Gessel factorization, positive side includes zero."""
    a, b = [{0: 1}], [{0: 1}]
    for n in range(1, D+1):
        r = f[n].copy()
        for i in range(1, n):
            add_to(r, multiply(a[i], b[n-i]), -1)
        a.append({k: x for k, x in r.items() if k >= 0})
        b.append({k: x for k, x in r.items() if k < 0})
    return a, b


def jet(blocks, p, sign, degree, expected):
    # For h = 1 - t x^(-sign*degree), compare the logarithmic
    # moments with the scalar test on the selected side.
    assert degree > 0
    a = sum(max(0, *(sign*x for x in b)) for b in blocks)
    l = sum(min(0, *b) for b in blocks)
    r = sum(max(0, *b) for b in blocks)
    f = [{0: 1}]+[{} for _ in range(D)]
    for b in blocks:
        poly = {x: b.count(x) for x in b}
        for i in range(D, 0, -1):
            add_to(f[i], multiply(poly, f[i-1]), -1)
    inv = [{0: 1}]
    for i in range(1, D+1):
        v = {}
        for j in range(1, min(i, len(blocks))+1):
            add_to(v, multiply(f[j], inv[i-j]), -1)
        inv.append(v)
    # Build a rewrite rule for U^a from U^a F_sign(1/U)
    # by dividing by its leading coefficient in Z[[t]].
    side = split(f)[int(sign < 0)]
    rewrite = [{}]
    for i in range(1, D+1):
        v = {a-sign*k: -x for k, x in side[i].items() if k}
        for j in range(1, i+1):
            add_to(v, rewrite[i-j], -side[j].get(0, 0))
        assert all(0 <= k < a for k in v)
        rewrite.append(v)
    powers = [[{0: 1}]+[{} for _ in range(D)]]
    for _ in range(degree*D):
        out = [{} for _ in range(D+1)]
        for i, row in enumerate(powers[-1]):
            for k, x in row.items():
                if k < a-1:
                    out[i][k+1] = out[i].get(k+1, 0)+x
                else:
                    for j in range(1, D+1-i):
                        add_to(out[i+j], rewrite[j], x)
        powers.append(out)
    reduced_log = [{} for _ in range(D+1)]
    for j in range(1, D+1):
        for i in range(D+1-j):
            add_to(reduced_log[j+i], powers[j*degree][i], Fraction(-1, j))
    for m in range(l+1, r):
        for n in range(1, D+1):
            left = -sum(Fraction(inv[n-j].get(sign*j*degree-m, 0), j)
                        for j in range(1, n+1))
            right = sum(x*inv[n-i].get(sign*k-m, 0)
                        for i in range(1, n+1) for k, x in reduced_log[i].items())
            assert left == right, (blocks, n, m, left, right)
    power = 1
    while power <= D:
        scalar = all(k == 0 or x % p == 0
                     for v in powers[degree*power][:D+1-power] for k, x in v.items())
        log_ok = all(k == 0 or (power*x).numerator % p == 0
                     for v in reduced_log for k, x in v.items())
        assert scalar == log_ok
        if scalar:
            break
        power *= p
    assert (power if power <= D else None) == expected, (blocks, p, power, expected)
    print(f"{blocks} p={p} sign={sign} exponent={degree} first scalar power through degree {D}={power if power<=D else None}")


if __name__ == "__main__":
    count = 0
    for p in (2, 3, 5):
        for a in range(1, 8):
            for b in range(1, 8):
                if gcd(a, b) != 1:
                    continue
                for blocks in (((a, -b),), ((a,), (-b,)), ((a, -b), (1,))):
                    graph(blocks, p)
                    count += 1
    print(f"checked {count} independent-letter graphs")
    for j in (1, 2, 4):
        jet(((4, -4), (-1,)), 2, 1, j, 4//j)
    jet(((-9, 9), (1,)), 3, -1, 1, 9)
    jet(((-5, 10), (1,)), 5, -1, 1, 5)
    jet(((4, -1),), 2, 1, 1, 16)
    jet(((2,), (2,), (-1,)), 2, 1, 1, 4)  # identical specialized letters
    jet(((2, 4), (-1,)), 2, 1, 1, None)
