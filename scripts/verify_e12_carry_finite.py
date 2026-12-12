"""Exact checks for the finite criterion, exceptional family and top denominators.

Use python3 verify_e12_carry_finite.py with the standard library.  The finite
checks test the proof identities, not an implementation of the general
automaton, whose size can be much larger than the displayed examples.
"""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, factorial as fac

def valuation(x, p):
    if x == 0:
        return float("inf")
    if not isinstance(x, int):
        return valuation(x.numerator,p)-valuation(x.denominator,p)
    j=0
    while x%p==0:
        j+=1
        x//=p
    return j

@cache
def J(n,p):
    a=1
    for i in range(1,n+1):
        if i%p:
            a*=i
    return a

@cache
def Hstar(n,p):
    return sum((Q(1,i) for i in range(1,n+1) if i%p),Q(0))

def A(d,a):
    n=fac(d+sum(a))
    for i in a:
        n//=fac(i)
    return n

def verify_unit(p):
    # One block.  Other blocks cancel from a coordinate difference.
    for d in range(3):
        for w in ((0,0,0),(1,p-1,0),(p-1,p-1,p-1)):
            for a in ((0,0,0),(1,3,p),(4,p*p,1)):
                def rho(b):
                    out=Q(J(d+sum(w)+p*sum(b),p))
                    for i,x in enumerate(b):
                        out/=J(w[i]+p*x,p)
                    return out
                t=(d+sum(w))//p
                z=tuple(x+p*y for x,y in zip(w,a))
                assert A(d,z)==p**t*A(t,a)*rho(a)
                assert valuation(rho(a)-rho((0,0,0)),p)>=1
                for i,j in product(range(3),range(3)):
                    b=list(a)
                    b[i]+=p**j
                    lhs=(rho(b)-rho(a))/p**(j+1)
                    rhs=rho(a)*(Hstar(d+sum(w)+p*sum(a),p)-Hstar(w[i]+p*a[i],p))
                    assert valuation(lhs-rhs,p)>=j+1

def verify_family(p,d,depth=24):
    # Compressed finite graph for v=(e_1,...,e_d,-p*1).
    root=(0,0)
    graph={}
    todo=[root]
    while todo:
        x=todo.pop()
        if x in graph:
            continue
        a,k=x
        graph[x]=[(b,(k+d*a+b)//p) for b in range(p)]
        todo+=graph[x]
    assert graph[root]==[(b,0) for b in range(p)]
    for s,t in product(graph,repeat=2):
        active=s!=t and s[1]==t[1]==0
        for u,v in product(graph[s],graph[t]):
            weight=u[1]+v[1]-1+int(u==v)
            if active:
                assert weight>=1
            if weight<0:
                assert u!=v and u[1]==v[1]==0 and weight==-1
            assert weight>=u[1]-int(u!=root)+v[1]-int(v!=root)
    # Direct rational computation of ordinary and distinguished components.
    M=d*p+1
    H=[Q(0)]
    for j in range(1,M*depth+d*(p-1)+1):
        H.append(H[-1]+Q(1,j))
    def c(j,a):
        return fac(M*j+d*a)//(fac(p*j+a)**d*fac(j))
    P=[c(j,0) for j in range(depth+1)]
    for label in ("basis","last","distinguished"):
        def h(j,a):
            if label=="basis":
                return H[M*j+d*a]-H[p*j+a]
            if label=="last":
                return H[M*j+d*a]-H[j]
            return -H[M*j+d*a]
        for a in range(1,p):
            for n in range(depth+1):
                moment=sum(c(n-j,a)*P[j]*(h(n-j,a)-h(j,0)) for j in range(n+1))
                assert valuation(moment,p)>=1
                if n==0:
                    assert moment!=0
        B=[Q(0)]
        E=[Q(1)]
        for n in range(1,depth+1):
            B.append(P[n]*h(n,0)-sum(P[k]*B[n-k] for k in range(1,n+1)))
            E.append(sum(k*B[k]*E[n-k] for k in range(1,n+1))/n)
            assert valuation(E[n],p)>=0
    print(f"p={p}, d={d}, states={len(graph)}, depth={depth}: success")

for p in (2,3,5):
    verify_unit(p)
    for d in (2*p,2*p+1):
        verify_family(p,d)

for p in (2,3,5,7,11):
    k=1
    while p**k<=10000:
        n=p**k-1
        assert p**k<=2*n<p**(k+1)
        assert valuation(comb(2*n,n),p)==k
        k+=1
print("factorial units, difference quotients, graphs, moments and denominator tests passed")

for p in (2,3,5,7,11):
    for d in range(p,2*p+3):
        def C(n):
            return fac((d*p+1)*n)//(fac(p*n)**d*fac(n))
        for n in range(1,12):
            assert C(n)%p==0
            assert (C(n)-C(n%p)*C(n//p))%p==0
        if d<2*p:
            H=sum(Q(1,j) for j in range(1,d+1))
            for a in (H,H-1,(d*p+1)*H-d*p):
                assert valuation(fac(d)*a,p)==0
print("Lucas congruences and the dimension threshold checked")
