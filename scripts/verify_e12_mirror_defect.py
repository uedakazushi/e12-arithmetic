#!/usr/bin/env python3
"""Exact finite checks for the mixed non-Fano example and signed obstruction."""
from fractions import Fraction as Q
from math import comb

for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]:
    n = (p + 1) // 2
    # Vectors (1,2);(-1), choose p-index 2 and set r3=0.
    # Z=t*z1^2 parametrizes u=(2,-1,0).
    L = [Q()] + [Q((-1)**(i-1), i*comb(2*i,i)) for i in range(1,n+1)]
    E = [Q(1)]
    for i in range(1,n+1):
        E.append(sum(j*L[j]*E[i-j] for j in range(1,i+1))/i)
    assert all(e.denominator % p for e in E[:-1])
    assert E[n].denominator % p == 0 and E[n].denominator % (p*p)
    # At m=1 choose w=(1,(p-1)/2,0) and a corresponding to z1.
    # e=(z1-degree 1,t-degree (p+1)/2,0), so e+p*a corresponds to Z^n.
    if p > 2:
        actual=p*L[n]
        assert actual.numerator * pow(actual.denominator,-1,p) % p == n%p
print("All 25 tested primes gave the claimed obstruction through p=97.")
