#!/usr/bin/env python3
"""p-typical coordinates and integral recursion from local period coefficients."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from verify_e12_cyclic_suspension import normalized


@lru_cache(None)
def moment(n, u):
    # P0=-x^7-y^3+xy+2 and P1=Uxy+x^3+4.
    return sum((-1)**h*comb(2*h,h)*normalized(h,n-2*h,(1,2,u,1,4))
               for h in range(n//2+1))


def solve(log, rhs):
    # Solve log(x)=rhs degree by degree; powers[j][n] = [t^n] x^j.
    size = len(rhs)
    powers = [[Q(0)]*size for _ in range(size)]
    x = powers[1]
    for n in range(1,size):
        for j in range(2,n+1):
            powers[j][n] = sum(x[i]*powers[j-1][n-i] for i in range(1,n-j+2))
        x[n] = rhs[n]-sum(log[j]*powers[j][n] for j in range(2,n+1))
    return x


def sequence(p, s, u, shift):
    # Apply the Frobenius lift to the universal polynomial BEFORE evaluation.
    v = [0]
    points = [u]
    for i in range(1,s+1):
        points.append(points[-1]**p+p*shift)
        numerator = moment(p**i-1,u)
        for j in range(1,i):
            numerator -= p**(j-1)*v[j]*moment(p**(i-j)-1,points[j])
        d, rem = divmod(numerator,p**(i-1))
        assert rem == 0
        v.append(d)
    return v


def check(p, s):
    n = p**s
    for u in (0,1,2,-1):
        log = [Q(0)]+[Q(moment(i-1,u),i) for i in range(1,n+1)]
        sparse = [Q(0)]*(n+1)
        for j in range(s+1):
            sparse[p**j] = log[p**j]
        gamma = solve(log,sparse)
        assert gamma[1] == 1 and all(z.denominator%p for z in gamma)
        a = solve(log,[p*z for z in log])
        assert all(z.denominator == 1 for z in a)
        v = sequence(p,s,u,0)
        alt = sequence(p,s,u,1)
        if p == 2:
            assert alt[2]-v[2] == -u
        for i in range(1,s+1):
            assert v[i]%p == alt[i]%p == a[p**i]%p
            if v[i]%p:
                break
    print('p',p,'through degree',n,'two Frobenius lifts at four inputs OK')


if __name__ == '__main__':
    for p, s in ((2,5),(3,3),(5,2),(7,2)):
        check(p,s)
