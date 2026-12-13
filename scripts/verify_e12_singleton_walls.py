"""Finite checks for the sector, fibre and full-line theorems.

Run python3 scripts/verify_e12_singleton_walls.py.  No third-party packages.
"""
from collections import Counter
from fractions import Fraction
from itertools import product


def check_fourier():
    # M=6 in the two-dimensional example. Use Z[zeta_3], zeta_3^2=-1-zeta_3,
    # to check genuinely nontrivial prime-to-p Fourier terms at p=2.
    zeta = ((1, 0), (0, 1), (-1, -1))
    tests = 0
    for b, w in product(product(range(-3, 4), repeat=2), repeat=2):
        for k in (1, 2, 3, 10):
            q = 2**k
            x, y = (a+q*d for a, d in zip(b, w))
            u, v = 0, 0
            if all(a % 2 == 0 for a in b):
                for i, j in product(range(3), repeat=2):
                    a, d = zeta[(i*x+j*y) % 3]
                    u += a
                    v += d
            assert (u, v) == (9*int(x % 6 == 0 and y % 6 == 0), 0)
            tests += 1
    print(f"Fourier and p-part masks: {tests} tests")


def fibre(beta, bound):
    # Coefficients of P_beta for the columns in exa:ams-fibre-two.
    out = set()
    for a, b in product(range(bound), repeat=2):
        c, rem = divmod(a+b-beta[0], 2)
        d = b+c-beta[1]
        if rem == 0 and 0 <= c < bound and 0 <= d < bound:
            out.add((a, b, c, d))
    return out


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def check_fibres():
    bound = 18
    zero = (0, 0, 0, 0)
    P = fibre((0, 0), bound)
    for q in range(1, 17):
        A = fibre((-q, 0), bound)
        if q % 2 == 0:
            c = (0, 0, q//2, q//2)
            assert A == {plus(a, c) for a in P if max(plus(a, c)) < bound}
        else:
            c = (1, 0, (q+1)//2, (q+1)//2)
            assert c in A
            assert not any(a != c and all(x <= y for x, y in zip(a, c)) for a in A)
    assert zero in P
    # Direct normalized difference of two rational functions at degree z^q:
    # [z^q] P P^sigma W = -(P_{-q} P^sigma - P P_{-q/p}^sigma)/q.
    for p in (2, 3, 5, 7):
        for q in range(1, 16):
            A = fibre((-q, 0), bound)
            B = fibre((-q//p, 0), bound) if q % p == 0 else set()
            def conv(S, T):
                ans = Counter()
                for a in S:
                    for b in T:
                        c = plus(a, tuple(p*t for t in b))
                        if max(c) < bound:
                            ans[c] += 1
                return ans
            W = conv(P, B)
            W.subtract(conv(A, P))
            if p == 2:
                assert all(Fraction(2*x, q).denominator % 2 for x in W.values())
                if q == 2:
                    assert Fraction(W[0, 0, 1, 1], q) == Fraction(-1, 2)
            elif q % p == 0 and q % 2:
                assert W[1, 0, (q+1)//2, (q+1)//2] == -1
    print("fibre moments through 15, entries below 18, p=2,3,5,7")


def check_nonsimplicial():
    # C has dimension 4, with five primitive positive rays:
    # pair cycles of +/-e1, +/-e2, +/-(e1+e2), and two triangles.
    V = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1))
    rays = ((0, 1), (2, 3), (4, 5), (0, 2, 5), (1, 3, 4))
    for u in rays:
        assert all(sum(V[i][j] for i in u) == 0 for j in range(2))
    for i in range(6):
        assert set().union(*(set(u) for u in rays if i not in u)) == set(range(6))-{i}
    # Replacing the first edge by a column with an extra entry 2
    # and the new column -e3 makes the new count twice the first.
    # The individual corrections have no integral power at 2, whereas
    # 2 H_(2n)-H_n = 2 sum_{j odd <= 2n} 1/j is divisible by 2.
    harmonic = [Fraction()]
    for j in range(1, 513):
        harmonic.append(harmonic[-1] + Fraction(1, j))
    for n in range(1, 257):
        assert (2*harmonic[n*2]-harmonic[n]).numerator % 2 == 0
    print("nonsimplicial cone and 256 cancellation coefficients")


def check_line_blocks():
    # Elementary symmetric leading terms in both groups remain distinct.
    cases = 0
    for a, b in product(range(1, 5), repeat=2):
        for size in (a, b):
            powers = set()
            for exps in product(range(4), repeat=size):
                lead = tuple(sum(exps[i:]) for i in range(size))
                assert lead not in powers
                powers.add(lead)
        # Exact substitution of numerical roots, normalized scalar removed.
        F = {0: 1}
        for j, x in enumerate([1]*a + [-1]*b, start=1):
            G = F.copy()
            for i, y in F.items():
                G[i+x] = G.get(i+x, 0)-j*y
            F = G
        R = {j: Fraction(-v, F[0]) for j, v in F.items() if j}
        for x in (Fraction(1, 2), Fraction(5, 3)):
            left = 1-sum(y*x**i for i, y in R.items())
            right = Fraction(1, F[0])
            for j in range(1, a+b+1):
                right *= 1-j*(x if j <= a else 1/x)
            assert left == right
            cases += 1
    print(f"full-line normalized substitutions: {cases}")


if __name__ == "__main__":
    check_fourier()
    check_fibres()
    check_nonsimplicial()
    check_line_blocks()
