"""Check the M-graded boundary section dimensions by three independent methods."""
from itertools import product
from random import Random

N = (7,3,2)
wt = (6,14,21)
zero = (0,)*10
# C, then arms in order 7,3,2. Store edges of the intersection graph.
arms = {7:range(1,7),3:range(7,9),2:range(9,10)}
edges = [(0,a[0]) for a in arms.values()] + [
    pair for a in arms.values() for pair in zip(a,a[1:])]
def D(m):
    return (m,)+tuple((n-k)*(m//n)+max(m%n-k,0) for n in N for k in range(1,n))

def dot(v,j):
    return -2*v[j]+sum(v[q if i==j else i] for i,q in edges if j in (i,q))

def square(v):
    return sum(v[i]*dot(v,i) for i in range(10))

def combine(weights):
    return tuple(sum(a*b for a,b in zip(weights,cs)) for cs in zip(*(D(m) for m in wt)))

def h0_by_initial_forms(A):
    ans=0
    for m in range(A[0]+1):
        d=m-sum((m+n-1)//n for n in N)
        for n in N:
            alpha=(-m)%n
            bounds=[((n-k)*m-k*alpha-n*A[j]+n*k-1)//(n*k)
                    for k,j in enumerate(arms[n],1)]
            d-=max(0,*bounds)
        ans+=max(0,d+1)
    return ans

def h0_by_peeling(A):
    # Stop at the largest coefficientwise smaller divisor nonnegative on
    # all ten curves. If its square is zero it is mF.
    if min(A)<0:
        return 0
    v=list(A)
    while True:
        bad=[j for j in range(10) if dot(v,j)<0]
        if not bad:
            break
        j=bad[0]
        v[j]-=1
        assert v[j]>=0
    sq=square(v)
    assert sq>=0 and sq%2==0
    if sq:
        return 2+sq//2
    m=v[5]
    assert tuple(v)==tuple(m*x for x in D(6))
    return m+1

def nmon(A):
    # Number of monomials in 13 variables of degree A before the relation.
    # Choose exponents of y,z and count possible exponents of x.
    if min(A)<0:
        return 0
    ans=0
    for b in range(A[0]//14+1):
        for c in range((A[0]-14*b)//21+1):
            rest=[v-b*y-c*z for v,y,z in zip(A,D(14),D(21))]
            if min(rest)>=0:
                ans+=1+min(v//x for v,x in zip(rest,D(6)) if x)
    return ans

def h0_by_hypersurface(A):
    return nmon(A)-nmon(tuple(a-b for a,b in zip(A,D(42))))

def verify():
    count=0
    for a,b,c in product(range(8),range(4),range(3)):
        m=6*a+14*b+21*c
        if m>42:
            continue
        count+=1
        assert all(y>=x for x,y in zip(combine((a,b,c)),D(42)))
    assert count==24
    assert all(any(combine(q)[i]==D(42)[i] for q in [(7,0,0),(0,3,0),(0,0,2)]) for i in range(10))
    H=(231,195,160,126,93,61,30,153,76,115)
    assert all(dot(H,j)==1 for j in range(10))
    rng=Random(49)
    cases=[D(i) for i in range(253)]
    cases += [tuple(k*x for x in H) for k in range(1,4)]
    for _ in range(600):
        base=D(rng.randrange(160))
        cases.append(tuple(x+rng.randrange(-3,4) for x in base))
    for A in cases:
        h=h0_by_initial_forms(A)
        assert h==h0_by_hypersurface(A)==h0_by_peeling(A), (A,h)
        neg=tuple(-x for x in A)
        assert h+h0_by_initial_forms(neg)-2-square(A)//2>=0
    print('24 terms, 10 saturation conditions, 3 Hilbert counts agree on',len(cases),'classes')

if __name__=='__main__':
    verify()
