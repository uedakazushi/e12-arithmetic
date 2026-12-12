"""Finite and rational checks for the arbitrary-slope and singleton examples.

Python 3, no third-party dependencies. Tests the compressed graph equations
and a second independent formula for the moments. This is not a general
automaton implementation.
"""
from fractions import Fraction
from math import factorial, gcd

def valuation(a,p):
    if not a:
        return float("inf")
    if not isinstance(a,int):
        return valuation(a.numerator,p)-valuation(a.denominator,p)
    e=0
    while a%p==0:
        a//=p
        e+=1
    return e

def check(p,q,d,t):
    K=p**q-1
    C=valuation(factorial(d),p)
    assert d>=p and C<q and (p+1)*(d-1)<(p-1)*p**q
    def step(s,b):
        a,carry=s
        w=(a+K*b)%p
        return ((a+K*b)//p, (carry+d*b+w)//p)
    # Verify the two special paths in the single-state graph.
    P=(1,0)
    s=(0,0)
    for b in [1,1]+[0]*(q-1):
        s=step(s,b)
    assert s==P
    for j,b in enumerate([1]+[0]*(q-1),1):
        s=step(s,b)
        assert s==(p**(q-j),d//p**j)
    # Switching to the other coordinate forces a strict increase.
    s=(0,0)
    for j,b in enumerate([1]+[0]*(q-1),1):
        s=step(s,b)
        assert s[1]>=max(1,d//p**j)
    # Direct coefficient comparison, by multiplying the two ordinary
    # series in P_0 T_m - T_0 P_m, m=-e_d.
    N=(p**(q*t)-1)//K
    S=d+K
    H=[Fraction(0)]
    for i in range(1,S*N+2):
        H.append(H[-1]+Fraction(1,i))
    def coeff(j,a):
        return factorial(S*j+a)//factorial(j)**d//factorial(K*j+a)
    def harmonic(j,a,r):
        if r=='special':
            return -H[S*j+a]
        if r=='light':
            return H[S*j+a]-H[j]
        if r=='weighted':
            return S*H[S*j+a]-d*H[j]-K*H[K*j+a]
        raise ValueError(r)
    for r in ('special','light','weighted'):
        if r=='weighted' and d%p==0:
            continue
        value=sum(coeff(N-j,1)*coeff(j,0)*(harmonic(N-j,1,r)-harmonic(j,0,r))
                  for j in range(N+1))
        assert valuation(value,p)==-t*(q-C)
    print('prime',p,'q',q,'d',d,'t',t,'slope',Fraction(q-C,q),'valuation',-t*(q-C))

def singleton(p,a,r):
    # b=1, h=1-z x^{-r}. Direct R_j^- test through z^(p^5).
    den=a//gcd(a,r)
    v=valuation(den,p)
    witnesses=[n for n in range(1,p**5+1) if (n*r)%a]
    need=max([0]+[1+valuation(n,p) for n in witnesses])
    if den==p**v:
        assert need==v
    else:
        assert need==6

if __name__=='__main__':
    for data in ((2,2,2,4),(2,3,3,3),(2,4,5,2),(2,5,7,2),(3,2,4,3),
                 (3,3,7,2),(5,2,6,2),(7,2,8,2)):
        check(*data)
    for p in (2,3,5):
        for a in range(2,25):
            for r in (1,2,5,a,2*a):
                singleton(p,a,r)
    print('singleton tests passed')
