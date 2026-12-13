"""Integral twisted symmetry and exact F2 universal triangle coboundaries.

The columns for a primitive are products of four edge matrix entries,
two entries times Y, or Y squared. Scalar exponents use 4-bit digits.
The low 8 bits in a form give theta_0,...,theta_5,l,m.
"""
from verify_e12_higgs_five_pairs import *

def calc(active,rm):
    alph=ALPHABET if active else [12]
    st=STAGE+(1,)
    def words(r):
        groups=defaultdict(list)
        for v in product(ALPHABET,ALPHABET,alph):
            if sum(st[x] for x in v)!=4-r or v[0]>v[1] or (rm and v[:2]==(10,11)):continue
            for J in combinations(range(6),r):
                wt=tuple(i-j for i,j in zip(weight(tuple(y for y in v if y!=12)),weight(J)))
                groups[wt].append((v,J))
        return groups
    A=words(1);B=words(2)
    low=md=0
    hist=Counter()
    for w in sorted(set(A)|set(B)):
        idx={x:i for i,x in enumerate(B[w])}
        mat=[]
        for v,J in A[w]:
            col=Counter()
            word=v if active else v[:2]
            for x in set((word,(word[1],word[0])+word[2:])):
                for (t,K),c in differential(x,J):
                    if max(K)>=6 or t[0]>t[1]:continue
                    out=t if active else t+(12,)
                    if rm and out[:2]==(10,11):
                        for i in range(0,6,2):col[idx[(i,i^1,out[2]),K]]-=c
                    else:col[idx[out,K]]+=c
            mat.append({i:c for i,c in col.items() if c})
        U,_=snf(mat)
        if any(n>1 for n,i,v in U):print(w,Counter(n for n,i,v in U))
        hist+=Counter(n for n,i,z in U)
        low+=len(A[w]);md+=len(B[w])
    print(active,rm,low,md,hist)

    assert hist=={1:645 if active else 70}
    assert (low,md)==((828,870) if active else (126,90))

from verify_e12_higgs_five_line import rk
def test(w,slot):
 A,B,D,V,Q=data(w)
 M=[sum((c%2)<<i for i,c in v.items()) for v in D+Q]
 P=[sum((c%2)<<i for i,c in v.items()) for v in V]
 print('start',len(B),rk(M),rk(M+P))
 rows=defaultdict(Counter)
 for i,x in enumerate(B):
    for w1,J in rotations(x,5):
       p,q,r,s,t=(j^1 for j in w1)
       pair=lambda p,q:tuple(sorted([p,q]))
       if t==10 and max(p,q,r,s)<10:
            rows['MN'][J,pair(p,q),pair(r,s)]^=1<<i
            rows['MN2'][J,pair(p,q),r,s]^=1<<i
            rows['MN3'][J,p,q,pair(r,s)]^=1<<i
            rows["cross"][J,p,pair(q,r),s]^=1<<i
       if p==11 and q==t==10 and max(r,s)<10:
            rows['F'][J,pair(r,s)]^=1<<i
       if p<10 and q==t==10 and 11 in (r,s):
            rows['WW'][J,p,pair(r,s)]^=1<<i
 for name in ['MN','F','WW','MN2','MN3']: M+=list(rows[name].values())
 ans,rank=solve(M+P,[0]*len(M)+[int(i==slot) for i in range(len(P))])
 print("slot, rank, nonzero orbits",slot+1,rank,ans.bit_count())
 assert all((v&ans).bit_count()%2 == int(i == len(M)+slot) for i,v in enumerate(M+P))
 # Cross term vanishes on any change B_jk -> B_jk + theta_h T_hjk
 # with T totally symmetric.
 changes=Counter()
 for (J,p,(q,r),s),v in rows['cross'].items():
    for i in J:
        changes[tuple(j for j in J if j!=i),p,tuple(sorted((q,r,i))),s]^=v
 assert all((v&ans).bit_count()%2==0 for v in changes.values())
 out=[]
 for i,x in enumerate(B):
    if ans>>i&1:
        for w1,J in rotations(x,5):
           out.append((tuple(j^1 for j in w1),sum(1<<j for j in J)+192))
 return out

from itertools import product,combinations_with_replacement as cr
from collections import Counter
from time import time
start=time()
def stamp(*a):
 print(round(time()-start,2),*a)
def mul(a,b):
 c=set()
 for i in a:
    k=i&255
    for j in b:
        if not k&j:
            s=i+j
            if s in c:c.remove(s)
            else:c.add(s)
 return c
def xs(L):
 d=set()
 for a in L:d^=a
 return d
def times(*z):
 a=z[0]
 for b in z[1:]:a=mul(a,b)
 return a
def x(ix):return {256<<(4*ix)}
l={64};m={128};th=[{1<<i} for i in range(6)]
F=x(66);G=x(67);Y=x(68);T=x(69)
def setup(n):
 a,b=[[x(n*33+6*j+i) for i in range(6)] for j in range(2)]
 Q={}
 for z,(i,j) in enumerate(cr(range(6),2)):
    Q[i,j]=x(n*33+12+z)
    if i<j:Q[j,i]=Q[i,j]^mul(a[i],b[j])^mul(a[j],b[i])
 return a,b,Q
def step(l,m,inputs,Y):
    a,b,Q=inputs
    S=xs(mul(th[i],a[i]) for i in range(6))
    T=xs(mul(th[i],b[i]) for i in range(6))
    A=mul(l,m);B=mul(l^S,m^T)
    X=[mul(m,a[i])^mul(l,b[i])^xs(mul(th[j],Q[i,j]) for j in range(6)) for i in range(6)]
    assert xs(mul(th[i],X[i]) for i in range(6))==A^B
    M={(i,j):(mul(X[i],X[j])^times(th[i^1],th[j^1],Y)) if i<j else set() for i,j in product(range(6),repeat=2)}
    for j in range(6):
        H=mul(A,X[j])^xs(mul(th[i],M[i,j]) for i in range(6))
        for h in H:
            if h>>j&1:
                M[j,j]^={h^(1<<j)}
            else:
                i=min(a for a in range(6) if (h|(1<<j))>>a&1)
                if i!=j:
                    M[i,j]^={h^(1<<i)}
                    M[j,i]^={h^(1<<i)}
    for j in range(6):
        assert xs(mul(th[i],M[i,j]) for i in range(6))==mul(A,X[j])
    return A,B,X,M,l^S,m^T
a,b,Q=setup(0)
c,d,R=setup(1)
A,B,X,M,l1,m1=step(l,m,(a,b,Q),Y)
B,C,Z,N,l2,m2=step(l1,m1,(c,d,R),T)
W=[X[i]^Z[i]^mul(th[i^1],F) for i in range(6)]
J=[mul(W[i],F)^mul(th[i^1],G) for i in range(6)]
def rg(l):
 d={}
 for i in l:d.setdefault(i&255,[]).append(i>>8)
 return d
def prod3(s,t,u):
 if not u:return set()
 d=set()
 for i in s:
    for j in t:
        for k in u:
            d^={i+j+k}
 return d
def targ(a,b,c,k):
 return xs(prod3(s,t,c.get(k^i^j,())) for i,s in a.items() if (i|k)==k for j,t in b.items() if not i&j and (j|k)==k)
XW={(p,q):rg(mul(W[p],X[q])) for p,q in product(range(6),repeat=2)}
ZW={(p,q):rg(mul(W[p],Z[q])) for p,q in product(range(6),repeat=2)}
JW={(p,q):rg(mul(W[p],J[q])) for p,q in product(range(6),repeat=2)}
A,B,C=map(rg,(A,B,C))
M={k:rg(v) for k,v in M.items()};N={k:rg(v) for k,v in N.items()}
def value(rows):
    out=set()
    for (p,q,r,s,t),k in rows:
        if t==10 and max(p,q,r,s)<10:
            out^=targ(M[p,q],N[r,s],C,k)
        if p<10 and max(q,r)<6 and s==10 and t<6:
            out^=targ(ZW[p,t],M[q,r],B,k)
        if p<10 and max(q,r,s)<6 and t==10:
            out^=targ(ZW[p,s],M[q,r],C,k)
        if p<10 and q==10 and max(r,s,t)<6:
            out^=targ(ZW[p,t],M[r,s],A,k)
        if p<10 and max(q,r,s)<6 and t==10:
            out^=targ(XW[p,q],N[r,s],C,k)
        if p==11 and q==t==10 and max(r,s)<6:
            out^={z+(1<<(4*66)) for z in (targ(A,M[r,s],B,k)^targ(B,N[r,s],C,k))}
        if p<6 and q==t==10 and r==11 and s<6:
            out^=targ(JW[p,s],A,C,k)
    return out
def index(x):
 return tuple(j for j in range(70) for i in range((x>>(4*j))&15))
def change(i,j):
 return Q[i,j]^R[i,j]^mul(c[i],b[j])^mul(d[i],a[j])^(F if i==j^1 else set())
labels=list(product(range(6),repeat=2))
H={k:change(*k) for k in labels}
labels.append((6,6));H[6,6]=Y^T^mul(F,F);Q[6,6]=Y;R[6,6]=T
def candidate(z):
 return {n>>8 for n in xs(times(*(L[k] for k in z)) for L in (H,Q,R))}

def w(k):
 return tuple(-x for x in weight(tuple(i for y in k for i in y if i<6)))
def primitive(m,out):
 piv={}
 sol=[]
 for term in [*cr(labels[:-1],4),*(z+((6,6),) for z in cr(labels[:-1],2)),((6,6),(6,6))]:
    if w(term)!=m:continue
    t=candidate(term);v=1<<len(sol);sol.append(term)
    while t:
        j=max(t)
        if j not in piv:
            piv[j]=t,v;break
        q,r=piv[j]
        t^=q;v^=r
 stamp("cols",len(sol),len(piv))
 t=set(out);v=0
 while t:
    j=max(t)
    if j not in piv:
        raise AssertionError(index(j))
    q,r=piv[j]
    t^=q;v^=r
 print("solution length",v.bit_count())
 assert out==xs(candidate(s) for i,s in enumerate(sol) if v>>i&1)

from verify_e12_higgs_five_six import OMEGA,active
from verify_e12_higgs_five_line import cells

def eight():
    A,B=(cells(i)[ZERO] for i in (3,4))
    U,_=snf(matrix(A,B))
    V=reps(U)
    a,b=([x for x in L if active(x,4)] for L in (A,B))
    idx={x:i for i,x in enumerate(b)}
    z=0
    for j,v in enumerate(V):
        if OMEGA>>j&1:
            for i,c in v.items():
                if c%2 and B[i] in idx:z^=1<<idx[B[i]]
    D=matrix(a,b,8)
    M=[sum((c%2)<<i for i,c in v.items()) for v in D]
    alph=(*range(8),10,11)
    for W in product(alph,repeat=3):
        if sum(STAGE[i] for i in W)!=2:continue
        for J in combinations(range(8),4):
            if weight(W)!=weight(J):continue
            col=0
            for i in alph:col^=1<<idx[min(rotations(((i,i^1)+W,J),5))]
            M.append(col)
    ranks=[(rk(M),rk(M+[z]))]
    assert len(b)==5724
    rows=defaultdict(Counter)
    for i,x in enumerate(b):
        for w1,J in rotations(x,5):
            p,q,r,s,t=(j^1 for j in w1)
            pair=lambda p,q:tuple(sorted([p,q]))
            if t==10 and max(p,q,r,s)<10:
                rows['MN'][J,pair(p,q),pair(r,s)]^=1<<i
                rows['MN2'][J,pair(p,q),r,s]^=1<<i
                rows['MN3'][J,p,q,pair(r,s)]^=1<<i
            if p==11 and q==t==10 and max(r,s)<10:
                rows['F'][J,pair(r,s)]^=1<<i
            if p<10 and q==t==10 and 11 in (r,s):
                rows['WW'][J,p,pair(r,s)]^=1<<i
    for name in ['MN','F','WW','MN2','MN3']:
        M+=list(rows[name].values())
        ranks.append((rk(M),rk(M+[z])))
    print("eight: ranks without and with Omega",ranks)
    assert ranks==[(4436,4437),(4916,4917),(4982,4983),
                   (5088,5089),(5538,5539),(5572,5572)]

if __name__ == "__main__":
    calc(True, True)
    calc(False, True)
    for wt in [ALPHA,ZERO,(2,2,0,0,0)]:
        for slot in range(4 if wt == ZERO else 1):
            out=value(test(wt,slot))
            stamp("output",wt,len(out))
            primitive(wt,out)
    eight()
