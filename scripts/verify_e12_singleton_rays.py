"""Checks for ams-singleton-rays, ams-singleton-limits, ams-singleton-products.

Run python3 scripts/verify_e12_singleton_rays.py. Standard library only.
These are finite examples. In particular, they do not test simultaneous
vanishing of all p-adic limits for an arbitrary rational logarithm.
"""
from fractions import Fraction
from itertools import combinations, product
from functools import lru_cache
from math import lcm

# Columns (-1,0),(-1,-1),(2,-1),(0,1).  The positive cone has generators
# u,v, but they generate a sublattice of index two. Its Hilbert numerator
# is 1 + y^mid over (1 - y^u)(1 - y^v).
cols = ((-1, 0), (-1, -1), (2, -1), (0, 1))
u, v = (2, 0, 1, 1), (0, 2, 1, 3)
mid = (1, 1, 1, 2)
w = (-1, 1, 0, 1)
t = (3, -1, 1, 0)
zero = (0, 0, 0, 0)


def add(a, b, c=1):
    return tuple(i+c*j for i, j in zip(a, b))


def scale(c, a):
    return tuple(c*i for i in a)


def V(a):
    return tuple(sum(i*j for i, j in zip(a, z)) for z in zip(*cols))


def val(x, p):
    assert x
    z = 0
    while x.numerator % p == 0:
        x /= p
        z += 1
    while x.denominator % p == 0:
        x *= p
        z -= 1
    return z


harmonic = [Fraction(0)]
for n in range(1, 4097):
    harmonic.append(harmonic[-1]+Fraction(1, n))


def special_log(a, i):
    """Coefficient of B_i by the Hilbert numerator on a nonfree monoid."""
    total, sign = Fraction(0), 1
    while min(a) >= 0:
        for b, c in product((0, 1), repeat=2):
            m = add(add(a, u, -b), v, -c)
            if min(m) >= 0:
                total -= sign*(-1)**(b+c)*harmonic[m[i]]
        a = add(a, mid, -1)
        sign = -sign
    return total


def W(a, i, p):
    z = special_log(a, i)
    if not any(x % p for x in a):
        z -= special_log(tuple(x//p for x in a), i)/p
    return z


def check_special():
    for a in product(range(14), repeat=2):
        for j in range(2):
            m = add(add(scale(a[0], u), v, a[1]), mid, j)
            assert V(m) == (0, 0)
            for i in (0, 1):
                assert (2*W(m, i, 2)).denominator % 2
    assert val(W(u, 0, 2), 2) == val(W(v, 1, 2), 2) == -1
    for p, top in ((2, 9), (3, 5), (5, 4)):
        for k in range(1, top+1):
            a = add(scale(p**k, u), w)
            assert val(W(a, 2, p), p) == -k
            if p != 2:
                n = (p**k+1)//2
                assert val(W(scale(n, u), 0, p), p) == -k
    # On the index-two cone mix the two coordinates shared by the rays.
    # At p=2 use a = k*u + mid, k=2^j-2.  Its fourth entry equals 2^j,
    # its third is smaller, and a is not divisible by two.  The leading
    # denominators are therefore different.
    for j in range(3, 10):
        a = add(scale(2**j-2, u), mid)
        assert val(W(a, 3, 2) - W(a, 2, 2), 2) == -j
    print("nonfree cone: shared-ray, single-ray and product obstructions checked")


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def check_difference():
    # D is a product of two ordinary and two signed binomials.
    D = {zero: 1}
    for rel in (u, v, w, t):
        assert V(rel) == (0, 0)
        nxt = {}
        for sign in (1, -1):
            step = tuple(max(0, -sign*z) for z in rel)
            for a, c in D.items():
                b = add(a, step)
                nxt[b] = nxt.get(b, 0)+sign*c
        D = {a: c for a, c in nxt.items() if c}
    H = 1+max(map(max, D))
    M = lcm(*(abs(det(a, b)) for a, b in combinations(cols, 2)))
    assert M == 6

    @lru_cache(None)
    def weight(b):
        return sum(c for a, c in D.items() if all(i <= j for i, j in zip(a, b)))

    # Direct check of cancellation on all patterns of small/large entries.
    patterns = []
    for a in product(range(H+1), repeat=4):
        c = weight(a)
        if not c:
            continue
        B = tuple(i for i, x in enumerate(a) if x == H)
        assert len(B) <= 2
        j, k = (B+tuple(i for i in range(4) if i not in B))[:2]
        assert det(cols[j], cols[k])
        fixed = tuple(0 if x == H else x for x in a)
        patterns.append((B, fixed, j, k, c))

    def expanded(beta, q):
        """All exponents of D P_(q beta), recording M a = q h + b."""
        ans = {}
        for B, fixed, j, k, c in patterns:
            x, y = cols[j], cols[k]
            m = M//det(x, y)

            def solve(rhs):
                out = [0]*4
                out[j] = m*det(rhs, y)
                out[k] = m*det(x, rhs)
                return tuple(out)

            h = solve(scale(-1, beta))
            shift = solve(scale(-1, V(fixed)))
            b = add(shift, fixed, M)
            ma = add(b, h, q)
            if any(i % M for i in ma):
                continue
            a = tuple(i//M for i in ma)
            if not all(a[i] >= H if i in B else a[i] == fixed[i] for i in range(4)):
                continue
            assert V(a) == scale(-q, beta)
            assert c == weight(a)
            assert min(h) >= 0
            ans[(h, b)] = c
        return ans

    for p in (2, 3, 5):
        for beta in product(range(-2, 3), repeat=2):
            q = p**7
            assert expanded(beta, q) == expanded(beta, q*p*p)
    print(f"signed differences: {len(patterns)} patterns, H={H}, M={M}, 75 dilation pairs")


def check_disjoint():
    # Direct sum of two independent relations.  Normalize arbitrary integral
    # lifts of the Laurent exponent and verify homogeneity after 2^3.
    rays = ((1, 2, 4, 0, 0), (0, 0, 0, 1, 8))

    def normalize(a):
        for b in rays:
            a = add(a, b, -min(x//y for x, y in zip(a, b) if y))
        return a

    for a in product(range(-2, 3), repeat=5):
        assert normalize(scale(16, a)) == scale(2, normalize(scale(8, a)))
    print("3125 lifts on two disjoint supports checked")


def check_products():
    # A free positive relation monoid with coordinate rows
    # (1,0), (0,1), (1,1), (2,2), (1,3).  At p=2 the combination
    # 2 H_(2n)-H_n has bounded denominator, but the last row is distinct.
    def coeff(row, a):
        return -sum((-1)**(i+j)*harmonic[row[0]*(a[0]-i)+row[1]*(a[1]-j)]
                    for i, j in product((0, 1), repeat=2))

    for a in product(range(1, 28), repeat=2):
        assert (2*coeff((2, 2), a)-coeff((1, 1), a)).denominator % 2
    for k in range(3, 11):
        q = 2**k
        a = (q-3, 1)
        assert val(coeff((1, 3), a)-coeff((1, 1), a), 2) == -k
    print("free cone: 729 cancellations and eight non-cancellations checked")


if __name__ == "__main__":
    check_special()
    check_difference()
    check_disjoint()
    check_products()
