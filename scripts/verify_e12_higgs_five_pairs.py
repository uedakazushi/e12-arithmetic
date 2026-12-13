"""Six-direction detectors annihilating all adjacent pairings.

The output of tests() is in evaluation coordinates, not tensor coordinates.
The letters 0,...,5 label the active directions; 10,11 are e,f.
"""
from collections import Counter, defaultdict
from itertools import product, combinations
from verify_e12_higgs_five_line import detector, matrix, rotations, snf, reps
from verify_e12_higgs_shuffle import weight, STAGE, differential
from verify_e12_higgs_five_six import ALPHA, ZERO


ALPHABET = (*range(6),10,11)


def small(n, t, r):
    U = defaultdict(list)
    for J in combinations(range(6),r):
        U[weight(J)].append(J)
    for w in product(ALPHABET,repeat=n):
        if sum(STAGE[i] for i in w) != 3+n-r:
            continue
        if n == 5 and min(w[i:]+w[:i] for i in range(5)) != w:
            continue
        for J in U[tuple(a-b for a,b in zip(weight(w),t))]:
            yield w,J


def data(w):
    A,B = list(small(5,w,3)),list(small(5,w,4))
    D = matrix(A,B,6)
    U,_ = snf([dict(x) for x in D])
    V = reps(U)
    idx = {x:j for j,x in enumerate(B)}
    Q = []
    for W,J in small(3,w,4):
        col = Counter()
        for i in ALPHABET:
            col[idx[min(rotations(((i,i^1)+W,J),5))]] += 1
        Q.append(col)
    return A,B,D,V,Q


def solve(M, rhs):
    piv = {}
    for v,c in zip(M,rhs,strict=True):
        while v:
            i = v.bit_length()-1
            if i not in piv:
                piv[i] = v,c
                break
            r,b = piv[i]
            v ^= r
            c ^= b
        else:
            assert c == 0
    x = 0
    for i,(v,c) in sorted(piv.items()):
        if ((x&v).bit_count()+c)%2:
            x ^= 1<<i
    return x,len(piv)


def dot(v, r):
    return sum(c*r[i] for i,c in v.items())


def probe(w, t):
    A,B,D,V,Q = data(w)
    T = D+Q
    M = [sum((c%2)<<i for i,c in v.items()) for v in T+V]
    if t == 0:
        phi = detector()
        r = [phi.get(x,0)%2 for x in B]
        assert not any(dot(v,r)%2 for v in T)
        rhs = [(dot(v,r)//2)%2 for v in T]
        rhs += [sum((phi.get(B[i],0)//2)*c for i,c in v.items())%2 for v in V]
        expected = [sum(phi.get(B[i],0)*c for i,c in v.items())%4 for v in V]
        modulus = 4
    else:
        r = [0]*len(B)
        expected = [int(j+1 == t) for j in range(len(V))]
        rhs = [0]*len(T)+expected
        modulus = 2
    y,rank = solve(M,rhs)
    row = [x+(modulus//2)*((y>>i)&1) for i,x in enumerate(r)]
    assert not any(dot(v,row)%modulus for v in T)
    assert [dot(v,row)%modulus for v in V] == expected
    # Check all rotations before evaluation. There are no one-letter orbits.
    terms = {}
    for x,c in zip(B,row,strict=True):
        if c:
            for v in rotations(x,5):
                assert v not in terms
                terms[v] = c
    assert all(sum(terms.get(z,0)*c for z,c in differential(*x))%modulus == 0
               for a in A for x in set(rotations(a,5)))
    for W,J in small(3,w,4):
        for t0 in range(5):
            s = 0
            for i in ALPHABET:
                u = (i,i^1)+W
                s += terms.get((u[t0:]+u[:t0],J),0)
            assert s%modulus == 0
    counts = tuple(row.count(b) for b in range(1,4))
    print("test",w,t,"matrix",len(A),len(B),len(Q),len(V),"rank",rank,
          "counts",counts,"values",expected)
    assert (len(A),len(B),len(Q),len(V),rank) == {
        ZERO: (2016,1104,135,5,929), ALPHA: (1292,670,69,1,576)
    }[w]
    assert counts == {(ZERO,0):(74,322,70), (ZERO,2):(238,0,0),
                      (ZERO,3):(48,0,0), (ALPHA,1):(184,0,0)}[w,t]
    return {(tuple(i^1 for i in u),J):c for (u,J),c in terms.items()}


def tests():
    return {name:probe(w,t) for name,w,t in [
        ("Phi",ZERO,0), ("r3",ZERO,3), ("r2",ZERO,2), ("r_alpha",ALPHA,1)]}


def evaluate(rows, pair, linear, prod, cup_one, trace):
    """Evaluate one test on a six-direction model.

    pair(i,j) and linear(i) are the values of b and a in the paper.
    prod includes Koszul signs. trace(v,J) picks the theta_J coefficient.
    Use the requested coefficient ring with its addition and multiplication.
    """
    a, b = linear, pair

    def triple(i,j,k):
        return prod(b(i,j),a(k))-prod(a(i),b(j,k))

    ans = 0
    for (w,J),c in rows.items():
        i,j,k,l,m = w
        x = triple(j,k,l)
        v = (prod(prod(b(i,j),b(k,l)),a(m))
             -2*prod(triple(i,j,k),b(l,m))
             +cup_one(a(i),prod(x,a(m))))
        ans += c*trace(v,J)
    return ans


def binmat(active):
    """The one-form binary correction on ker(q) in six directions."""
    alph=ALPHABET if active else [12]
    st=STAGE+(1,)
    def words(r):
        groups=defaultdict(list)
        for v in product(ALPHABET,ALPHABET,alph):
            if sum(st[x] for x in v)!=4-r or v[:2]==(10,11):continue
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
            for (t,K),c in differential(word,J):
                if max(K)>=6:continue
                out=t if active else t+(12,)
                if out[:2]==(10,11):
                    for i in ALPHABET:
                        if i!=10:col[idx[(i,i^1,out[2]),K]]-=c
                else:col[idx[out,K]]+=c
            mat.append({i:c for i,c in col.items() if c})
        U,_=snf(mat)
        if active and w==(0,)*5:
            from verify_e12_higgs_five_line import read
            delta={idx[v]:1 for i,j in combinations(range(6),2) for v in rotations(((i,j,11),(i,j)),3)}
            assert read(delta,U) == 1
        hist+=Counter(n for n,i,z in U)
        low+=len(A[w]);md+=len(B[w])
    print(active,low,md,hist)
    assert (low,md,hist) == ((1476,1650,{1:1220,2:1}) if active else (222,180,{1:160}))



# Exact sign check modulo the adjacent pairings. All input letters are even.
def parity(w):
    return sum(x[0] in ('b','h') for x in w) % 2


def dword(w):
    s = 1
    for i,x in enumerate(w):
        if x.startswith('b'):
            yield w[:i]+('a'+x[1],'a'+x[2])+w[i+1:],s
        if x.startswith('c'):
            yield w[:i]+('b'+x[1:3],'a'+x[3])+w[i+1:],s
            yield w[:i]+('a'+x[1],'b'+x[2:])+w[i+1:],-s
        if x[0] in ('b','h'):
            s = -s


def diff(terms):
    out = Counter()
    for x,c in terms.items():
        if x[0] == 'C':
            _,v,w = x
            out[v+w] += c
            out[w+v] -= c*(-1)**(parity(v)*parity(w))
            for z,k in dword(v):
                out['C',z,w] -= c*k
            for z,k in dword(w):
                out['C',v,z] -= c*k*(-1)**parity(v)
        else:
            for z,k in dword(x):
                out[z] += c*k
    return {x:c for x,c in out.items() if c}


def sign_check():
    # The exact primitive of the difference between the four-input formula
    # and the new reading. C is imposed only by its commutator differential.
    P = {('c123','b45'):1, ('c234','b51'):1, ('C',('a1',),('c234','a5')):1}
    F = {('b12','b34','a5'):1,
         ('b12','a3','b45'):-1, ('a1','b23','b45'):1,
         ('b23','a4','b51'):-1, ('a2','b34','b51'):1,
         ('C',('a1',),('b23','a4','a5')):1,
         ('C',('a1',),('a2','b34','a5')):-1}
    x = Counter(diff(P))
    x.update(F)
    assert x == Counter({('c123','a4','a5'):1, ('a1','c234','a5'):1,
                         ('b12','b34','a5'):1})
    assert not diff(F)
    def linear(edge):
        def change(x):
            if isinstance(x,tuple):
                return tuple(change(y) for y in x)
            return 'h'+edge if x == 'b'+edge else x
        return Counter({change(x):v for x,v in F.items() if x != change(x)})
    check = {
        '12':{('h12','c345'):-1},
        '45':{('c123','h45'):-1},
        '51':{('c234','h51'):-1},
        '23':{('h23','c451'):-1, ('C',('a1',),('h23','b45')):1},
        '34':{('h34','c512'):-1, ('C',('b12',),('h34','a5')):1,
              ('C',('a2',),('h34','b51')):1}
    }
    cyclic = {('C',('a1','a2'),('h34','a5')):1,
              ('C',('a2',),('h34','a5','a1')):-1,
              ('C',('a1',),('a2','h34','a5')):-1}
    assert not diff(cyclic)
    for edge,G in check.items():
        x = Counter(diff(G))
        if edge == '34':
            x.update(cyclic)
        assert linear(edge) == x
    print("four-input defect and all five linear variations checked over Z")



def cup_one_check():
    """Cech differential, products and the exact degree -1 commutator."""
    def delta(a,F):
        return sum((-1)**i*a(F[:i]+F[i+1:]) for i in range(len(F)))

    def C(p,q,a,b,F):
        if p == 0 or q == 0:
            return 0
        if p == 1:
            return -a((F[0],F[-1]))*b(F)
        if q == 1:
            return a(F)*sum(b(F[i:i+2]) for i in range(2))
        raise AssertionError

    for p in range(3):
        for q in range(3-p):
            V = tuple(range(p+q+1))
            for r,s in product(range(2),repeat=2):
                for X in combinations(V,p+1):
                    for Y in combinations(V,q+1):
                        def a(F):
                            return int(F == X)
                        def b(F):
                            return int(F == Y)
                        left = (-1)**(r*q)*delta(lambda F:C(p,q,a,b,F),V)
                        left += (-1)**(r*q)*C(p+1,q,lambda F:delta(a,F),b,V)
                        left += (-1)**(p+r+r*(q+1))*C(p,q+1,a,lambda F:delta(b,F),V)
                        right = (-1)**(r*q)*a(V[:p+1])*b(V[p:])
                        right -= (-1)**((p+r)*(q+s)+p*s+r*s)*b(V[:q+1])*a(V[q:])
                        assert left == right,(p,q,r,s,X,Y,left,right)
    print("ordered triangle commutator signs checked")


if __name__ == "__main__":
    cup_one_check()
    sign_check()
    tests()
    binmat(True)
    binmat(False)
