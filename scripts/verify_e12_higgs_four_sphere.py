"""Integral affine charts of the log K3 degeneration. No evaluation of epsilon."""
from itertools import combinations, product
from collections import defaultdict, Counter
from math import gcd

N = 8
rays = ((-6,-14,-21), (1,0,0), (0,1,0), (0,0,1))
dual = ((-1,-1,-1), (6,-1,-1), (-1,2,-1), (-1,-1,1))
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def lin(*pairs):
    return tuple(sum(c*x[i] for c,x in pairs) for i in range(len(pairs[0][1])))
def det(x,y,z):
    return sum(x[i]*(y[(i+1)%3]*z[(i+2)%3]-y[(i+2)%3]*z[(i+1)%3])
               for i in range(3))
def sort(x):
    return tuple(sorted(x))
def edges(fs):
    d=defaultdict(list)
    for f in fs:
        for e in combinations(f,2):
            d[sort(e)].append(f)
    assert all(len(l)==2 for l in d.values())
    return d
def star():
    fs = [sort(f) for f in combinations(rays,3)]
    assert sorted(abs(det(*f)) for f in fs)==[1,6,14,21]
    for m in product(range(-6,2),range(-14,2),range(-21,2)):
        if min(dot(m,x) for x in dual)!=-1 or m in rays:
            continue
        nf=[]
        for f in fs:
            a=det(*f)
            b=[det(*(f[:i]+(m,)+f[i+1:])) for i in range(3)]
            if min(j*a for j in b)<0:
                nf.append(f)
            else:
                assert sum(b)==a
                nf.extend(sort(f[:i]+(m,)+f[i+1:]) for i in range(3) if b[i])
        fs=nf
    assert len(fs)==42 and all(abs(det(*f))==1 for f in fs)
    return sorted(fs)
def ridge(f,g,e):
    v,w=e
    u,=set(f)-set(e)
    h,=set(g)-set(e)
    s=lin((1,u),(1,h))
    a=det(s,w,u)//det(v,w,u)
    b=det(v,s,u)//det(v,w,u)
    assert lin((a,v),(b,w))==s
    d=2-a-b
    dual_edge=[x for x in dual if dot(x,v)==dot(x,w)==-1]
    assert d==(0 if len(dual_edge)==1 else
               gcd(*lin((1,dual_edge[0]),(-1,dual_edge[1]))))
    assert 0<=d<N
    return a,b,d
def refine(fs):
    charts={}
    for f in fs:
        def point(i,j):
            return lin((N-i-j,f[0]),(i,f[1]),(j,f[2]))
        for i in range(N):
            for j in range(N-i):
                charts[sort((point(i,j),point(i+1,j),point(i,j+1)))]=f
                if i+j<N-1:
                    charts[sort((point(i+1,j+1),point(i+1,j),point(i,j+1)))]=f
    return charts
I=((1,0),(0,1))
def mult(a,b):
    return tuple(tuple(dot(v,w) for w in zip(*b)) for v in a)
def inv(a):
    (x,y),(z,w)=a
    d=x*w-y*z
    assert abs(d)==1
    return ((w*d,-y*d),(-z*d,x*d))
def basis(f,e):
    i=f.index(e[0]); j=f.index(e[1])
    u=((0,0),(1,0),(0,1))
    return tuple(zip(lin((1,u[j]),(-1,u[i])),lin((1,u[3-i-j]),(-1,u[i]))))
def calc():
    fs=star()
    d=Counter(ridge(f,g,e)[2] for e,(f,g) in edges(fs).items())
    assert d=={0:48,1:12,2:1,3:1,7:1}
    charts=refine(fs)
    adj=edges(charts)
    stars=defaultdict(list)
    mats={}
    bad=set()
    for e,(p,q) in adj.items():
        f,g=charts[p],charts[q]
        if f==g:
            tr=I
        else:
            v,w=sort(set(f)&set(g))
            a,b,r=ridge(f,g,(v,w))
            pts=[lin((N-j,v),(j,w)) for j in range(N+1)]
            k=pts.index(e[0]); assert pts[k+1]==e[1]
            bad.update(pts[1:r+1])
            tr=mult(mult(basis(f,(v,w)),((1,b+min(k,r)),(0,-1))),
                    inv(basis(g,(v,w))))
        mats[p,q]=tr
        mats[q,p]=inv(tr)
        for v in e:
            stars[v].append((p,q))
    assert (len(stars),len(adj),len(charts),len(bad))==(1346,4032,2688,24)
    for v,pairs in stars.items():
        p,q=pairs[0]
        tr=mats[p,q]
        last=p
        for _ in range(len(pairs)-1):
            z,=[r for a,b in pairs if q in (a,b) for r in (a,b)
                if r!=q and r!=last]
            tr=mult(tr,mats[q,z])
            last,q=q,z
        assert p==q
        if v in bad:
            (x,y),(z,w)=tr
            assert x+w==2 and gcd(x-1,y,z,w-1)==1
        else:
            assert tr==I
    print("Coarse edges by number of nodes",sorted(d.items()))
    print("V,E,F and primitive links",len(stars),len(adj),len(charts),len(bad))
    print("Cochain ranks",2*len(stars)-len(bad),2*len(adj),2*len(charts))
if __name__=="__main__":
    calc()
