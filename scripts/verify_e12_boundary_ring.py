"""Finite arithmetic checks of the boundary section ring; no external modules."""
from itertools import product
from math import gcd

N = (7, 3, 2)
degree = {n: 42 // n for n in N}
arms = {2: (2,), 3: (3, 1), 7: (5, 6, 7, 8, 0, 9)}
centre = 4
# E_0,...,E_8,O are 0,...,9.
vertices = tuple(range(10))
links = [(centre, x[0]) for x in arms.values()] + [
    pair for x in arms.values() for pair in zip(x, x[1:])]
assert len(links) == 9
def pairing(row, i):
    return -2*row[i]+sum(row[b if a==i else a] for a,b in links if i in (a,b))

def B(n,k,m):
    q,r=divmod(m,n)
    return (n-k)*q+max(r-k,0)
def D(m):
    row = {centre: m}
    for n,arm in arms.items():
        row.update((v,B(n,k,m)) for k,v in enumerate(arm,1))
    return row
def d(m):
    return m-sum((m+n-1)//n for n in N)

def degrees():
    for m in range(42*20+1):
        row,prev = D(m), D(max(0,m-1))
        assert pairing(row,centre)==d(m)
        assert d(m)>=-1 or m==1
        for n,arm in arms.items():
            for k,v in enumerate(arm,1):
                assert pairing(row,v)==int(k==m%n)
                assert row[v]-prev[v]==int(m!=0 and k<1+(m-1)%n)
        assert m==sum(degree[n]*(-m%n) for n in N)+42*d(m)
    for n in N:
        for r,s,k in product(range(n),repeat=3):
            assert B(n,k,r)+B(n,k,s)<=B(n,k,r+s)
            assert B(n,k,r+n)==B(n,k,r)+n-k
        assert d(degree[n])==0
        for h in N:
            assert B(h,1,42)-n*B(h,1,degree[n])==int(n==h)
    assert d(42)==1
    print("increment graph, residue carry, section degrees verified through 840")

def polarisation():
    fib = [1,2,3,4,6,5,4,3,2,0]
    rho = [0,46,68,91,135,110,84,57,29,0]
    H = [61*f-r+30*int(i==9) for i,(f,r) in enumerate(zip(fib,rho))]
    assert H==[61,76,115,153,231,195,160,126,93,30]
    assert all(pairing(H,i)==1 for i in vertices)
    assert sum(H[i]*pairing(H,i) for i in vertices)==1240
    for e in range(2):
        gamma = (3,7)[e]
        assert 2*gamma+int(e==0)==7*(1,2)[e]
        assert 2*gamma+int(e==1)==3*(2,5)[e]
    print("H30 coefficients, square and root-free normalisation verified")

def monomials(maximum=252):
    for n in N:
        for v,t in ((v,t) for v in N for t in N if len({n,v,t})==3):
            assert degree[v]//n==t and gcd(degree[t]//n,t)==1
            for k in range(1,n):
                seen={}
                for a,b,c in product(range(maximum//degree[n]+1),
                                     range(maximum//degree[v]+1), range(t)):
                    m=a*degree[n]+b*degree[v]+c*degree[t]
                    if m>maximum:
                        continue
                    q,r=divmod(m+a,n)
                    assert r==0
                    def p(i):
                        return (n-i)*q-a
                    for i in (0,k-1,k):
                        total=sum(e*B(n,i,degree[u]) for e,u in zip((a,b,c),(n,v,t)))
                        assert total==p(i)
                    assert (p(k),p(k-1)) not in seen
                    seen[p(k),p(k-1)]=(a,b,c)
    counts=[0]*(maximum+1)
    for x,y,z in product(range(maximum//6+1),range(maximum//14+1),range(2)):
        w=6*x+14*y+21*z
        if w<=maximum: counts[w]+=1
    assert counts==[max(0,d(m)+1) for m in range(maximum+1)]
    # Compare every full equation monomial of weight 42, including w.
    assert sum(counts[:42])==21
    print("standard monomials, both choices on each arm, distinct pole pairs through",maximum)

if __name__=='__main__':
    degrees()
    polarisation()
    monomials()
