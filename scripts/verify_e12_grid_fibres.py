"""Integer certificates for reconstruction from unnumbered two-row grids."""
from itertools import product, combinations
from collections import deque

def graph():
    vertices = list(product(range(6), range(2)))
    edges = [(v,u) for v,u in combinations(vertices,2)
             if sum(abs(x-y) for x,y in zip(v,u)) == 1]
    diagonals = [((x,0),(x+1,1)) for x in range(5)]
    triangles = [(s,m,t) for s,t in diagonals for m in vertices
                 if (s,m) in edges and (m,t) in edges]
    assert len(triangles)==10
    assert set(edges)=={e for s,m,t in triangles for e in [(s,m),(m,t)]}
    adj = {s:{m for m in vertices if (s,m) in edges or (m,s) in edges}
           for s in vertices}
    (origin,) = [s for s,t in diagonals if len(adj[s])==2]
    (other,) = [s for s in adj[origin] if len(adj[s])==2]
    def distances(s):
        queue=deque([s])
        dist={s:0}
        while queue:
            t=queue.popleft()
            for u in adj[t]:
                if u not in dist:
                    dist[u]=dist[t]+1
                    queue.append(u)
        return dist
    a,b = map(distances,[origin,other])
    assert all((a[v],b[v])==(i+j,i+1-j) for v in vertices for i,j in (v,))
    assert len(set(zip(a.values(),[b[v] for v in a])))==12
    # Every spanning tree, together with the five square boundaries,
    # must be a Z-basis of the free edge group. Test the missing minors.
    rows = []
    for x in range(5):
        s,m,n,t=(x,0),(x,1),(x+1,0),(x+1,1)
        rows.append([int(e in [(s,m),(m,t)])-int(e in [(s,n),(n,t)]) for e in edges])
    count=0
    for missing in combinations(range(len(edges)),5):
        det=determinant([[r[j] for j in missing] for r in rows])
        connected = {origin}
        for _ in vertices:
            for j,(s,t) in enumerate(edges):
                if j not in missing and connected.intersection((s,t)):
                    connected.update((s,t))
        assert abs(det)==int(len(connected)==len(vertices))
        count+=abs(det)
    assert count==780
    print('ladder distances, ten oriented triangles, all 780 spanning trees OK')

def determinant(a):
    if not a:
        return 1
    return sum((-1)**j*x*determinant([row[:j]+row[j+1:] for row in a[1:]])
               for j,x in enumerate(a[0]) if x)

def linear():
    # C(i,k) in the forward transfer. Then the reverse Hom between fibers
    # [R_i -> R_{i-1}] and [R_k -> R_{k-1}], in degrees -1,0,1.
    for i,k in product(range(1,7), repeat=2):
        n,r=min(i,k),min(i,k-1)
        a=[[int(s==t)-int(s+1==t) for t in range(n)] for s in range(r)]
        assert determinant([row[:r] for row in a])==1
        assert n-r==int(i>=k)
        if n>r:
            assert all(sum(row)==0 for row in a)
        valid=lambda s,t: int(s>=t>=1)
        lo,b0,b1,hi=valid(i-1,k),valid(i,k),valid(i-1,k-1),valid(i,k-1)
        d0=[b0*lo,b1*lo]
        d1=[b0*hi,-b1*hi]
        assert sum(x*y for x,y in zip(d0,d1))==0
        assert lo==int(any(d0))
        assert b0+b1-int(any(d0))-int(any(d1))==int(i==k)
        assert hi-int(any(d1))==int(k==i+1)
    print('all 36 one-axis contractions in each direction OK')

def tate():
    # All subset + periodicity indices, not restricted to adjacent pairs.
    vertices=list(product(range(6),range(2)))
    for (a,b),(i,j) in product(vertices,repeat=2):
        dx,dy=i-a,j-b
        expected = ([0,2] if dx==dy==0 else
                    [dx+dy] if dx in (0,1) and dy in (0,1) else
                    [2+dx+dy] if dx in (0,-1) and dy in (0,-1) else [])
        hits=[]
        for mask in product(range(2),repeat=4):
            weight=sum(x*y for x,y in zip(mask,(1,6,14,21)))
            q,r=divmod(6*dx+14*dy-weight,42)
            if not r:
                hits.append(sum(mask)+2*q)
        assert sorted(hits)==expected
    print('all 144 Tate graded Hom degree supports OK')

if __name__ == '__main__':
    graph()
    linear()
    tate()
