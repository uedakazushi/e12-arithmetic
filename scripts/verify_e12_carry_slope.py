"""Exact checks of the half-slope example. Python 3 standard library only."""
from fractions import Fraction as Q
from math import factorial
from itertools import product

def valuation(r):
    if r==0:
        return float('inf')
    def v(n):
        return (n & -n).bit_length()-1
    return v(r.numerator)-v(r.denominator)

root=(0,0)
C=(1,0)
B=(2,1)
# Every entry is a pair of destinations for third-letter digits 0 and 1.
graph={
    (0,0):((0,0),(1,1)), (1,1):((0,1),(2,1)), (0,1):((0,0),(1,2)),
    (2,1):((1,0),(2,2)), (1,0):((0,0),(2,1)), (1,2):((0,1),(2,2)),
    (2,2):((1,1),(2,2))}
for (a,d),tu in graph.items():
    for b,t in enumerate(tu):
        j=(a+b)%2
        assert t==((a+3*b-j)//2,(d+2*b+j)//2)
        if t==B:
            assert b==1 and (a,d) in (C,(1,1))
        if t==C:
            assert b==0 and (a,d)==B

def weight(s,t):
    return s[1]+t[1]+int(s==t)-1

for a,b in product(graph,repeat=2):
    if weight(a,b)<0:
        assert {a,b}=={C,root}
        assert all(weight(s,t)>=0 for s,t in product(graph[a],graph[b]))
assert C in graph[B] and B in graph[C]
assert weight(B,root)+weight(C,root)==-1

D=180
H=[Q(0)]
for i in range(1,5*D+2):
    H.append(H[-1]+Q(1,i))
def coef(i,a=0):
    return factorial(5*i+a)//(factorial(i)**2*factorial(3*i+a))
def log(i,a):
    return H[5*i+a]-H[3*i+a]
for t in range(6):
    terms=[coef(j,1)*coef(t-j,0)*(log(j,1)-log(t-j,0)) for j in range(t+1)]
    assert sum(terms)==[0,2,192,18224,Q(5321960,3),176755503][t]
    assert [(j,valuation(c)) for j,c in enumerate(terms) if valuation(c)<0]==[
        [],[],[(0,-1),(2,-1)],[],[(0,-2),(4,-2)],[(1,-1),(5,-1)]][t]
P=[coef(i) for i in range(D+1)]
def coeffs(r):
    T=[P[i]*(H[5*i]-H[r*i]) for i in range(D+1)]
    return [sum(T[n-2*j]*P[j]-T[j]*P[n-2*j]/2 for j in range(n//2+1))
            for n in range(D+1)]
A0,A1,A3=map(coeffs,(0,1,3))
for name,S,c in [('special',A0,1),('first and third',A1,1),('second',A3,3),
                  ('product',[2*x+3*y for x,y in zip(A1,A3)],2)]:
    E=[valuation(t) for t in S]
    for k in range(1,6):
        target=(2*4**(k+c-1)+1)//3
        first=next((n for n,v in enumerate(E) if v<=-k),None)
        if target<=D:
            assert first==target and E[first]==-k
        else:
            assert first is None
    for n in range(10):
        e=max(0,-min(E[:(2**n-1)//3+1]))
        assert e==max(0,n//2-c)
    print(name,'verified through degree',D,'and box n=9')
