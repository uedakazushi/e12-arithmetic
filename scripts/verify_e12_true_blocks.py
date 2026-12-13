"""Run python3 verify_e12_true_blocks.py with no dependencies."""
from fractions import Fraction as Q
from math import comb, gcd

def val(x, p):
    assert x > 0
    c = 0
    while x % p == 0:
        c += 1
        x //= p
    return c

def binv(n, m, p):
    r = n-m
    result = 0
    while n:
        n //= p; m //= p; r //= p
        result += n-m-r
    return result

def coeff_by_CT(a, b, n):
    # coefficient of X^(-a(a-b)n) z^(an) in
    # (1+zX^(b-a))^((a-b)n) log(1+zX^(b-a)).
    return sum(Q((-1)**(a*n-i-1)*comb((a-b)*n, i), a*n-i)
               for i in range((a-b)*n+1))

def coeff(a,b,n):
    return Q((-1)**(b*n-1),b*n*comb(a*n,b*n))

def verify_radial():
    checks = [0]*3
    for a in range(2,35):
        for b in range(1,a):
            if gcd(a,b) != 1: continue
            for n in range(1,7):
                assert coeff_by_CT(a,b,n) == coeff(a,b,n)
                checks[0] += 1
            for p in (2,3,5,7,11,13,17,19,23,29,31,37):
                k = 1
                while p**k < a: k += 1
                for j in range(k,k+15):
                    n = p**j-1
                    assert binv(a*n,b*n,p) == j
                    assert gcd((a-b)*n,a*n)%p
                    checks[1] += 1
                N=2*k
                if p**N > 4600: continue
                cp = 0
                for n in range(1,(p**N-1)//a+1):
                    W=coeff(a,b,n)
                    if n%p==0: W -= coeff(a,b,n//p)/p
                    cp=max(cp,val(W.denominator,p))
                assert N-k+val(b,p)<=cp<=N-1+val(b,p)
                checks[2]+=1
    print('CT coefficients, binomial valuations, box maxima:', *checks)

def verify_chart():
    # Evaluate the polynomial part of theta; formal precision M(k+1).
    # The primitive kth root here is a literal k-cycle e, then we factor by
    # 1+e+...+e^(k-1) for prime k. The A_j are independent integer test values.
    checks = 0
    for k in (2,3,5,7):
        for M in (1,2,3,5,6,7):
            for delta in range(6):
                cap=M*(k+1)
                prod={(0,0,0):1}
                for j in range(k):
                    terms = {(0,0,0):1}
                    A = 0 if j==0 else 4*j+delta
                    for i in range(M+1):
                        terms[(1,M+M*k*i,j)]=-comb(M,i)*A**i
                    out={}
                    for (x,d,f),c in prod.items():
                        for (y,h,g),v in terms.items():
                            if d+h>=cap: continue
                            key=(x+y,d+h,(f+g)%k)
                            out[key]=out.get(key,0)+c*v
                    prod=out
                for i in range(k+1):
                    for j in range(cap):
                        u=[prod.get((i,j,h),0) for h in range(k)]
                        expected=int(i==j==0)-int(i==k and j==M*k)
                        assert {u[0]-a for a in u[1:]} == {expected}
                checks+=1
    print('Cyclotomic leading terms:', checks)

def verify_shift():
    # V'=(1,1,-1), D=(r2-r1)(1-r1*r3)(1-r2*r3), eta=1
    # with Laurent Fourier variables tested on a bounded grid.
    from itertools import product
    checks=0
    for a in product(range(13),repeat=3):
        v=a[0]+a[1]-a[2]
        Dterms=[]
        for i,j,k in product(range(2),repeat=3):
            if i+j<=a[0] and 1-i+k<=a[1] and j+k<=a[2]:
                Dterms.append(((-1)**(i+j+k), (a[0]-i-j)+(a[1]-(1-i)-k)-(a[2]-j-k)))
        for b in range(-32,33):
            coeff=sum(x for x,w in Dterms if w==-b)
            if coeff:
                assert v==1-b
                assert sum(t>=3 for t in a)<=1
                checks+=1
    print('Nonzero shifted coefficients:',checks)

if __name__=='__main__':
    verify_radial()
    verify_chart()
    verify_shift()
