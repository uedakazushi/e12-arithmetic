#!/usr/bin/env python3
"""Finite tests for the two ends of the Cardy interval. Python >= 3.9."""
from cmath import exp as cexp
from itertools import product
from math import exp, isclose, pi, gcd, comb
from fractions import Fraction as Q


def spectral_test():
    # d_s + lambda, forcing f(s) = (2 - i) exp(i omega s).
    # A = i d_t has eigenfunction exp(-i lambda t).
    for T, lam in product((4, 8, 16, 32, 64), range(-8, 9)):
        initial = 1+1j if lam else 0
        origin = 0 if lam > 0 else T if lam < 0 else T/2
        omega = .7
        def value(s):
            return ((2-1j)*cexp(1j*omega*s)/(lam+1j*omega)
                    + exp(-lam*(s-origin)) * (initial
                    - (2-1j)*cexp(1j*omega*origin)/(lam+1j*omega)))
        assert abs(value(origin)-initial)<1e-13
        for i in range(1, 50):
            s, h = T*i/50, 1.e-5
            residual = ((value(s+h)-value(s-h))/(2*h) + lam*value(s)
                         - (2-1j)*cexp(1j*omega*s))
            assert abs(residual) < 1.e-7
        delta = .8
        for i, j in product(range(21), repeat=2):
            s, t = T*i/20, T*j/20
            d = lambda x: min(x, T-x)
            exponent = delta*(d(s)-d(t))-lam*(s-t)
            if lam*(s-t)>0:
                assert exponent <= -(abs(lam)-delta)*abs(s-t)+1.e-12
            if not lam and min(s, T/2)<=t<=max(s, T/2):
                assert isclose(exponent, -delta*abs(s-t), abs_tol=1.e-12)
        if not lam:
            # f0=1 gives v=s-T/2, with unweighted squared norm ratio T^2/12.
            assert Q(T**3, 3) - Q(T**3, 2)+Q(T**3, 4) == Q(T**3, 12)
    print("85 Fourier boundary problems, residual and weighted kernels OK")


def annulus_test():
    # w cylinder of width 1 and period 2T.  Left and right refer
    # to the two triangles centered at the prescribed punctures.
    for L in (1., .5, .1, .01):
        T=pi/L
        z = lambda w: cexp(1j*L*w)
        assert abs(z(0)-1) < 1.e-12 and abs(z(T+1j)+exp(-L)) < 1.e-12
        for d in (-T/5, 0, T/5):
            for y in (0,.5,1):
                w=d+1j*y
                assert abs(z(T+w)-z(-T+w))<1.e-12
                assert abs(z(T+w)+z(w))<1.e-12
        # CY right end feeds mu left, CY left feeds mu right.
        assert (T+T) % (2*T) == 0 and (T-T) % (2*T) == 0
    # Splitting both extra boundary words into three consecutive parts
    # covers each coefficient map and each deformed product once.
    def cuts(n):
        return {(i,j-i,n-j) for i in range(n+1) for j in range(i,n+1)}
    for n,m in product(range(13), repeat=2):
        inner, outer = cuts(n),cuts(m)
        assert len(inner)*len(outer)==comb(n+2,2)*comb(m+2,2)
        assert all((m,n)==(sum(y),sum(x)) for x,y in product(inner,outer))
    print("annulus and 169 distributions of word lengths OK")


def contact_test():
    values=0
    for k in [1,2]:
        for orders in product(range(1,9), repeat=2*k):
            codim = 2*sum(orders)+(4-2*k)
            loss = codim-4
            assert loss >= 2*k
            assert (loss==2*k)==all(a==1 for a in orders)
            values+=1
    print(values, "contact pairs at the diagonal OK")


def units():
    tests=0
    for p,e in [(2,1),(2,4),(3,2),(7,1)]:
        q=p**e
        for a,gamma,nu,s,t in product(range(q),range(q),range(q),(-1,1),(-1,1)):
            c = s*a*gamma
            if (nu*c-t*gamma)%q: continue
            if gcd(gamma,q)==1:
                assert (a*nu-s*t)%q==0
                tests+=1
    print(tests, "two cap identities with invertible scalar OK")


if __name__=='__main__':
    spectral_test()
    annulus_test()
    contact_test()
    units()
