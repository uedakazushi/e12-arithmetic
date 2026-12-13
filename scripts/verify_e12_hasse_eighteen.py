#!/usr/bin/env python3
"""Signed relative bar sectors of the spherical rectangle at p=3."""
from collections import Counter

P = 3


def add(out, i, m):
    c = (out.get(i, 0)+m) % P
    if c:
        out[i] = c
    elif i in out:
        del out[i]


def path(i, j):
    return j >= i and j//2-i//2 <= 1 and j % 2 >= i % 2


def allowed(a, b):
    return path(a[0], b[0]) and path(b[1], a[1])


class Complex:
    def __init__(self, cells, d):
        self.cells = cells
        self.d = d

    def __len__(self):
        return len(self.cells)


def bar(pattern):
    vertices = [i for i in range(2*len(pattern)) if int(pattern[i//2]) & (1 << (i % 2))]

    def chains(c):
        yield c
        for t in vertices:
            if t > c[-1] and path(c[-1], t):
                yield from chains(c+(t,))

    index = {s: i for i, s in enumerate(c for t in vertices for c in chains((t,)))}
    cells = [(c[0], c[-1], len(c)-1) for c in index]
    d = [{index[t]: (-1)**j % P for j in range(len(s)) if (t := s[:j]+s[j+1:]) in index}
         for s in index]
    return Complex(cells, d), index


def join(A, B):
    pairs = ((a, b) for a, X in enumerate(A.cells) for b, Y in enumerate(B.cells)
             if path(Y[0], X[1]))
    index = {ab: i for i, ab in enumerate(pairs)}
    cells = [(A.cells[a][0], B.cells[b][1], A.cells[a][2]+B.cells[b][2])
             for a, b in index]
    d = [{index[t, b]: c for t,c in A.d[a].items() if (t, b) in index}
         | {index[a, t]: c*(-1)**A.cells[a][2] % P for t,c in B.d[b].items() if (a, t) in index} for a, b in index]
    return Complex(cells, d), index


def identity(C):
    return [{j:1} for j in range(len(C))]


def compose(A, f, g, B):
    result = []
    for v, col in zip(A.cells, f, strict=True):
        out = {}
        for k,c in col.items():
            for j,b in g[k].items():
                if allowed(v,B.cells[j]):
                    add(out,j,b*c)
        result.append(out)
    return result


def check_chain(A, f, B):
    assert len(f) == len(A)
    for i, v in enumerate(f):
        assert all(allowed(A.cells[i], B.cells[k]) and A.cells[i][2] == B.cells[k][2]
                   for k in v)
    assert compose(A, f, B.d, B) == compose(A, A.d, f, B)


def minimize(A):
    V = A.cells
    assert not any(compose(A, A.d, A.d, A))
    d = [x.copy() for x in A.d]
    lifts = identity(A)
    incoming = [set() for _ in V]
    for i, r in enumerate(d):
        for j in r:
            incoming[j].add(i)
    units = [(i, j) for i, r in enumerate(d) for j in r if V[i][:2] == V[j][:2]]
    order = []
    keep = set(range(len(V)))
    while units:
        a, b = units.pop()
        if a not in keep or b not in d[a]:
            continue
        keep.remove(a)
        keep.remove(b)
        neginv = -pow(d[a][b],-1,P)
        for i in list(incoming[b]):
            if i == a:
                continue
            factor = d[i][b]*neginv
            for j,c in d[a].items():
                if allowed(V[i], V[j]):
                    add(d[i],j,c*factor)
                    if j in d[i]:
                        incoming[j].add(i)
                        if V[i][:2] == V[j][:2]:
                            units.append((i, j))
                    else:
                        incoming[j].discard(i)
            for j,c in lifts[a].items():
                if allowed(V[i],V[j]):
                    add(lifts[i],j,c*factor)
        order.append((a, b, {j:c*neginv for j,c in d[a].items() if j!=b}))
        for i in (a, b):
            for j in incoming[i]:
                d[j].pop(i,None)
            for j in d[i]:
                incoming[j].discard(i)
    idx = {i: k for k, i in enumerate(sorted(keep))}
    M = Complex([V[i] for i in idx], [{idx[j]:c for j,c in d[i].items()} for i in idx])
    projection = [{} for _ in V]
    for i, k in idx.items():
        projection[i][k]=1
    for _, b, ts in reversed(order):
        for t,c in ts.items():
            for j,u in projection[t].items():
                if allowed(V[b],M.cells[j]):
                    add(projection[b],j,c*u)
    inclusion = [lifts[i] for i in idx]
    check_chain(M, inclusion, A)
    check_chain(A, projection, M)
    assert compose(M, inclusion, projection, M) == identity(M)
    assert not any(compose(M, M.d, M.d, M))
    return M, inclusion, projection


class Power:
    def __init__(self, A, idx):
        self.raw, self.index = A, idx
        self.keys = list(idx)
        self.M, self.inc, self.proj = minimize(A)


def powers(pattern, m):
    stages = [Power(*bar(pattern))]
    for _ in range(m-1):
        stages.append(Power(*join(stages[-1].M, stages[0].M)))
    return stages


def compare(stages, target):
    first = current = None
    for P0, Q in zip(stages, target, strict=True):
        if current is None:
            raw = [{Q.index[c]:1} for c in P0.keys]
        else:
            raw = [{Q.index[i, j]:c*u%P for i,c in current[a].items() for j,u in first[b].items()
                    if (i, j) in Q.index} for a, b in P0.keys]
        current = compose(P0.M, P0.inc, compose(P0.raw, raw, Q.proj, Q.M), Q.M)
        check_chain(P0.M, current, Q.M)
        if first is None:
            first = current
    return current


def rotation(stages):
    M1 = stages[0].M
    split = [{stages[1].keys[k]:c for k,c in col.items()} for col in stages[1].inc]
    for n in range(3, len(stages)+1):
        P0, Q = stages[n-1], stages[n-2]
        new = []
        for v, col in zip(P0.M.cells, P0.inc):
            out = {}
            for key,c in col.items():
                a, b = P0.keys[key]
                for (i,j),u in split[a].items():
                    if (j, b) not in Q.index:
                        continue
                    for t,z in Q.proj[Q.index[j,b]].items():
                        target = M1.cells[i][0], Q.M.cells[t][1]
                        if allowed(v, target) and path(Q.M.cells[t][0], M1.cells[i][1]):
                            add(out,(i,t),c*u*z)
            new.append(out)
        split = new
    P0 = stages[-1]
    D = trace(P0.M)
    rot = {}
    for k in D:
        out = {}
        for (i,j),c in split[k].items():
            if (j,i) in P0.index:
                sgn = (-1)**(M1.cells[i][2]*stages[-2].M.cells[j][2])
                for t,u in P0.proj[P0.index[j,i]].items():
                    if t in D:
                        add(out,t,sgn*c*u)
        rot[k] = out
    for i in D:
        assert apply(D, rot[i]) == apply(rot, D[i])
    return rot


def trace(A):
    inds = {i for i, (a, b, _) in enumerate(A.cells) if path(a, b)}
    return {i:{k:c for k,c in A.d[i].items() if k in inds} for i in inds}


def apply(f, vector):
    out = {}
    for i,c in vector.items():
        for j,u in f[i].items():
            add(out,j,c*u)
    return out


def rank(vs):
    piv = {}
    for a in vs:
        a = a.copy()
        while a:
            i = max(a)
            if i not in piv:
                piv[i] = a
                break
            mult = -a[i]*pow(piv[i][i],-1,P)
            for j,c in piv[i].items():
                add(a,j,mult*c)
    return len(piv)


def homology(A):
    D = trace(A)
    dim = Counter(A.cells[i][2] for i in D)
    for n in list(dim):
        r = rank(v for i,v in D.items() if A.cells[i][2] == n)
        dim[n] -= r
        dim[n-1] -= r
    assert all(v >= 0 for v in dim.values())
    return +dim


def detect(stages, target, n=None):
    A, B = stages[-1].M, target[-1].M
    m = len(stages)
    if n is None:
        n=m
    h = homology(A)[n]
    if not h:
        return 0, 0, 0
    f = compare(stages, target)
    D, E = trace(A), trace(B)
    R = rotation(stages)
    u = [i for i in D if A.cells[i][2] == n]
    v = [i for i in D if A.cells[i][2] == n+1]
    w = [i for i in E if B.cells[i][2] == n+1]
    base = rank(D[i] for i in u) + rank(D[i] for i in v)
    tests = [D[i] for i in v]
    C = [D[i] for i in v]
    for i in u:
        col = {i:1}
        for _ in range(m):
            col = apply(R, col)
        add(col,i,-1)
        tests.append(D[i] | col)
        col = R[i].copy()
        add(col,i,(-1)**m)
        C.append(D[i] | col)
    assert rank(tests) == base
    flags = C + [{j+len(A):c for j,c in E[i].items()} for i in w]
    r = rank(C)
    for j, i in enumerate(u):
        flags[j+len(v)] = flags[j+len(v)] | {k+len(A):c for k,c in f[i].items() if k in E}
    img = rank(flags) - r - rank(E[i] for i in w)
    inv = h - (r - rank(D[i] for i in u) - rank(D[i] for i in v))
    return h, inv, img

def mask(t):
    return sum(int(a) << (2*i) for i, a in enumerate(t))


def word(m):
    return ''.join(str(m >> (2*i) & 3) for i in range(6))

def joint(x, parts):
 A=x[-1].M
 D=trace(A)
 n=9
 B=[v for i,v in D.items() if A.cells[i][2]==n+1]
 u=[i for i in D if A.cells[i][2]==n]
 r=rank(B)
 low=0
 M=len(A)
 for s,st in parts:
   Q=st[-1].M
   t=trace(Q)
   rot=rotation(st)
   f=compare(st,x)
   Z=[]
   for i in t:
      if Q.cells[i][2]==n+1:
         col={j+M:c for j,c in t[i].items()}
      elif Q.cells[i][2]==n:
         col={j+M:c for j,c in (t[i]|rot[i]).items()}
         add(col,i+M,-1)
      else:
         continue
      Z.append(col)
      B.append(col | ({j:c for j,c in f[i].items() if j in D} if Q.cells[i][2]==n else {}))
   low+=rank(Z)
   M+=len(Q)
 return rank(B)-r-low


WORDS9 = """3333
11333 12333 13323 13331 13332 22333 23313 23332 31332 32331 33311 33312 33322
111332 112331 113223 113231 113232 122331 131322 133222 222331 231322
233111 233112 233122 311322""".split()
WORDS5 = ('33333','133332')
SIMPLE = '133331 233331 233332 333313 333323 313333 323333'.split()
OTHER = '333133 333233 331333 332333'.split()

def masks(words):
    return {mask(s) << (2*j) for s in words for j in range(7-len(s))}


def classify(words):
    mins = masks(words)
    assert all(x&y != x for x in mins for y in mins if x != y)
    yes = {x for x in range(4096) if any(x&y == y for y in mins)}
    no = set(range(4096)) - yes
    maxs = {x for x in no if all((x|1<<i) in yes for i in range(12) if not x&(1<<i))}
    return mins, yes, maxs


def verify():
    from math import factorial
    assert factorial(8)//(factorial(4)*2*2) == 420
    assert factorial(8)//(factorial(4)*2) == 840
    assert 420//3%3 == -1%3 and -840//3%3 == -1%3
    ref = powers('333333',9)
    assert homology(ref[4].M)=={6:1} and detect(ref[:5],ref[:5],6)==(1,1,1)
    assert homology(ref[8].M)=={9:2} and detect(ref,ref)==(2,1,1)
    print('Full levels:',[(len(x.raw),len(x.M)) for x in ref])
    g5, y5, b5 = classify(WORDS5)
    g9, y9, b9 = classify(WORDS9)
    g3 = masks(('333','1332','2331','11322'))
    assert (len(g5),len(y5),len(b5)) == (3,8,11)
    assert (len(g9),len(y9),len(b9)) == (43,180,48)
    assert y5 <= y9 and all(any(k&x==x for x in g3) for k in g9)
    assert Counter(k.bit_count() for k in y9)=={8:43,9:78,10:46,11:12,12:1}
    assert b5 == masks(SIMPLE+OTHER)
    stats=Counter()
    for k in sorted(g5):
        st=powers(word(k),5)
        assert homology(st[4].M)=={6:1} and detect(st,ref[:5],6)==(1,1,1)
    for k in sorted(g9):
        st=powers(word(k),9)
        assert homology(st[8].M)=={9:2} and detect(st,ref)==(2,1,1)
    for k in sorted(b9):
        st=powers(word(k),9)
        v=detect(st,ref)
        stats[v]+=1
        assert not v[-1]
    print('Maximal failures of Z, (dimension, fixed dimension, image):',dict(stats))
    simple=masks(SIMPLE)
    for k in simple:
        st=powers(word(k),9)
        assert homology(st[4].M)=={5:4} and detect(st[:5],ref[:5])==(4,0,0)
        assert homology(st[8].M)=={9:2} and detect(st,ref)==(2,1,1)
        assert any(k&mask('133331')&x == x for x in g9)
    assert all(any(k&x==x for k in simple) for x in g9)
    print('Seven maximal failures of X with a common calibration cover all minima of Z.')
    for s in OTHER:
        st=powers(s,9)
        assert homology(st[4].M)=={5:4} and detect(st[:5],ref[:5])==(4,0,0)
        assert homology(st[8].M)=={9:20} and detect(st,ref)==(20,3,1)
        block=[(word(mask(s)&j),powers(word(mask(s)&j),9)) for j in sorted(simple)]
        assert joint(st,block)==3
        print('Joint injection',s, [v for v,_ in block],3)
    print('Z:',len(g9),len(y9),len(b9),'X:',len(g5),len(y5),len(b5))


if __name__ == '__main__':
    verify()
