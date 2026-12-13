"""Independence of the lift s of the mod-2 coefficient."""
from verify_e12_higgs_cyclic_four import *
from verify_e12_higgs_shuffle import F
from itertools import combinations
p=4
sign=-1
weight=(0,)*5
left,right = [pieces(p,2+j,p-j)[weight] for j in (0,1)]
vx = [x for x in right if orbit(x,p,sign)]
idx = {x:i for i,x in enumerate(vx)}
u = [orbit(x,p,sign) for x in left if orbit(x,p,sign)]
cols = [column(((z,a*c) for x,a in col for z,c in differential(*x) if z in idx),idx)
        for col in u]
piv = {}
rem,_ = eliminate(cols,piv)
g=6
first = divide(rem,g)[0]
def norm(v):
    out=Counter()
    for key,m in v.items():
        for j,item in enumerate(rotations(key,4)):
            out[item]+=m*sign**j
    return out
h=Counter()
delta=Counter()
def cyc(word,form):
    return Counter({k:1 for k in rotations((word,form),3)})
for i,j in combinations(range(10),2):
    delta.update(cyc((i,j,F),(i,j)))
for i in range(10):
    h.update(cyc((E,i,F),(i,)))
    for a in range(0,10,2):
        if i//2<a//2:
            h.update(cyc((i,a,a+1),(i,)))
            h.update(cyc((i,a+1,a),(i,)))
        if i==a:
            h.update(cyc((i,i,i+1),(i,)))
assert differential_sum(h)=={k:v*2 for k,v in delta.items()}
def contract(l,r):
    out=Counter()
    for (w,I),m in l.items():
        for (z,J),n in r.items():
            if w[-1]^1!=z[-1] or not set(I).isdisjoint(J):
                continue
            out[w[:-1]+z[:-1],tuple(sorted(I+J))]+=m*n*(-1)**sum(i>j for i in I for j in J)
    return {k:v for k,v in out.items() if v}
P=contract(h,delta)
B={k:v for k,v in norm(P).items() if v}
assert not differential_sum(B)
v={idx[x]:c for x,c in B.items() if x in idx}
residue=reduce_by(v,piv)
print('First invariant:', len(v), 'orbits, residual = 12 times primitive column')
assert residue == {i: 12*c for i,c in first.items()} and len(v)*4 == len(B)
Q=contract(h,h)
R={k:v for k,v in Q.items() if k[0][:2]<k[0][2:]}
print('Q,R',len(Q),len(R))

def rotate(v):
    # (P t)(a,b,c,d) = -P(b,c,d,a)
    return Counter({rotations(x,4)[-1]: -n for x,n in v.items()})


def add(*vs):
    total=Counter()
    for v in vs:
        total.update(v)
    return {x:n for x,n in total.items() if n}


assert B==dict(rotate(B)) and not differential_sum(B)
G=add(R,rotate(R))
assert add(G,{k:-v for k,v in rotate(G).items()})==Q
p2=rotate(rotate(P))
p3=rotate(p2)
dg=differential_sum(G)
assert sum(n % 2 for n in dg.values()) == 1360
second=add(p2,p3,p2,p3,{k:-v for k,v in dg.items()})
assert second==dict(rotate(second)) and not differential_sum(second)
print("support", len(P), len(Q), len(B), len(second))
assert (len(P),len(Q),len(B),len(second))==(1080,1800,480,1440)
v={idx[x]:c for x,c in second.items() if x in idx}
residue=reduce_by(v,piv)
assert len(v)*4==len(second) and len(piv)==1174
assert residue=={i:24*c for i,c in first.items()}
print('Second invariant:',len(v),'orbits, residual = 24 times primitive column')
