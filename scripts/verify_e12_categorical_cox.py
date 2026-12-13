"""Exact checks for the simultaneous translation in ams-categorical-cox."""
from itertools import product, combinations
from math import gcd
from random import Random

orders = (7, 3, 2)
weights = (6, 14, 21)
H = (231, 195, 160, 126, 93, 61, 30, 153, 76, 115)
witnesses = [(70,12,5), (51,8,13), (35,4,20), (22,3,24), (12,2,27),
             (5,1,29), (1,3,28), (58,5,13), (42,1,20), (58,23,1)]


def degree(m):
    return (m,) + tuple((n-k)*(m//n) + max(m%n-k,0)
                        for n in orders for k in range(1,n))


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def ceiling(a,b):
    assert b > 0
    return -((-a)//b)


rows = list(zip(*(degree(i) for i in weights)))
dual = []
for i, (row,v) in enumerate(zip(rows,witnesses)):
    assert gcd(*row) == 1 and min(v)>0 and dot(row,v)==3*H[i]
    assert all(dot(row_j,v)<3*H[j] for j,row_j in enumerate(rows) if j!=i)
    dual.append(next(u for u in product(range(-5,6),repeat=3) if dot(row,u)==1))

supports = []
terms = 0
for exp in product(*(range(n+1) for n in orders)):
    m = dot(exp,weights)
    if m > 42:
        continue
    terms += 1
    diff = [d-dot(row,exp) for d,row in zip(degree(42),rows)]
    assert min(diff)>=0 and diff[0]==42-m
    if m==42:
        supports.append({i for i,t in enumerate(diff+list(exp)) if t})
assert len(supports)==3 and terms==24
assert all(x.isdisjoint(y) for x,y in combinations(supports,2))
for pair in combinations(range(13),2):
    assert any(x.isdisjoint(pair) for x in supports)


def bound(A,i):
    v = witnesses[i]
    z = [a*A[i] for a in dual[i]]
    r = max([0, ceiling(1-A[0],3*H[0])] +
            [ceiling(-a,3*h) for a,h in zip(A,H)] +
            [ceiling(-a,b) for a,b in zip(z,v)] +
            [ceiling(dot(row,z)-A[j],3*H[j]-dot(row,v))
             for j,row in enumerate(rows) if j!=i])
    return r,z


random = Random(2347)
for _ in range(1000):
    A = [random.randint(-10**9,10**9) for _ in H]
    claims = [bound(A,i) for i in range(10)]
    r0 = max(r for r,z in claims)
    for r in (r0,r0+100):
        P = [3*r*h+a for h,a in zip(H,A)]
        assert min(P)>=0 and P[0]>0
        for i,(_,z) in enumerate(claims):
            exp = [r*b+a for b,a in zip(witnesses[i],z)]
            assert min(exp)>=0 and dot(rows[i],exp)==P[i]
            assert all(dot(row,exp)<=p for p,row in zip(P,rows))
print("OK: 10 equalities, 90 strict inequalities, 24 terms, 78 variable pairs, 20000 avoidance checks")
