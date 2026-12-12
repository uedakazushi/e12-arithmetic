#!/usr/bin/env python3
"""Exact finite checks for the constant-term proof and the E12 cusp.
For a two-block Fano example, compare factorial formulas with Laurent products.
Do not use the mirror or Cartier congruences to generate the coefficients.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import factorial as fac
from sympy import Matrix, eye, ones, zeros

N = 16
zero = (0, 0, 0)
one = {zero: 1}
# x,y exponents in two blocks. The Minkowski sum is [-1,1]^2.
# r_p=t, r_q=t^2 in its block for q!=p, other variables t.
a = [(1, 1, 0), (2, 1, 1), (2, 0, 1)]
b = [(1, -1, 0), (1, -1, -1), (1, 0, -1)]


def mul(f, g):
    out = defaultdict(int)
    for (n, i, j), v in f.items():
        for (m, k, l), w in g.items():
            if n+m <= N:
                out[n+m, i+k, j+l] += v*w
    return dict(out)


def series(terms, coefficient):
    out = defaultdict(int)
    power = one
    for i in range(N+1):
        for key, val in power.items():
            out[key] += val*coefficient(i)
        power = mul(power, dict.fromkeys(terms, 1))
    return dict(out)


def ct(f):
    return [Q(f.get((n, 0, 0), 0)) for n in range(N+1)]


def quotient(num, den):
    assert den[0] == 1
    out = [Q(0)] * (N+1)
    for i in range(N+1):
        out[i] = num[i] - sum(out[i-j]*den[j] for j in range(1, i+1))
    return out


def exponential(log):
    assert not log[0]
    out = [Q(1)]
    for n in range(1, N+1):
        out.append(sum(i*log[i]*out[n-i] for i in range(1, n+1))/n)
    return out


def factorial_sums():
    # multiplicities in a are j, s, u, in b are v, w, z.
    # enforce x,y constant term. j can be negative for the true map.
    sums = [[Q(0)]*(N+1) for _ in range(3)]
    harmonic = [sum((Q(1, i) for i in range(1, n+1)), Q(0)) for n in range(N+1)]
    for s, u, v, w in product(range(N+1), repeat=4):
        j = v+w-s
        z = s+u-w
        n = j+s+u
        degree = n+s+u+v+w+z
        if z < 0 or n < 0 or degree > N:
            continue
        c = Q(fac(n)*fac(v+w+z), fac(v)*fac(w)*fac(z)*fac(s)*fac(u))
        if j < 0:
            sums[2][degree] += c*(-1)**(-j-1)*fac(-j-1)
        else:
            c /= fac(j)
            sums[0][degree] += c
            sums[1][degree] += c*(harmonic[n]-harmonic[j])
    return sums


def test_two_blocks():
    f = mul(series(a, lambda n: 1), series(b, lambda n: 1))
    log_naive = series(a[1:], lambda n: Q(1, n) if n else 0)
    g = [(n-1, i-1, j) for n, i, j in a[1:]]
    log_true = series(g, lambda n: Q((-1)**(n-1), n) if n else 0)
    tau, num, gamma = factorial_sums()
    assert tau == ct(f)
    assert num == ct(mul(f, log_naive))
    both = [x+y for x, y in zip(num, gamma)]
    assert both == ct(mul(f, log_true))
    assert any(gamma) and any(x.denominator > 1 for x in gamma)
    for name, data in (("naive", num), ("true", both)):
        e = exponential(quotient(data, tau))
        assert all(v.denominator == 1 for v in e)
        print(name, list(map(int, e)))
    # Direct normalized-inverse congruences on all x,y exponents in the cut.
    omega = mul(f, {(n, 0, 0): v for n, v in enumerate(quotient([1]+[0]*N, tau))})
    for prime in (2, 3, 5, 7, 11, 13):
        checked = 0
        for n in range(N+1):
            bound = n//prime
            for i,j in product(range(-bound, bound+1), repeat=2):
                val = omega.get((n, prime*i, prime*j), 0)
                if n % prime == 0:
                    val -= omega.get((n//prime, i, j), 0)
                k = 1
                if (i,j) == (0,0):
                    assert val == 0
                else:
                    while i % prime**k == j % prime**k == 0:
                        k += 1
                    assert val % (prime**k) == 0
                checked += 1
        print("Cartier", prime, checked)


def test_cusp():
    # A=g0, arms g1..g6,c ; d,e,b ; h,a
    pts = [(-1,-1,-1)]
    arms = []
    for axis, length in enumerate((7,3,2)):
        arm = [0]
        for j in range(1, length+1):
            arm.append(len(pts))
            pts.append(tuple(j*(k == axis)-1 for k in range(3)))
        arms.append(arm)
    ends = [arm[-1] for arm in arms]
    base = [i for i in range(13) if i not in ends]
    rays = Matrix(pts)
    assert rays[ends,:].det() == 1
    d = -2*eye(13)
    for arm in arms:
        for i,j in zip(arm,arm[1:]):
            d[i,j] = d[j,i] = 1
    gram = d[base,base]
    assert d[base,:]*rays == zeros(10,3)
    assert gram.det() == -1
    rho = gram.inv()*ones(10,1)
    assert (rho.T*gram*rho)[0] == 1240
    w = d[base,:].T*rho
    assert w[base,:] == ones(10,1) and rays.T*w == zeros(3,1)
    print("Weyl vector", list(rho), "exponent", list(w))
    # Negative-component factorial correction along g0*g2/g1^2.
    log = [Q(0)]+[-Q(fac(2*n-1), fac(n)**2) for n in range(1, N+1)]
    assert log[1:3] == [-1, Q(-3,2)]
    coeff = exponential(log)
    assert all(v.denominator == 1 for v in coeff)
    # On this edge Q(v)=v*exp(-2 log), Q(G1)=G1*exp(log).
    assert coeff[1] == -1 and -coeff[1] == 1
    print("g1 correction along first edge", list(map(int, coeff)))


def test_discriminant_walls():
    # All rays except the tested one have weight one. Set Fermat coefficients
    # to one, so L=0. The other weights are integral by unimodularity.
    from verify_e12_novikov_leading import scaled_resultants, valuation

    p = 101
    gram = -2*eye(10)
    for arm in ([0, 1, 2, 3, 4, 5, 6], [0, 7, 8], [0, 9]):
        for i,j in zip(arm, arm[1:]):
            gram[i,j] = gram[j,i] = 1
    for i in range(10):
        heights = list(map(int, gram.inv()*(ones(10,1)-eye(10)[:,i])))
        assert min(heights) >= 0
        adj = next(j for j in range(10) if gram[i,j] == 1)
        for u in (1, 2, pow(4, -1, p)):
            units = [1]*10
            units[adj] = u  # x = b^delta_i has residue u
            disc, res = scaled_resultants(p, units, heights, 0)
            dv, du = valuation(disc, p)
            rv, ru = valuation(res, p)
            extra = dv-3*rv-2*sum(heights)
            assert extra >= 0
            ratio = 2**36 * 3**18 * du * pow(ru, -3, p) * pow(u, -2, p)
            residue = (0 if extra else ratio % p)
            assert residue == (1-4*u) % p, (i, u, extra, residue)
    print("Ten simple walls: 30 exact discriminant tests modulo", p)


if __name__ == "__main__":
    test_two_blocks()
    test_cusp()
    test_discriminant_walls()
