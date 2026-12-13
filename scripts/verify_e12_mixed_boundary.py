"""Finite combinatorics only; no numerical PDE or determinant-sign assertion."""
from itertools import permutations,product
from collections import Counter
U=15
weights=range(1,U)
for jumps in [0,1,2]:
    cases=Counter()
    for neg in product(weights,repeat=max(1,jumps)):
        end=neg if not jumps else tuple(U-a for a in neg[1:]+neg[:1])
        if any(b&~a for a,b in zip(neg,end)): continue
        d=[sum((a^b)>>k&1 for a,b in zip(neg,end)) for k in range(4)]
        if len(set(d))==1: cases[d[0]]+=1
    assert set(cases)<= {0}
    print(jumps,'flip(s) on a closed real boundary, degree counts',dict(cases))
patterns=Counter()
for r in (2,3,4):
    for labels in product(range(r+1),repeat=4):
        if not all(i in labels for i in range(1,r+1)): continue
        sizes=tuple(sorted(labels.count(i) for i in range(1,r+1)))
        full=0 not in labels
        d=r-1-full
        free_dim=2+3*d-sum(3-a for a in sizes)
        assert free_dim==(0 if full else sum(sizes)-1)
        patterns[full,sizes,d,free_dim]+=1
print('full, sizes, degree, free dimension',dict(patterns))
def trees(n):
    if n==1: yield (0,); return
    for k in range(1,n):
        for l in trees(k):
            for r in trees(n-k):
                yield (l,r)
def intervals(t,start):
    if len(t)==1: return [(start,start+1)]
    l=intervals(t[0],start)
    r=intervals(t[1],l[-1][1])
    return l+r+[(start,r[-1][1])]
count=0
for w in permutations([1,2,4,8,0]):
    m=w.index(0)
    for t in trees(5):
        ints=intervals(t,0)
        for a,b in ints:
            if b<=m:
                v=sum(w[a:b])
                assert v.bit_count()==b-a
                if v==U: assert (a,b,m)==(0,4,4)
            if a<=m<b and a+1<b:
                l,r=[(u,v) for u,v in ints if a<=u<v<=b and (u,v)!=(a,b)
                     and not any(a<=x<=u<v<=y<=b and (x,y) not in [(u,v),(a,b)] for x,y in ints)]
                assert sum(x<=m<y for x,y in [l,r])==1
        count+=1
assert count==120*14
print('ordered words x binary refinements',count)
