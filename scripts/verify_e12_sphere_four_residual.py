"""A nonzero degree-four obstruction from the semistable sphere.

All computations are mod two. No claims about the integral invariant
factors of cyclic five-tensors enter this certificate.
"""
from itertools import product, combinations, permutations
from collections import Counter
E,F=10,11
W=range(6)
V=(*W,E,F)
def st(i):
    return 2 if i==E else 0 if i==F else 1
def cells(n,t,r):
    for w in product(V, repeat=n):
        if sum(map(st,w))==t:
            for j in combinations(W,r):
                if all(sum(x==i for x in w+j)==sum(x==i+1 for x in w+j) for i in range(0,len(W),2)):yield w,j

def deriv(x):
    w,J=x
    for i in J:
        for k,c in enumerate(w):
            if c==E:d=i
            elif c==i^1:d=F
            else:continue
            yield (w[:k]+(d,)+w[k+1:],tuple(j for j in J if j!=i))

def delta(a,b):
    for i,j in combinations(W,2):
        for u,v,w in ((i,j,F),(j,F,i),(F,i,j)):
            if a==u^1 and b==v^1:yield w,(i,j)
def shrink(x,idx):
    w,J=x
    for u,I in delta(w[idx],w[idx+1]):
        if set(I)<=set(J):
            yield (w[:idx]+(u,)+w[idx+2:],tuple(j for j in J if j not in I))
def solve(cols,rhs):
    piv={}
    for i,c in enumerate(cols):
        y=1<<i
        while c:
            j=c.bit_length()-1
            if j not in piv:
                piv[j]=c,y;break
            c^=piv[j][0]
            y^=piv[j][1]
    y=0
    while rhs:
        j=rhs.bit_length()-1
        if j not in piv:return None
        rhs^=piv[j][0]
        y^=piv[j][1]
    return [i for i in range(len(cols)) if y>>i&1]
def par(x):return {k for k,v in Counter(x).items() if v%2}

def righte(x):
    w,J=x
    for i in range(3):
        if w[i]==w[i+1]^1:yield (i,w[:i]+w[i+2:],J)
def build():
    rhs=par(y for x in PHI for i in range(3) for y in shrink(x,i))
    a=list(cells(4,4,2))
    b=list(cells(4,5,3))
    c=[(i,w,J) for w,J in cells(2,3,3) for i in range(3)]
    k0=list(cells(3,3,1))
    cols=[]
    inds={x:i for i,x in enumerate(a)}
    def push(q):
        u=par(q)
        cols.append(sum(1<<inds.setdefault(x,len(inds)) for x in u))
    for x in b:push(deriv(x))
    for i,w,J in c:push([(i,y,Y) for y,Y in deriv((w,J))])
    for x in k0:push(deriv(x))
    for x in a:
        w,J=x
        push([x,(w[1:]+w[:1],J),*deriv(x),*righte(x),*(y for i in range(3) for y in shrink(x,i))])
    r=sum(1<<inds[y] for y in rhs)
    t=solve(cols,r)
    assert t is not None and sp.parity(cols[i] for i in t)==r
    lam=[a[i-len(b)-len(c)-len(k0)] for i in t if i>=len(b)+len(c)+len(k0)]
    eta=[b[i] for i in t if i<len(b)]
    kap=[c[i-len(b)] for i in t if len(b)<=i<len(b)+len(c)]
    print(len(lam),len(eta),len(kap))
    return lam,eta,kap,[k0[i-len(b)-len(c)] for i in t if len(b)+len(c)<=i<len(b)+len(c)+len(k0)]

import verify_e12_sphere_epsilon as sp
from verify_e12_sphere_epsilon import Lattice,Comparison,Model,tscale,nz,plus,bits,theta,P,times,arrow
from functools import lru_cache
sp.times.cache_clear()
sp.allowed=sum(1<<i for i in range(1024) if i.bit_count()<=4)
sp.no={i:sum(1<<j for j in range(1024) if not i&j) for i in range(1024) if i.bit_count()<=4}
def mask(J):return sum(1<<i for i in J)
def bit(y,J):return (y>>mask(J))&1
T=(*V,P)
def common(a,b):
    if P in (a,b):return []
    return ([(P,1)] if a==b^1 else [])+[(v,1<<mask(I)) for v,I in delta(a,b)]
def compute():
    S=Lattice()
    A=Model(S)
    C=Comparison(A)
    for side in range(2):
        ab=lambda v:(v,P) if side else (P,v)
        coeff=[A.project(A.mul(*[A.ii[i] for i in ab(v)])) for v in range(12)]
        assert all(not x or (i==E and j==F) for i,c in enumerate(coeff) for j,x in enumerate(c))
        u=[[0]*23 for v in range(12)]
        for J in bits(coeff[E][F]):
            k=next(bits(J))
            u[k][F]^=1<<(J^(1<<k))
        for v in range(12):
            z=A.mul(*[A.ii[i] for i in ab(v)])
            C.sol[ab(v)]=u[v]
            C.f[ab(v)]=plus(A.H(z),A.embed(u[v]))
    return S,A,C
def mixed(S,A,C):
    for m in range(12,22):
        for side in range(2):
            ab=lambda v:(v,m) if side else (m,v)
            eq=[A.project(A.mul(*[A.ii[i] for i in ab(v)])) for v in range(12)]
            # Fit g(V,m) in span W x theta for W-inputs, primitive e times theta for e.
            keys=[]
            variables=[]
            for a,c in product(range(12),range(22)):
                if st(a)+1-st(c)==1:
                    for i in range(10):variables.append((a,c,i))
                if st(a)+1-st(c)==2:
                    for i,j in combinations(range(10),2):keys.append((a,c,(1<<i)|(1<<j)))
            mat={x:i for i,x in enumerate(keys)}
            def cols():
                for a,c,i in variables:
                    v=0
                    for y,j in arrow(a,True):
                        if i!=j:v^=1<<mat[y,c,(1<<i)|(1<<j)]
                    for y,j in arrow(c,False):
                        if i!=j:v^=1<<mat[a,y,(1<<i)|(1<<j)]
                    yield v
            rhs=sum(1<<mat[a,c,J] for a,x in enumerate(eq) for c,z in enumerate(x) for J in bits(z))
            sol,=sp.filling(cols(),[rhs])
            for a in range(12):C.sol[ab(a)]=A.empty.copy()
            for i in bits(sol[0]):
                a,c,k=variables[i];C.sol[ab(a)][c]^=theta[k]
    for m,n in product(range(12,22),repeat=2):
        z=A.project(A.mul(A.ii[m],A.ii[n]))
        assert not any(v for j,v in enumerate(z) if j not in (F,P))
        y=C.sol[m,n]=A.empty.copy()
        for I in bits(z[F]):
            i,j=bits(I)
            y[i^1]^=theta[j]
    for a,b in product(range(23),repeat=2):
        if (a,b) not in C.sol:
            z=A.project(A.mul(A.ii[a],A.ii[b]))
            assert not any(z)
            C.sol[a,b]=A.empty.copy()
def targets(A,C):
    @lru_cache(None)
    def D(a,b,c):
        return plus(A.mul(A.ii[a],C.f[b,c]),A.mul(C.f[a,b],A.ii[c]))
    @lru_cache(None)
    def B(a,b,c):
        y=A.project(D(a,b,c))
        for w,t in common(a,b):y=[i^times(t,j) for i,j in zip(y,C.sol[w,c])]
        for w,t in common(b,c):y=[i^times(t,j) for i,j in zip(y,C.sol[a,w])]
        return y
    @lru_cache(None)
    def K(a,b,c):return A.H(D(a,b,c))
    def Y(a,b,c,d):
        y=A.project(plus(A.mul(A.ii[a],K(b,c,d)),A.mul(K(a,b,c),A.ii[d]),A.mul(C.f[a,b],C.f[c,d])))
        for j,z in enumerate(B(a,b,c)):
            if z:y=[x^times(z,k) for x,k in zip(y,C.sol[j,d])]
        for j,z in enumerate(B(b,c,d)):
            if z:y=[x^times(z,k) for x,k in zip(y,C.sol[a,j])]
        return y
    return B,Y
def value(B,Y):
    ans=[]
    ans+=[sum(bit(Y(*w[:4])[w[4]^1],J) for w,J in PHI)]
    ans+=[sum(bit(Y(*w)[P],J) for w,J in Lam)]
    ans+=[sum(bit(B(*w[:3])[w[3]^1],J) for w,J in Eta)]
    ans+=[sum(bit(B(*(w[:i]+(P,)+w[i:]))[P],J) for i,w,J in Kap)]
    ans+=[sum(bit(B(*w)[P],J) for w,J in K0)]
    print('Supports',ans,sum(ans)%2)
    return ans

from collections import defaultdict
def lift(m):return tuple(bits(m))
def restriction(h,k,J):
    for L in bits(h):
        j=mask(J)
        if L&j==L:yield (*k,lift(L^j))
def functional(B):
    for a,b,c,d,J in THREE:
        for u,z in common(a,b):yield from restriction(z,(u,c,d),J)
        for u,z in common(b,c):yield from restriction(z,(a,u,d),J)
        for u in V:
            for v,z in common(u,c):
                if d==v:yield from restriction(z,(a,b,u),J)
            for v,z in common(a,u):
                if d==v:yield from restriction(z,(b,c,u),J)
    for a,b,c,d,e,J in FOUR:
        for i,z in enumerate(B(a,b,c)):yield from restriction(z,(i,d,e),J)
        for i,z in enumerate(B(b,c,d)):yield from restriction(z,(a,i,e),J)
def group(a,b,c):
    return tuple(x if x not in V else -1 for x in (a,b,c))
def stage(x):
    return 2 if x==P else st(x)
def vectors(g,r):
    for a,b,c in product(*(V if t==-1 else (t,) for t in g)):
        if stage(a)+stage(b)-stage(c)!=r:continue
        for J in combinations(W,r):yield a,b,c,J
@lru_cache(None)
def local(g):
    r=1+2*(g.count(P)-2*int(g[-1]==P))
    variables=list(vectors(g,r))
    idx={x:i for i,x in enumerate(vectors(g,r+1))}
    def differential(v):
        a,b,c,J=v
        y=0
        for k,x in enumerate((a,b,c)):
            if x not in V: continue
            for u,j in arrow(x,k!=2):
                if j not in W or j in J:continue
                w=v[:k]+(u,)+v[k+1:3]+(tuple(sorted(J+(j,))),)
                y^=1<<idx[w]
        return y
    piv={}
    ker=[]
    for i,x in enumerate(variables):
        u=1<<i
        y=differential(x)
        while y:
            j=y.bit_length()-1
            if j not in piv:
                piv[j]=y,u
                break
            y^=piv[j][0];u^=piv[j][1]
        if not y:ker.append(u)
    return variables,ker
def test(B):
    val=par(functional(B))
    gs=set(group(*w[:3]) for w in val)
    print('Linear support, blocks',len(val),len(gs))
    assert all(x in local(group(*x[:3]))[0] for x in val)
    for g in sorted(gs):
        vs,ker=local(g)
        value=sum(1<<i for i,x in enumerate(vs) if x in val)
        z=sum((value&u).bit_count()%2 for u in ker)
        if g not in ((-1,-1,-1),(-1,P,P),(P,-1,P)): assert not z

def qf(ext):
    gs=[(-1,-1,x) for x in ((6,7) if ext else (-1,))]
    basis={}
    offset=0
    for g in gs:
        vs,ker=local(g)
        for i,v in enumerate(vs):
            basis[v]=sum(1<<(offset+j) for j,c in enumerate(ker) if c>>i&1)
        offset+=len(ker)
    Q=[0]*offset
    for a,b,c,d,e,J in FOUR:
        for v in ((6,7) if ext else V):
            for u in ((6,7) if ext else V):
                for w,t in common(u,v):
                    if w!=e:continue
                    for j in J:
                        for k in J:
                            if j==k or times(t,times(theta[j],theta[k]))!=1<<mask(J):continue
                            x=basis.get((a,b,u,(j,)),0);y=basis.get((c,d,v,(k,)),0)
                            for i in bits(x):Q[i]^=y
    d=sum((q>>i&1)<<i for i,q in enumerate(Q))
    p=[q^sum((v>>i&1)<<j for j,v in enumerate(Q)) for i,q in enumerate(Q)]
    print(ext,'dim',offset,d.bit_count(),'cross',sum(t.bit_count() for t in p))
    if ext: assert not d and not any(p)
    return Q,p

def linspace(rows):
    piv={}
    for z in rows:
        while z>>1:
            j=z.bit_length()-1
            if j not in piv:
                piv[j]=z
                break
            z^=piv[j]
        assert z!=1
    return piv
def kercheck(B):
    val=par(functional(B))
    gs=[(-1,-1,-1),(-1,P,P),(P,-1,P)]
    basis={};n=0
    for g in gs:
        vs,ker=local(g)
        for i,v in enumerate(vs):
            basis[v]=sum(1<<(n+j) for j,c in enumerate(ker) if c>>i&1)
        n+=len(ker)
    def h(a,b,c,j):return basis.get((a,b,c,(j,)),0)
    var={w:1<<(i+n) for i,w in enumerate(w for w in product(V,repeat=3) if sum(map(st,w))==2)}
    def rows():
        for w in product(V,repeat=3):
            if sum(map(st,w))!=3:continue
            a,b,c=w
            v=B(a,b,c)[P]
            for j in W:
                y=h(a,b,c^1,j)^h(b,c,a^1,j)
                if a==b^1:y^=h(P,c,P,j)
                if b==c^1:y^=h(a,P,P,j)
                for u,J in deriv((w,(j,))):y^=var[u]
                yield (y<<1)|bit(v,(j,))
    piv=linspace(rows())
    def expr(t):
        if t not in piv:return 1<<t
        x=piv[t]^(1<<t)
        return sp.parity(expr(i) if i else 1 for i in bits(x))
    X=[expr(t+1) for t in range(n)]
    Q,p=qf(False)
    d=sp.parity(1<<j for x in val for j in bits(basis.get(x,0)))
    mat=defaultdict(int)
    for i in bits(d):mat[0]^=X[i]
    for i,r in enumerate(Q):
        for a in bits(X[i]):
            for j in bits(r):mat[a]^=X[j]
    vecs=par(tuple(sorted((i,j))) for i,x in mat.items() for j in bits(x))
    assert len(piv)==171 and not (vecs-{(0,0)})
    return int((0,0) in vecs)


def all_binary(S,A,C):
    for a,b in product(range(23),repeat=2):
        if max(a,b)<12:continue
        rhs=A.project(A.mul(A.ii[a],A.ii[b]))
        if a<22 and b<22:rhs[P]^=int(S.gram[a-2,b-2])%2 if min(a,b)>=12 else 0
        for x,i in arrow(a,False):
            rhs=[s^times(theta[i],u) for s,u in zip(rhs,C.sol[x,b])]
        for x,i in arrow(b,False):
            rhs=[s^times(theta[i],u) for s,u in zip(rhs,C.sol[a,x])]
        for z,t in enumerate(C.sol[a,b]):
            for x,i in arrow(z,False):rhs[x]^=times(theta[i],t)
        assert not any(rhs),(a,b,rhs)


def dual(a,b,c,d):
    global PHI,Lam,Eta,Kap,K0,THREE,FOUR
    PHI=[(w,(a,b,c,d)) for x in ((a,b,c,d,E),(a,b,F,E,E),(c,d,F,E,E)) for w in sorted(set(permutations(x)))]
    assert len(PHI)==240
    assert not par(t for x in PHI for t in deriv(x))
    for j in range(4):
        assert not par((w[:j]+w[j+2:],J) for w,J in PHI if w[j]==w[j+1]^1)
    Lam,Eta,Kap,K0=build()
    THREE= [(a,b,c,d^1,J) for (a,b,c,d),J in Eta]+[(*w,P,J) for w,J in K0]+[(*(w[:i]+(P,)+w[i:]),P,J) for i,w,J in Kap]
    FOUR=[(a,b,c,d,e^1,J) for (a,b,c,d,e),J in PHI]+[(*w,P,J) for w,J in Lam]
    print("dual lengths",len(Lam),len(Eta),len(Kap),len(K0))

if __name__=='__main__':
    S,A,C=compute()
    A.check()
    mixed(S,A,C)
    all_binary(S,A,C)
    B,Y=targets(A,C)
    for name,expected in [('0123',[80,40,101,0,4]),('0145',[81,49,156,0,4]),
                          ('2345',[81,19,160,0,0])]:
        dual(*map(int,name))
        ans=value(B,Y)
        assert ans==expected
        qf(True)
        for i,b in enumerate((lambda a,b,c:[0]*23,B)):
            test(b)
            const=kercheck(b)
            print('constant',const)
            assert const==(int(name!='0123') if i else 0)
        assert (sum(ans)+const)%2==1
