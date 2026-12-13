"""Small independent consistency checks for ams-cox-fibres.tex."""
from itertools import product, combinations

weights = (1,6,14,21)
arms = (7,3,2)
edges = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,7),(7,8),(0,9)]


def D(m):
    return [m] + [(n-k)*(m//n)+max(m%n-k,0) for n in arms for k in range(1,n)]


def Z(m):
    return [a-b for a,b in zip(D(m),D(m-1))]


def intersection(a,b):
    return sum(a[i]*b[j]+b[i]*a[j] for i,j in edges) - 2*sum(x*y for x,y in zip(a,b))


for n in arms:
    for k in range(1,n):
        m = 43-k*(42//n)
        assert intersection(Z(m),Z(m+42//n))==-1
print("OK: nine restriction morphisms have Euler value 1")

complete = {(a,b):(-6*a-14*b-1)%21+1 for a,b in product(range(7),range(3))}
assert set(complete.values())==set(range(1,22))
missing = {(a,b) for a,b in complete if a==6 or b==2}
for a,b in ((a,2) for a in range(6)):
    assert sum(x==a for x,y in missing)==1
    missing.remove((a,b))
for b in range(3):
    assert sum(y==b for x,y in missing)==1
    missing.remove((6,b))
assert not missing
terms = [t for k in range(5) for t in combinations(weights,k)]
for q,n in ((6,7),(14,3)):
    for delta in range(1,n-1):
        assert [t for t in terms if sum(t)%42==delta*q]==([(q,)] if delta==1 else [])
print("OK: residues, nine leaf removals and the Tate supports before the last step")

# Matrix of graded lengths of the truncated modules T_j.
# Multiplication by the inverse Hilbert series is the Euler characteristic
# of tensoring by the simple modules in the finite directed category.
bound = 85
h = [1]+[0]*(bound-1)
for w in weights:
    for i in range(w,bound):
        h[i] += h[i-w]
for i in range(bound-1,41,-1):
    h[i] -= h[i-42]
inv = [sum((-1)**len(t) for t in terms if sum(t)<=i and (i-sum(t))%42==0)
       for i in range(bound)]
for i in range(bound):
    for r in range(i+1):
        assert sum(inv[i-j]*h[j-r] for j in range(r,i+1))==int(i==r)
print("OK: 85 triangular rows in the finite simple-module construction")
