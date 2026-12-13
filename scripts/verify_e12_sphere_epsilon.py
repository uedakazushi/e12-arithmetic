"""The mod-two HPL calculation over the 24-vertex integral model."""
from verify_e12_sphere_lattice import Lattice, vec
from sympy import Matrix, eye
from itertools import combinations, product
from functools import lru_cache

# Exterior coefficients: bit j (j a subset of {0,...,9}) represents theta_j.
# Local two-dimensional exterior coordinates are stored as (1,u,v,uv).
E,F=10,11
P=22
theta=[1<<(1<<i) for i in range(10)]
allowed=sum(1<<i for i in range(1024) if i.bit_count()<=3)
no={i:sum(1<<j for j in range(1024) if not i&j) for i in range(1024) if i.bit_count()<=3}

@lru_cache(maxsize=131072)
def times(x,y):
    if not x or not y:return 0
    if x==1:return y
    if y==1:return x
    if x.bit_count()>y.bit_count():x,y=y,x
    z=0
    while x:
        m=x&-x
        i=m.bit_length()-1
        z^=(y&no[i])<<i
        x^=m
    return z&allowed

def wedge(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (times(a,e),times(a,f)^times(b,e),times(a,g)^times(c,e),
            times(a,h)^times(b,g)^times(c,f)^times(d,e))

def restriction(x,j):
    # matrix rows = images of u and v, in target coordinates.
    a,b,c,d=x
    return (a, (b if j[0] else 0)^(c if j[2] else 0),
            (b if j[1] else 0)^(c if j[3] else 0),d)

def perturb(x,uv):
    _,b,c,d=x
    u,v,uv=uv
    return (times(b,u)^times(c,v)^times(d,uv), times(d,v), times(d,u),0)

def tsum(*xs):
    return tuple(parity(col) for col in zip(*xs))

def parity(xs):
    s=0
    for x in xs:s^=x
    return s

def plus(*xs):
    return [tsum(*row) for row in zip(*xs)]

def tscale(a,xs):
    return [tuple(times(a,y) for y in x) for x in xs]

def nz(x):
    return any(any(row) for row in x)

def col(j):
    return tuple(int(t)%2 for r in j for t in r)

def matrix(m):
    lists=[[] for i in range(m.rows)]
    for (i,j),v in m.todok().items():
        if v%2:lists[i].append(j)
    return lists

def app(m,x):
    return [parity(x[i] for i in inds) for inds in m]

class Model:
    def __init__(self,S):
        self.S=S
        self.cells=list(S.vertices)+list(S.edges)+list(S.triangles)
        self.dim=[24,66,44]
        self.start=[0,24,90]
        self.end=[24,90,134]
        self.zero=[(0,0,0,0)]*134
        self.empty=[0]*23
        self.U=Matrix.diag(S.mod2,eye(10))
        self.inc=matrix(S.inc*self.U)
        self.proj=matrix(self.U.inv_mod(2)*S.proj)
        self.trace=matrix(S.trace)[0]
        self.point=S.p0
        self.f0=[int(v)%2 for v in S.lines[2]]
        self.hmat=[(matrix(S.lines[b]),matrix(S.H[b])) for b in (0,1)]
        self.D=[(matrix([S.t0,S.t1][b]),matrix([S.d0,S.d1][b])) for b in (0,1)]
        self.pieces=[]
        self.incr=[]
        for n in range(3):
            for t in range(self.start[n],self.end[n]):
                z=self.cells[t]
                simplex=(z,) if n==0 else z if n==1 else S.faces[z]
                def rest(sub):
                    k=len(sub)-1
                    if k==n:return t,(1,0,0,1)
                    if k==0:
                        a=sub[0]
                        basis=S.ve[a,z] if n==1 else S.vf[a,z]
                        return S.order[a],col((basis,(0,0)))
                    return 24+S.order[sub],col(S.ef[sub,z])
                for k in range(n+1):
                    x,rx=rest(simplex[:k+1])
                    y,ry=rest(simplex[k:])
                    if k:
                        e=(simplex[0],simplex[k])
                        u0=24+S.order[e]
                        r=(1,0,0,1) if n==1 else col(S.ef[e,z])
                        left=restriction((0,*[parity(theta[j] for j in self.inc[2*(u0-24)+i] if j<10)
                                              for i in (0,1)],0),r)
                        u,v=left[2],left[1]
                        uv=(u,v,times(u,v))
                        if k==1:self.incr.append((t,y,ry,uv))
                    else:uv=None
                    self.pieces.append((t,x,rx,y,ry,uv))
        self.ii=[self.lift(i) for i in range(23)]

    def mul(self,a,b):
        z=self.zero.copy()
        for t,x,rx,y,ry,uv in self.pieces:
            if not any(a[x]) or not any(b[y]):continue
            w=restriction(b[y],ry)
            if uv:w=tsum(w,perturb(w,uv))
            z[t]=tsum(z[t],wedge(restriction(a[x],rx),w))
        return z
    def delta(self,c):
        z=self.zero.copy()
        for t,y,r,uv in self.incr:
            if any(c[y]):z[t]=perturb(restriction(c[y],r),uv)
        return z
    def differential(self,c,forward):
        mats=self.D if forward else self.hmat
        z=self.zero.copy()
        for n,(s,m) in enumerate(mats):
            a=n+int(not forward)
            b=n+int(forward)
            x=c[self.start[a]:self.end[a]]
            if not nz(x):continue
            p=[u[i] for u in x for i in ((1,) if a==0 else (1,2))]
            q=app(m,p)
            if not b:q=[i for t in q for i in (t,0)]
            r=zip(app(s,[u[0] for u in x]),q[::2],q[1::2],app(s,[u[3] for u in x]))
            z[self.start[b]:self.end[b]]=list(r)
        return z
    def d(self,c):
        return plus(self.differential(c,True),self.delta(c))
    def h(self,c):
        return self.differential(c,False)
    def H(self,c):
        a=self.h(c)
        b=self.h(self.delta(a))
        return plus(a,b,self.h(self.delta(b)))
    def lift(self,i):
        u=self.zero.copy()
        if i==E:
            for j in range(24):u[j]=(0,0,0,1)
        elif i in (P,F):
            for j,x in enumerate(self.f0):u[90+j]=(x,0,0,0) if i==F else (0,0,0,x)
        else:
            j=i if i<10 else i-2
            for k in range(66):
                u[24+k]=(0,int(j in self.inc[2*k]),int(j in self.inc[2*k+1]),0)
        a=self.h(self.delta(u))
        return plus(u,a,self.h(self.delta(a)))
    def project(self,c):
        z=plus(c,self.delta(self.H(c)))
        assert not z[self.point][0]
        x=[u[i] for u in z[24:90] for i in (1,2)]
        mid=app(self.proj,x)
        return mid[:10]+[z[self.point][3],parity(z[90+j][0] for j in self.trace)]+mid[10:]+[
                         parity(z[90+j][3] for j in self.trace)]
    def embed(self,c):
        return plus(self.zero,*(tscale(k,self.ii[i]) for i,k in enumerate(c) if k))
    def check(self):
        for i in range(23):
            y=self.empty.copy()
            if i==E:
                y[:10]=theta
            elif i<10:y[F]=theta[i^1]
            assert self.d(self.ii[i])==self.embed(y),i
            assert not nz(self.H(self.ii[i]))
            y=self.empty.copy()
            y[i]=1
            assert self.project(self.ii[i])==y
        print('Higgs differential and projection checked')


def filling(cols,values):
    piv={}
    for i,col in enumerate(cols):
        m=1<<i
        while col:
            j=col.bit_length()-1
            if j not in piv:
                piv[j]=(col,m)
                break
            u,v=piv[j]
            col^=u
            m^=v
    for x in values:
        m=0
        while x:
            j=x.bit_length()-1
            assert j in piv, ('no solution',j)
            u,v=piv[j]
            x^=u
            m^=v
        yield m,len(piv)

def bits(x):
    while x:
        y=x&-x
        yield y.bit_length()-1
        x^=y

def arrow(c,input):
    if input:
        if c==F:
            for j in range(10):yield j^1,j
        elif c<10:yield E,c
    else:
        if c==E:
            for j in range(10):yield j,j
        elif c<10:yield F,c^1

def solve(values):
    out={(a,b):[0]*23 for a,b in product(range(12),repeat=2)}
    for primitive in (True,False):
        st=[1]*10+[2,0,1]
        def labels(r):
            for a,b,c in product(range(12),range(12),range(12) if primitive else (12,)):
                if st[a]+st[b]-st[c]==r:
                    for J in combinations(range(10),r):
                        yield (a,b,c),sum(1<<i for i in J)
        index={x:i for i,x in enumerate(labels(2))}
        def cols():
            for w,m in labels(1):
                y=0
                for j,c in enumerate(w):
                    for v,k in arrow(c,j!=2):
                        if (1<<k)&m:continue
                        i=index[w[:j]+(v,)+w[j+1:],m|(1<<k)]
                        y^=1<<i
                yield y
        def rhs(offset):
            y=0
            for (a,b),t in values.items():
                for c in (range(12) if primitive else (12,)):
                    for l in bits(t[c+offset]):
                        y^=1<<index[(a,b,c),l]
            return y
        variables=list(labels(1))
        ans=filling(cols(),[rhs(i) for i in (range(1) if primitive else range(10))])
        for i,(x,r) in enumerate(ans):
            for j in bits(x):
                (a,b,c),m=variables[j]
                out[a,b][c+i]^=1<<m
        print('Binary equation',len(index),len(variables),r)
    return out

class Comparison:
    def __init__(self,A):
        self.A=A
        self.prod={}
        self.m={}
        diff={}
        for a,b in product(range(12),repeat=2):
            t=A.empty.copy()
            if a^1==b:t[P]=1
            for i,j in combinations(range(10),2):
                for u,v,w in ((i,j,F),(j,F,i),(F,i,j)):
                    if u^1==a and v^1==b:t[w]=times(theta[i],theta[j])
            self.m[a,b]=t
            z=self.prod[a,b]=A.mul(A.ii[a],A.ii[b])
            diff[a,b]=[c^d for c,d in zip(A.project(z),t)]
            assert not diff[a,b][P]
        sol=solve(diff)
        self.sol=sol
        self.f={ab:plus(A.H(p),A.embed(sol[ab])) for ab,p in self.prod.items()}
        for a,b in self.f:
            r=plus(A.d(self.f[a,b]),self.prod[a,b],A.embed(self.m[a,b]))
            for v,j in arrow(a,False):r=plus(r,tscale(theta[j],self.f[v,b]))
            for v,j in arrow(b,False):r=plus(r,tscale(theta[j],self.f[a,v]))
            assert not nz(r),(a,b)
        print('144 identities on cochains checked')

def evaluate(C):
    from verify_e12_higgs_four_eight import LAM,ETA,PAIRS
    A=C.A
    @lru_cache(None)
    def triple(a,b,c):
        return plus(A.mul(A.ii[a],C.f[b,c]),A.mul(C.f[a,b],A.ii[c]))
    def pick(x,J):
        return (x>>sum(1<<j for j in J))&1
    t=[]
    for (a,b,c,d),J in ETA:
        z=triple(a,b,c)
        t.append(pick(A.project(z)[d^1],J))
    v=[]
    for a,b,c,d in LAM:
        z=plus(A.mul(A.ii[a],A.H(triple(b,c,d))),
               A.mul(A.H(triple(a,b,c)),A.ii[d]),
               A.mul(C.f[a,b],C.f[c,d]))
        v.append(pick(A.project(z)[P],(4,5)))
    def T(a,b,c):return A.project(triple(a,b,c))[P]
    k=[]
    for a,b,c,d in LAM:
        x,y=PAIRS[d]
        k.append(pick(times(T(a,b,c),T(x,y,d)^T(y,d,x)^T(d,x,y)),(4,5)))
    labels=[''.join(map(str,row)) for row in (t,v,k)]
    print('eta, lambda, correction',*labels,'epsilon',sum(k+t+v)%2)
    assert (sum(k+t+v)%2)==0
    return labels

def run(S):
    A=Model(S)
    A.check()
    # Top normalization from the product of two adjacent markings:
    # the only allowed discrepancy is an exterior 2-form times f.
    w=A.project(A.mul(A.ii[12],A.ii[13]))
    assert w[P]==1 and all(not c for j,c in enumerate(w) if j not in (P,F))
    assert all(j.bit_count()==2 for j in bits(w[F]))
    C=Comparison(A)
    return evaluate(C)

if __name__=='__main__':
    S=Lattice()
    labels=run(S)
    assert labels==['1011111011110000001100000111','00000100','00000000']
    # Take each of the nine allowed augmentations without changing basis.
    pt=S.p0
    for v in sorted(S.cross.values()):
        S.p0=S.order[v]
        if S.p0!=pt:
            S.lines=S.constant(S.p0)
            assert run(S)==labels
    S.p0=pt
    S.lines=S.constant(pt)
    S.mod2=S.mod2[:,[2,3,4,5,6,7,8,9,0,1]]
    labels=run(S)
    assert labels==['0101010101000000001111001000','00011101','00000000']
