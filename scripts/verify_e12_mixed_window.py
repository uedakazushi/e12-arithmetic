#!/usr/bin/env python3
"""Complete mixed invariant lattices and indecomposables through weight 84.

The full downward-closed window is saturated with multiplication closure.
Every indecomposable block is checked against the exact certificate below.
The default weight84 run took about seven minutes in the reference runtime;
weight60 is a smaller subwindow. Only the standard library is required.
This computes a finite window and proves a generator lower bound, not a
complete presentation or a global stopping stage.
"""
from fractions import Fraction as Q
from math import comb
from time import monotonic
import sys
from e12_lattice import LatticeArithmetic

W = int(sys.argv[1]) if len(sys.argv)>1 else 84
assert 1 <= W <= 84, "Certified mixed window: 1 <= weight <= 84"
L = LatticeArithmetic(12, 7, W)
weights=(4,6,10,12,16,18,22,24,28,30,36,42)
fidx={4:0,3:2,2:4,1:6,0:8}
gidx={6:1,5:3,4:5,3:7,2:9,1:10,0:11}
v=[L.variable(i) for i in range(12)]
c=v[1]
f={j:v[i] for j,i in fidx.items()}
g={j:v[i] for j,i in gidx.items()}|{7:L.constant(1)}
initial={}
for j in range(5):
    p={}
    for k in range(j,5):
        p=L.add(p,L.multiply(f[k],L.power(c,k-j)),Q(comb(k,j)*(-1)**(k-j)*7**(4-k)))
    initial[28-6*j]=[p]
for j in range(6):
    p={}
    for k in range(j,8):
        p=L.add(p,L.multiply(g[k],L.power(c,k-j)),Q(comb(k,j)*(-1)**(k-j)*7**(7-k)))
    if j:p=L.scale(p,Q(1,7))
    initial[42-6*j]=[p]

def fdegree(p):
    ds={sum(m[i] for i in fidx.values()) for m in p}
    assert len(ds)==1
    return next(iter(ds))

def qdims(w):
    d=[0]*(w+1);d[0]=1
    for a in (4,10,12,16,18,22,24,28,30,36,42):
        for n in range(a,w+1):d[n]+=d[n-a]
    return d

EXPECTED = (
    (4, 1, 1, 1, ()),
    (10, 1, 1, 1, ()),
    (12, 0, 1, 1, ()),
    (16, 1, 2, 1, ()),
    (18, 0, 1, 1, ()),
    (20, 2, 3, 0, (2,)),
    (22, 1, 3, 1, (1,)),
    (24, 0, 2, 1, ()),
    (26, 2, 4, 0, (1,)),
    (28, 1, 5, 1, (2,)),
    (30, 0, 2, 1, ()),
    (30, 3, 5, 0, (1,)),
    (32, 2, 8, 0, (2, 1)),
    (34, 1, 6, 0, (2, 1)),
    (36, 0, 4, 1, (3,)),
    (38, 2, 10, 0, (2, 1)),
    (40, 1, 10, 0, (2, 2)),
    (42, 0, 4, 1, (1,)),
    (44, 2, 17, 0, (2, 1)),
    (46, 1, 13, 0, (2, 1, 1, 1)),
    (48, 0, 6, 0, (3,)),
    (48, 3, 22, 0, (2,)),
    (50, 2, 22, 0, (2, 1, 1)),
    (52, 1, 18, 0, (2, 2, 1)),
    (54, 0, 7, 0, (3, 1)),
    (54, 3, 30, 0, (1, 1)),
    (56, 2, 33, 0, (2, 1, 1)),
    (58, 1, 23, 0, (2, 1, 1, 1)),
    (58, 4, 35, 0, (1,)),
    (60, 0, 10, 0, (3, 2)),
    (60, 3, 45, 0, (1, 1)),
    (62, 2, 42, 0, (1, 1, 1, 1)),
    (64, 1, 31, 0, (2, 1, 1, 1)),
    (66, 0, 11, 0, (2, 1)),
    (66, 3, 61, 0, (1, 1, 1)),
    (68, 2, 59, 0, (1, 1, 1, 1)),
    (70, 1, 38, 0, (2, 1, 1, 1, 1)),
    (72, 0, 16, 0, (3, 2)),
    (72, 3, 85, 0, (1, 1)),
    (74, 2, 74, 0, (2, 1, 1, 1, 1)),
    (74, 5, 83, 0, (1,)),
    (76, 1, 50, 0, (2, 2, 1)),
    (76, 4, 107, 0, (2,)),
    (78, 0, 17, 0, (2, 1)),
    (78, 3, 111, 0, (2, 1, 1, 1)),
    (80, 2, 99, 0, (2, 2, 1, 1)),
    (82, 1, 61, 0, (2, 2, 1, 1, 1)),
    (82, 4, 141, 0, (1, 1, 1)),
    (84, 0, 23, 0, (2, 2)),
    (84, 3, 150, 0, (2, 1, 1, 1)),
)

start=monotonic()
components=L.algebra_closure(initial)
qd=qdims(W)
stages=[]
for stage in range(25):
    assert all(len(components[d])==qd[d] for d in range(W+1))
    divided={d:L.one_division(components[d]) for d in range(1,W+1)}
    dims={d:len(divided[d])-len(components[d]) for d in divided}
    nz={d:n for d,n in dims.items() if n}
    stages.append(nz)
    print('STAGE',stage,'kernels',nz,'elapsed',round(monotonic()-start,2),flush=True)
    if not nz:break
    components=L.algebra_closure(divided)
else:raise RuntimeError('No saturation by stage24')

out=[]
for d in range(1,W+1):
    if not components[d]:continue
    fdlist=sorted({fdegree(p) for p in components[d]})
    for fd in fdlist:
        full=L.basis_of([p for p in components[d] if fdegree(p)==fd])
        dec={}
        for a in range(1,d//2+1):
            for p in components[a]:
                fp=fdegree(p)
                for q in components[d-a]:
                    if fp+fdegree(q)==fd:L.insert(dec,L.multiply(p,q))
        free=len(full)-len(dec)
        successive=dec
        dims=[]
        for it in range(20):
            div=L.one_division(list(successive.values()))
            n=len(div)-len(successive)
            if not n:break
            dims.append(n)
            successive=L.basis_of(div)
        else:raise RuntimeError('Smith depth too large')
        if free or dims:
            exps=[sum(n>=i for n in dims) for i in range(1,(dims[0] if dims else 0)+1)]
            row={'weight':d,'fdegree':fd,'rank':len(full),'free':free,'exponents':exps}
            out.append(row)
            print('INDEC',row,'elapsed',round(monotonic()-start,2),flush=True)
        if not free:
            assert all(L.member(successive,p) for p in full.values())
            assert all(L.member(full,p) for p in successive.values())
answer={'weight_limit':W,'saturated_stage':stage,'stages':stages,'indecomposables':out,'elapsed':monotonic()-start}
answer['generator_lower_bound']=sum(r['free']+len(r['exponents']) for r in out)
observed=[(r['weight'],r['fdegree'],r['rank'],r['free'],tuple(r['exponents'])) for r in out]
assert observed == [r for r in EXPECTED if r[0] <= W]
if W == 84:
    assert stage == 7
    assert [s.get(84, 0) for s in stages] == [400,382,297,184,66,26,19,0]
    assert answer['generator_lower_bound'] == 116
print('PASS: all certified indecomposable blocks and ranks match exactly.')
print('RESULT',answer['generator_lower_bound'], 'elapsed',round(monotonic()-start,2),flush=True)
