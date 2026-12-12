"""Exact checks for I_1=(1,2), I_2=(-1), p=2, E(t,z,0)=exp(B(t z^2))."""
from fractions import Fraction
from math import comb, factorial

def valuation(q, p):
    if not q:
        return float("inf")
    def v(n):
        t=0
        while n % p == 0:
            n//=p
            t+=1
        return t
    return v(q.numerator)-v(q.denominator)

def exponential(degree):
    derivative=[Fraction((-1)**(k-1), comb(2*k,k)) for k in range(1, degree+1)]
    E=[Fraction(1)]
    for n in range(1,degree+1):
        E.append(sum(derivative[k-1]*E[n-k] for k in range(1,n+1))/n)
    return E

if __name__=="__main__":
    E=exponential(380)
    for p in (2,3,5,7,11,13,17,19):
        q=(p+1)//2
        v=[valuation(a,p) for a in E]
        assert min(v[:q])==0
        for n in range(1,2*p+1):
            assert min(v[:n*q+1])==v[n*q]==-n-valuation(factorial(n),p)
        print(p,3*q, v[q], v[2*p*q])
