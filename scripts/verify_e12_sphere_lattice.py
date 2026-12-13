"""An integral, augmented 24-vertex model for the E12 limiting log complex."""
from collections import defaultdict, Counter
from itertools import combinations
from math import gcd
from verify_e12_higgs_four_sphere import (
    star, refine, edges, ridge, N, rays, lin, basis, mult, inv, sort, dot, det, I)

def vec(m,v):
    return tuple(dot(row,v) for row in m)

def scale(a,x):
    return tuple(a*v for v in x)

def det2(u,v):
    return u[0]*v[1]-u[1]*v[0]

def points(v,w,d):
    return [tuple((a*(d-i)+b*i)//d for a,b in zip(v,w)) for i in range(d+1)]

def sphere():
    charts=refine(star())
    vert=sorted(set(x for p in charts for x in p))
    vs={p:i for i,p in enumerate(vert)}
    labels=[rays[0]]
    for u,d in zip(rays[1:],(7,3,2)):
        labels+=points(rays[0],u,d)[1:-1]
    faceid={f:i for i,f in enumerate(charts)}
    faces={k:tuple(vs[v] for v in p) for p,k in faceid.items()}
    orient={}
    sign={}
    for p,k in faceid.items():
        sign[k]=1 if det(*p)>0 else -1
        orient[k]=det(*charts[p])
    mats={}
    bad=set()
    marks=defaultdict(list)
    cross={}
    for e,(p,q) in edges(charts).items():
        f,g=charts[p],charts[q]
        if f==g:
            tr=I
        else:
            v,w=sort(set(f)&set(g))
            a,b,r=ridge(f,g,(v,w))
            pts=[lin((N-j,v),(j,w)) for j in range(N+1)]
            i=pts.index(e[0])
            bad.update(vs[x] for x in pts[1:r+1])
            b0=basis(f,(v,w))
            tr=mult(mult(b0,((1,b+min(i,r)),(0,-1))),inv(basis(g,(v,w))))
            if r==1:
                side=v if i==0 else w
                if side in labels:
                    marks[tuple(vs[j] for j in e)].append(
                        (labels.index(side),faceid[p],vec(b0,(1,0))))
                if v in labels and w in labels:
                    cross[sort((labels.index(v),labels.index(w)))]=vs[pts[1]]
        l,h=faceid[p],faceid[q]
        mats[l,h]=tr
        mats[h,l]=inv(tr)
        assert orient[l]*det2(*tr)==orient[h]
    assert len(cross)==9
    return faces,sign,orient,mats,bad,marks,cross

def adj(faces):
    a=defaultdict(set)
    link=defaultdict(set)
    for f,p in faces.items():
        for x,y in combinations(p,2):
            a[x,y].add(f)
            link[x].add(y)
            link[y].add(x)
    return a,link

def parity(t):
    return (-1)**sum(a>b for i,a in enumerate(t) for b in t[i+1:])

def compress(data):
    # Contract b to a, b nonsingular, under the ordinary link condition.
    faces,sign,ori,mats,bad,marks,cross=data
    by,link=adj(faces)
    steps=[]
    while len(link)>len(bad):
        found=False
        for b in sorted(set(link)-bad,key=lambda x:(len(link[x]),x)):
            for a in sorted(link[b],key=lambda x:(len(link[x]),x)):
                common=link[a]&link[b]
                if len(common)==2:
                    found=True
                    break
            if found:
                break
        if not found:
            break
        steps.append((a,b))
        old=set().union(*(by[sort((b,z))] for z in link[b]))
        drop=by[sort((a,b))].copy()
        assert len(drop)==2
        for c in sorted(common):
            d,=drop&by[sort((b,c))]
            f,=by[sort((a,c))]-drop
            g,=by[sort((b,c))]-drop
            mats[f,g]=mult(mats[f,d],mats[d,g])
            mats[g,f]=inv(mats[f,g])
            moved=[]
            for x in (a,b):
                for l,h,w in marks.pop(sort((x,c)),[]):
                    v=w if h==f else vec(mats[f,h],w)
                    moved.append((l,f,scale(1 if (x<c)==(a<c) else -1,v)))
            marks[sort((a,c))]=moved
        marks.pop(sort((a,b)),None)
        for c in link[b]-common-{a}:
            marks[sort((a,c))]=[(l,h,scale(1 if (b<c)==(a<c) else -1,w))
                                 for l,h,w in marks.pop(sort((b,c)),[])]
        for c in link[b]:
            link[c].remove(b)
        link[a].update(link[b]-{a})
        for c in link[b]-{a}:
            link[c].add(a)
        del link[b]
        for f in old:
            p=faces.pop(f)
            for e in combinations(p,2):
                by[e].remove(f)
            if f not in drop:
                q=tuple(a if i==b else i for i in p)
                sign[f]*=parity(q)
                faces[f]=sort(q)
                for e in combinations(faces[f],2):
                    by[e].add(f)
    print('Elementary contractions',len(steps),'faces',len(faces),'edges',len(adj(faces)[0]))
    assert len(link)==24 and len(steps)==1322
    assert adj(faces)[1]==link
    return steps
from sympy import Matrix, eye, zeros

def invariant(rows):
    for x,y in rows:
        if x or y:
            d=gcd(x,y)
            ans=(y//d,-x//d)
            assert all(dot(t,ans)==0 for t in rows)
            return ans
    raise ValueError('trivial link')

class Sphere:
    def __init__(self):
        data=sphere()
        self.steps=compress(data)
        faces,sign,ori,mats,bad,marks,cross=data
        by,link=adj(faces)
        self.vertices=vv=sorted(link)
        self.edges=ee=sorted(by)
        self.triangles=ff=sorted(faces)
        self.faces=faces
        self.cross=cross
        self.sign=sign
        self.ori=ori
        self.order={v:i for i,v in enumerate(vv)}
        self.order.update({e:i for i,e in enumerate(ee)})
        self.fnr={f:i for i,f in enumerate(ff)}
        self.mats=mats
        self.by=by
        self.ve={}
        self.ef={}
        self.vf={}
        marks0=zeros(10,2*len(ee))
        d0=zeros(2*len(ee),len(vv))
        d1=zeros(2*len(ff),2*len(ee))
        t0=zeros(len(ee),len(vv))
        t1=zeros(len(ff),len(ee))
        for i,v in enumerate(vv):
            incident=[f for f in ff if v in faces[f]]
            f0=min(incident)
            t={f0:I}
            rows=[]
            while True:
                before=len(t)
                for z in sorted(link[v]):
                    f,g=sorted(by[sort((v,z))])
                    for h,k in ((f,g),(g,f)):
                        if h in t:
                            m=mult(t[h],mats[h,k])
                            if k not in t:t[k]=m
                            for j in range(2):
                                rows.append(tuple(m[r][j]-t[k][r][j] for r in range(2)))
                if before==len(t):break
            fixed=invariant(rows)
            assert set(t)==set(incident)
            for f,m in t.items():self.vf[v,f]=vec(zip(*m),fixed)
        for j,e in enumerate(ee):
            f,g=sorted(by[e])
            for i,x in enumerate(e):
                c=(-1)**(i+1)
                where=self.order[x]
                t0[j,where]=c
                v=self.ve[x,e]=self.vf[x,f]
                d0[2*j:2*j+2,where]=Matrix(scale(c,v))
            for h in (f,g):
                m=I if h==f else mats[f,g]
                self.ef[e,h]=m
                k=self.fnr[h]
                c=(-1)**next(i for i,x in enumerate(faces[h]) if x not in e)
                t1[k,j]=c
                d1[2*k:2*k+2,2*j:2*j+2]=c*Matrix(m).T
            for l,h,w in marks.get(e,[]):
                v=w if h==f else vec(mats[f,h],w)
                for i,x in enumerate(v):marks0[l,2*j+i]+=x
        assert d1*d0==zeros(d1.rows,d0.cols)
        assert marks0*d0==zeros(10,d0.cols)
        assert t1*t0==zeros(t1.rows,t0.cols)
        self.d0,self.d1,self.t0,self.t1=d0,d1,t0,t1
        self.marks=marks0
        self.trace=Matrix([[sign[f] for f in ff]])
        assert self.trace*t1==zeros(1,len(ee))
        self.pair=zeros(d0.rows)
        for f in ff:
            i,j,k=faces[f]
            u,v=self.order[i,j],self.order[j,k]
            self.pair[2*u:2*u+2,2*v:2*v+2]=(
                sign[f]*ori[f]*Matrix(self.ef[(i,j),f])*
                Matrix([[0,1],[-1,0]])*Matrix(self.ef[(j,k),f]).T)

def pivots(M):
    a={(i,j):int(c) for (i,j),c in M.todok().items()}
    cols=[]
    rows=[]
    while a:
        rr=Counter(i for i,j in a)
        cc=Counter(j for i,j in a)
        keys=[(rr[i]*cc[j],i,j) for (i,j),v in a.items() if abs(v)==1]
        if not keys:
            print('No pivots',len(cols),len(a),max(map(abs,a.values())))
            break
        _,i,j=min(keys)
        z=a[i,j]
        col={h:c for (h,k),c in a.items() if k==j and h!=i}
        row={k:c for (h,k),c in a.items() if h==i and k!=j}
        a={(h,k):c for (h,k),c in a.items() if h!=i and k!=j}
        for h,b in col.items():
            for k,c in row.items():
                a[h,k]=a.get((h,k),0)-b*c*z
                if not a[h,k]:del a[h,k]
        cols.append(j);rows.append(i)
    return rows,cols

def partial(M):
    r,c=pivots(M)
    sub=M.extract(r,c)
    B=eye(M.cols)[:,c]*sub.inv()*eye(M.rows)[r,:]
    assert M*B*M==M
    return B,r,c

def contract(d0,d1):
    h0,r0,c0=partial(d0)
    free=[i for i in range(d0.rows) if i not in r0]
    h1,r1,c1=partial(d1[:,free])
    h1=eye(d0.rows)[:,free]*h1
    mid=[x for j,x in enumerate(free) if j not in c1]
    p=eye(d0.rows)-d0*h0-h1*d1
    x=p[:,mid]
    y=p[mid,:]
    assert x*y==p and y*x==eye(len(mid))
    assert h0*h1==zeros(d0.cols,d1.rows)
    return x,y,h0,h1


# Integer certificate for W, in the coordinates of the contraction.
W0=Matrix([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[-2, -2, -3, 0, 1, 4, -1, 1, -2, 3],
[-3, -3, -4, 0, 1, 5, -1, 1, -2, 4],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[1, 1, 0, -2, 3, 2, 0, 3, -3, -3],
[2, 2, 0, -5, 7, 5, 0, 7, -7, -7],
[0, 0, -4, 0, 1, 2, 5, 4, -5, 4],
[2, 2, 1, 0, 1, 0, -1, 0, -1, -2],
[1, 1, 0, 1, -2, 2, 0, 1, 0, -3],
[-1, -1, -1, 1, -2, 2, 0, 0, 1, -1],
[0, -1, -1, 0, 0, 1, 0, -1, 1, 0],
[0, 1, 1, 0, 0, -1, 0, 0, 0, -1],
[0, 0, 0, 1, -1, -1, 0, -1, 1, 1],
[-1, 0, -1, 1, -1, 0, 0, -1, 1, 2],
[0, -1, -2, 1, 0, 1, 1, 1, -2, 3],
[2, 2, -1, 0, 3, 1, 0, -1, 2, -3],
[0, 0, 0, 0, 0, 0, 0, 1, -1, 0]]
)

def hyperbolic(Q):
    candidates=[]
    for j in sorted(range(1,1<<10),key=lambda j:(j.bit_count(),j)):
        c=Matrix([(j>>i)&1 for i in range(10)])
        if not (c.T*Q*c)[0]%4:candidates.append(c)
    cols=[]
    while candidates:
        v=candidates[0]
        w=next(y for y in candidates if (v.T*Q*y)[0]%2)
        cols.extend((v,w))
        candidates=[x for x in candidates if not (x.T*Q*v)[0]%2 and not (x.T*Q*w)[0]%2]
    U=Matrix.hstack(*cols)
    assert U.cols==10
    return U

def paired_gram(n,edges):
    M=-2*eye(n)
    for a,b in edges:M[a,b]=M[b,a]=1
    return M

class Lattice(Sphere):
    def __init__(self):
        super().__init__()
        X,Y,A,B=contract(self.d0,self.d1)
        assert A*self.d0==eye(24) and self.d1*B==eye(88)
        assert X.cols==20
        Q=X.T*self.pair*X
        R=self.marks*X
        assert Q.det()==1 and Q==Q.T and all(not x%2 for x in Q.diagonal())
        M=Q.inv()*R.T
        assert M.T*Q*M==paired_gram(10,self.cross)
        assert R*W0==zeros(10)
        G=W0.T*Q*W0
        assert G==Matrix.diag(Matrix([[0,1],[1,0]]),
                              paired_gram(8,[(0,1),(1,2),(2,6),(6,5),(0,3),(3,7),(0,4)]))
        T=W0.row_join(M)
        assert abs(T.det())==1
        self.inc=X*T
        self.proj=T.inv()*Y
        self.H=A,B
        self.gram=T.T*Q*T
        self.W=self.inc[:,:10]
        assert self.proj*self.inc==eye(20)
        assert self.d0*A+B*self.d1+self.inc*self.proj==eye(132)
        assert self.inc.T*self.pair*self.inc==self.gram
        print('Gram determinants',Q.det(),self.gram[10:,10:].det(),G.det())
        print('W and M maximum',max(map(abs,self.W)),max(map(abs,self.inc[:,10:])))
        self.mod2=hyperbolic(G)
        gram=self.mod2.T*G*self.mod2
        assert all(not gram[i,i]%4 and all((gram[i,j]-int(i^1==j))%2==0
                       for j in range(10)) for i in range(10))
        print('Hyperbolic mod-two columns',
              [sum(int(x)<<i for i,x in enumerate(v)) for v in self.mod2.columnspace()])
        self.p0=self.order[self.cross[0,1]]
        self.lines=self.constant(self.p0)
        rows=[]
        for j,e in enumerate(self.edges):
            f=min(self.by[e])
            a=self.W[2*j:2*j+2,:]
            rows.append(self.ori[f]*a.T*Matrix([[0,1],[-1,0]]))
        self.transitions=rows
        self.check_transition()

    def constant(self,point):
        t0,t1=self.t0,self.t1
        _,_,h,k=contract(t0,t1)
        one=Matrix.ones(t0.cols,1)
        h=(eye(t0.cols)-one*eye(t0.cols)[point,:])*h
        f0=-(eye(t1.rows)-t1*k)*eye(t1.rows)[:,0]*self.trace[0]
        assert h*t0==eye(t0.cols)-one*eye(t0.cols)[point,:]
        assert t1*k==eye(t1.rows)+f0*self.trace
        assert k*t1+t0*h==eye(t1.cols) and h*k==zeros(t0.cols,t1.rows)
        assert (self.trace*f0)[0]==-1
        return h,k,f0

    def check_transition(self):
        for f in self.triangles:
            u,v,w=self.faces[f]
            def move(e):
                return self.transitions[self.order[e]]*Matrix(inv(self.ef[e,f])).T
            assert move((u,v))+move((v,w))==move((u,w))
        print('Extension cocycle',len(self.triangles),'triangles')

if __name__=='__main__':
    S=Lattice()
