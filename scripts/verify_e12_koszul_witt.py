#!/usr/bin/env python3
"""Finite checks of the Koszul trace, norm coordinate and Witt carries.

Use integral sparse polynomial products at w=1, with the degree stored
externally.  The second (ghost) test uses integer lifts as an independent
way of evaluating universal Witt polynomials. It is not a lifting hypothesis.
"""
from math import comb
from fractions import Fraction
from collections import defaultdict


def mono(i=0, j=0, k=0, c=1):
    return {(i, j, k): c}


one, z = mono(), mono(k=1)


def add(*polys):
    out = defaultdict(int)
    for a in polys:
        for m, c in a.items():
            out[m] += c
    return {m: c for m, c in out.items() if c}


def scale(a, k):
    return {m: c*k for m, c in a.items() if c*k}


def coeff(a, n):
    return a.get((n-1, n-1, 1), 0)


def ordinary(a, b):
    out = defaultdict(int)
    for (i, j, k), v in a.items():
        for (l, r, u), w in b.items():
            out[i+l, j+r, k+u] += v*w
    return {m: c for m, c in out.items() if c}


class Ring:
    def __init__(self, S, P):
        self.S, self.P = S, P
        self.zz = add(ordinary(S, z), scale(P, -1))

    def mul(self, a, b):
        ab = ordinary(a, b)
        top = {(i, j, 0): c for (i, j, k), c in ab.items() if k == 2}
        return add({m: c for m, c in ab.items() if m[2] < 2}, ordinary(top, self.zz))

    def power(self, a, n):
        if n == 0:
            return one
        if n == 1:
            return a
        b = self.power(a, n//2)
        c = self.mul(b, b)
        return self.mul(a, c) if n % 2 else c

    def periods(self, max_n):
        # Six rectangular tests, including the w^21 term.
        trace = {(i, j, 0): self.zz[i, j, 1] for j in range(2)
                 for i in range((21-14*j)//6+1) if (i, j, 1) in self.zz}
        star = add(trace, scale(z, -1))
        norm = self.mul(star, z)
        assert trace == self.S and norm == self.P
        minus_f = add(self.zz, mono(k=2, c=-1))
        value, zp, sp = one, [one, z], [one]
        # u=t(1+S u+P u^2); compare [z] dlog(1+zu) with both moment formulas.
        u, inverse, g = [{}, one], [one], [{}]
        for n in range(max_n+1):
            d = value.get((n, n, n), 0)
            moment = sum(comb(n, j)**2 * coeff(self.mul(zp[j+1], sp[n-j]), n+1)
                         for j in range(n+1))
            g.append(self.mul(z, u[n+1]))
            log_der = add(*(scale(self.mul(g[j], inverse[n+1-j]), j)
                            for j in range(1, n+2)))
            assert d == moment == coeff(log_der, n+1)
            inverse.append(scale(add(*(self.mul(g[j], inverse[n+1-j])
                                       for j in range(1, n+2))), -1))
            square = add(*(self.mul(u[j], u[n+1-j]) for j in range(1, n+1)))
            u.append(add(self.mul(trace, u[-1]), self.mul(norm, square)))
            zp.append(self.mul(zp[-1], z))
            sp.append(self.mul(sp[-1], star))
            value = ordinary(value, minus_f)
        assert coeff(self.mul(z, norm), 3) != 0  # uncorrected coordinate differs

    def split(self, a, n, reverse):
        f = [{}, {}, {}, {}]
        for (i, j, k), c in a.items():
            exponents = [21*n-6*i-14*j-21*k, i, j]
            assert min(exponents) >= 0
            eligible = [h for h in range(3) if exponents[h] >= n]
            h = (max if reverse else min)(eligible) if eligible else 3
            f[h][i, j, k] = c
        assert f[3] == scale(mono(n-1, n-1, 1), coeff(a, n))
        return f

    def carry(self, p, x, y):
        # mixed binomial terms only, valid in characteristic p
        return add(*(scale(self.mul(self.power(x, i), self.power(y, p-i)),
                           comb(p, i)//p) for i in range(1, p)))

    def witt(self, p, length, reverse):
        previous, ans = [], []
        for j in range(length):
            n = p**(j+1)
            ghost = self.power(z, n)
            for i, f in enumerate(previous):
                for term in f:
                    ghost = add(ghost, scale(self.power(term, p**(j-i)), -p**i))
            assert all(c % p**j == 0 for c in ghost.values())
            a = {m: c//p**j % p for m, c in ghost.items() if c//p**j % p}
            f = self.split(a, n, reverse)
            if j == 1:
                s, total = {}, {}
                for b in previous[0]:
                    total, s = add(total, self.carry(p, s, b)), add(s, b)
                assert not any(c % p for c in add(total, scale(a, -1)).values())
            previous.append(f)
            ans.append(coeff(a, n))
        return ans

    def alpha(self, n):
        # CT of (-f)^(n-1) by the ordinary quadratic expansion.
        return sum(comb(2*h, h)*comb(n-1, 2*h)*self.mul(
            self.power(self.P, h), self.power(self.S, n-1-2*h)
            ).get((n-1, n-1, 0), 0) for h in range((n-1)//2+1))

    def check(self, p, length):
        a = self.witt(p, length, False)
        assert a == self.witt(p, length, True)
        b = [1] + [self.alpha(p**j) for j in range(1, length+1)]
        # sigma=id on the fixed ZZ-valued lift.
        v = [0]
        for j in range(1, length+1):
            v.append(Fraction(b[j]-sum(p**(i-1)*v[i]*b[j-i] for i in range(1, j)),
                              p**(j-1)))
            assert v[-1].denominator == 1
            if not any(a[:j-1]):
                assert v[-1] % p == a[j-1]
        return a


def check_scaling():
    """Test dehomogenization on the ambient overlap, not on W=0."""
    def add(*x):
        return [sum(cs) for cs in zip(*x, strict=True)]

    def mul(x,y):
        return [sum(x[j]*y[n-j] for j in range(n+1)) for n in range(len(x))]

    def scale(x,c):
        return [y*c for y in x]

    def inv(x):
        assert x[0]==1
        y=[1]
        for n in range(1,len(x)):
            y.append(-sum(x[i]*y[n-i] for i in range(1,n+1)))
        return y

    def compose(x,y):
        assert y[0]==0
        u=[0]*len(x)
        for c in x[::-1]:
            u=mul(u,y)
            u[0]+=c
        return u

    def check(s=Fraction(7), z=Fraction(5), S=Fraction(-3),P=Fraction(11),m=8):
        t=[0,1]+[0]*(m-1)
        one=[1]+[0]*m
        U=t[:]
        for _ in range(m):
            U=mul(t,add(one,scale(U,S),scale(mul(U,U),P)))
        def dehom(x):
            return [v/s**i for i,v in enumerate(x)]
        u=dehom(U)
        f=add(one,scale(u,z))
        h=add(one,scale(u,P/z))
        C=add(one,scale(t,-S/s),scale(mul(t,u),-P/s))
        Cbad=add(one,scale(t,-S/s),scale(mul(t,u),-P/s**2))
        W=z*z-S*z+P
        rhs=add(one,scale(t,W/(s*z)))
        assert mul(C,u)==dehom(t)
        assert mul(mul(C,f),h)==rhs
        assert mul(mul(Cbad,f),h)!=rhs
        b=[0,3,1,-2]+[0]*(m-3)
        bsharp=[0]+[a*s**(i-1) for i,a in enumerate(b) if i]
        g=inv(add(one,scale(U,z)))
        assert dehom(compose(g,bsharp))==compose(dehom(g),b)
        assert dehom(compose(g,b))!=compose(dehom(g),b)
        print("Order",m,"s",s,"corrected formulas passed; both uncorrected formulas failed.")
    check()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check_scaling()
    P = add(mono(7, c=-1), mono(0, 3, c=-1))
    S = add(one, mono(1), mono(2), mono(3), mono(0, 1), mono(1, 1, c=-2))
    Ring(S, add(P, mono(2, 2), mono(1, 1, c=-1))).periods(11)
    print("six traces, norm, corrected logarithmic derivative: N=0..11")
    for h, (i, j) in enumerate([(1, 1), (3, 0), (0, 1), (1, 0), (0, 0), (0, 0)], 1):
        B = add(P, mono(3, 1)) if h == 5 else P
        values = Ring(mono(i, j), B).check(2, h)
        assert values == [0]*(h-1)+[1]
        print(2, values)
    for p, length in [(3, 3), (5, 2), (7, 2)]:
        cases = [Ring({}, add(P, mono(i, j))) for i, j in
                 [(0, 0), (1, 0), (2, 2), (3, 1), (4, 0)]]
        cases.append(Ring(mono(1, 1), P))
        print(p, [R.check(p, length) for R in cases])
    for p, r, t, expected in [(3, (2, 0), (1, 2), [0, 2]),
                              (3, (2, 1), (3, 1), [0, 0, 1]),
                              (5, (1, 2), (3, 0), [0, 3]),
                              (7, (4, 1), (0, 2), [0, 6])]:
        R = Ring({}, add(P, mono(*r), mono(*t)))
        assert R.check(p, len(expected)) == expected
        print(p, r, t, expected)
