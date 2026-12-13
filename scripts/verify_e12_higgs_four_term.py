"""Integral checks of the degree-four Higgs normal form, without localization.

Uses the hyperbolic order and integer column reduction of the preceding tests.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from verify_e12_higgs_shuffle import pieces, differential, column, eliminate, F, STAGE, weight, dominant
from verify_e12_higgs_cyclic_four import rotations, differential_sum
from verify_e12_higgs_four_model import generator


def vanishing(a):
    """Full rank of the two consecutive matrices in disjoint rows."""
    lo,mid,hi = [pieces(a,r,a+3-r) for r in (3,4,5)]
    total = 0
    for wt,cols in sorted(mid.items()):
        lower = {x:i for i,x in enumerate(cols)}
        upper = {x:i+len(lower) for i,x in enumerate(hi[wt])}
        mat = [column(differential(*x), lower) for x in lo[wt]]
        mat += [column(differential(*x), upper) for x in cols]
        piv = {}
        rest,_ = eliminate(mat,piv)
        assert not rest and len(piv) == len(cols)
        total += len(cols)
    print("K", (a,4,a-1), "weights", len(mid), "columns of unit rank", total)
    return len(mid),total


def ordered_product():
    return {x:1 for i,j in combinations(range(10),2)
            for x in rotations(((i,j,F),(i,j)),3)}


def insert(outer,inner,k):
    """q-pairing of last letter in inner with letter k in outer."""
    idx = defaultdict(list)
    for (word,form),c in inner.items():
        idx[word[-1]^1].append((word[:-1],form,c))
    ans = Counter()
    for (word,form),a in outer.items():
        for w,J,b in idx[word[k]]:
            if set(J).intersection(form):
                continue
            new_word = word[:k]+w+word[k+1:]
            sign = (-1)**sum(i>j for i in form for j in J)
            ans[(new_word,tuple(sorted(form+J)))] += sign*a*b
    return {x:c for x,c in ans.items() if c}


def norm5(vec):
    ans = Counter()
    for x,c in vec.items():
        for y in rotations(x,5):
            ans[y] += c
    return {x:c for x,c in ans.items() if c}


def check_formula():
    c,g = generator()
    delta = ordered_product()
    assert not differential_sum(delta)
    x = norm5(insert(g,delta,0))
    dx = differential_sum(x)
    assert dx == norm5(insert(c,delta,0))
    expected = Counter(insert(c,delta,0))
    expected.subtract(insert(c,delta,1))
    expected.update(insert(c,delta,2))
    expected.subtract(insert(delta,c,0))
    expected.subtract(insert(delta,c,1))
    assert dx == {k:v for k,v in expected.items() if v}
    print("integral supports X, dX",len(x),len(dx),
          "largest coefficients",max(map(abs,x.values())),max(map(abs,dx.values())))
    return len(x),len(dx)


def cells(p,r,t):
    groups = defaultdict(list)
    for word in product(range(12),repeat=p):
        if sum(STAGE[i] for i in word)==t: groups[weight(word)].append(word)
    ans=defaultdict(list)
    for w,words in groups.items():
        for J in combinations(range(10),r):
            v=tuple(i-j for i,j in zip(w,weight(J)))
            if dominant(v):
                ans[v].extend((a,J) for a in words)
    return ans

def rank(src,dst):
    idx={x:i for i,x in enumerate(dst)}
    piv={}
    for x in src:
        v=0
        for y,c in differential(*x):
            if c%2:
                v ^= 1<<idx[y]
        while v:
            j=v.bit_length()
            if j not in piv:
                piv[j]=v
                break
            v ^= piv[j]
    return len(piv)

def test(p):
    a,b,c=[cells(p,r,p+3-r) for r in (1,2,3)]
    z=l=h=0
    for wt,md in sorted(b.items()):
        r=rank(a[wt],md)
        s=rank(md,c[wt])
        z+=len(md)
        assert len(md)==r+s
        l+=r
        h+=s
    print("K mod 2",(p,2,p+1),"weights, dimensions, ranks",len(b),z,l,h)
    return len(b),z


if __name__ == "__main__":
    assert [vanishing(a) for a in (1,2,3,4)] == [(3,14),(5,112),(10,2022),(15,14788)]
    assert check_formula() == (28565,7505)
    assert [test(a) for a in range(1,6)] == [(2,6),(3,34),(7,669),(10,4040),(17,63650)]
