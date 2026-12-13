"""Cyclic triple diagonal, Higgs descent and contractions of the two corrections."""
from itertools import combinations
from verify_e12_higgs_shuffle import E, F, pieces, differential
from collections import Counter
from functools import lru_cache
def sign(n):
    return (-1)**n
def faces(x):
    for i in range(len(x) if len(x)>1 else 0):
        yield x[:i]+x[i+1:],sign(i)
def add(v,w,factor=1):
    for k,n in w.items():
        v[k]+=factor*n
        if not v[k]: del v[k]
def boundary(v):
    w=Counter()
    for x,m in v.items():
        deg=0
        for i,y in enumerate(x):
            for face,k in faces(y):
                w[x[:i]+(face,)+x[i+1:]]+=m*k*sign(deg)
            deg+=len(y)-1
    return Counter({k:m for k,m in w.items() if m})
def cone(v,initial):
    w=Counter()
    for x,m in v.items():
        for i,y in enumerate(x):
            if initial!=y[0]:
                w[((initial,),)*i+((initial,)+y,)+x[i+1:]]+=m
            if len(y)!=1:break
    return Counter({k:m for k,m in w.items() if m})
def shift(v):
    w=Counter()
    for (a,b,c),m in v.items():
        w[c,a,b]+=sign((len(c)-1)*(len(a)+len(b)-2))*m
    return w
@lru_cache(None)
def diagonal(j,x):
    if not j:
        return Counter((x[:i+1],x[i:k+1],x[k:]) for i in range(len(x)) for k in range(i,len(x)))
    v=diagonal(j-1,x)
    w=v.copy()
    add(w,shift(v),sign(j))
    if j%2==0:add(w,shift(shift(v)))
    for y,c in faces(x):
        add(w,diagonal(j,y),sign(j)*c)
    answer=cone(w,x[0])
    assert boundary(answer)==w
    return answer
def cycles(v, p):
    return Counter({((w[p-1],)+w[:p-1]+w[p:], J):c for (w,J),c in v.items()})


def orbit(v, p, alternating=False):
    total=Counter()
    cur=v
    for j in range(p):
        add(total,cur,sign(j) if alternating else 1)
        cur=cycles(cur,p)
    assert cur==v
    return total


def derive(v):
    out=Counter()
    for key,m in v.items():
        for x,c in differential(*key):
            out[x]+=c*m
    return Counter({x:c for x,c in out.items() if c})


def check_composition(left,right):
    """Pair the last letter of right with each input of left separately."""
    for pos in range(len(next(iter(left))[0])-1):
        out=Counter()
        for (x,I),c in left.items():
            if x[pos]==F:
                continue
            for (y,J),b in right.items():
                if y[-1] != (x[pos]^1) or not set(I).isdisjoint(J):
                    continue
                t=x[:pos]+y[:-1]+x[pos+1:]
                out[t,tuple(sorted(I+J))]+=c*b*sign(sum(i>j for i in I for j in J))
        assert out and not any(out.values())


def verify_higgs():
    e=Counter({((E,E,E,F),()):1})
    for r,size in enumerate((64,1200,6780,6720)):
        words=pieces(4,r,6-r)[(0,)*5]
        fixed=[(w,J) for w,J in words if w[0]==w[1]==w[2]]
        assert len(words)==size and fixed==(list(e) if r==0 else [])
    y=Counter({((i,E,E,F),(i,)):1 for i in range(10)})
    x=Counter()
    for i,j in combinations(range(10),2):
        x[(j,E,i,F),(i,j)]=1
        x[(i,E,j,F),(i,j)]=-1
    z=Counter({(J+(F,),J):1 for J in combinations(range(10),3)})
    alt=z.copy()
    add(alt,{((b,a,c,d),J):m for ((a,b,c,d),J),m in z.items()},-1)
    assert derive(e)==orbit(y,3)
    dx=x.copy()
    add(dx,cycles(x,3),-1)
    assert derive(y)==dx
    assert derive(x)==orbit(alt,3)
    assert not derive(z)
    delta=orbit(Counter({(J+(F,),J):1 for J in combinations(range(10),2)}),3)
    triple=orbit(z,4,True)
    assert not derive(delta) and not derive(triple)
    for left in (delta,triple):
        for right in (delta,triple):
            check_composition(left,right)
    print('Higgs descent, fixed words, cocycles and all contractions OK')


if __name__=='__main__':
    sizes=[[len(diagonal(j,tuple(range(n+1)))) for j in range(5)] for n in range(6)]
    assert sizes==[[1,0,0,0,0],[3,2,1,0,0],[6,7,9,3,1],
                   [10,16,33,20,16],[15,30,85,73,90],[21,50,180,198,327]]
    a=(0,1,2)
    assert diagonal(3,a)==Counter({(a,(0,2),a):1,((0,1),a,a):-1,(a,a,(1,2)):-1})
    assert diagonal(4,a)==Counter({(a,a,a):-1})
    print('C3 diagonal through dimension 5, D4[012] = -[012]^tensor3')
    verify_higgs()
