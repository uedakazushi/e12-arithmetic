"""F_2 linear checks of the obstruction group per Laurent index."""
from itertools import combinations, combinations_with_replacement
from math import comb

def rank(columns):
    pivots = {}
    for col in columns:
        while col:
            key = col.bit_length()
            if key not in pivots:
                pivots[key] = col
                break
            col ^= pivots[key]
    return len(pivots)

def check(w):
    n = 10
    # rho: V -> W projects onto first w basis vectors by a chosen splitting.
    pairs = list(combinations(range(w), 2))
    triples = list(combinations(range(w), 3))
    rdim = n * len(pairs)
    def test(i,j,l):
        def wedge(row,a,b):
            if a == b or a >= w or b >= w:
                return 0
            return 1 << (row*len(pairs)+pairs.index(tuple(sorted((a,b)))))
        values = (i,j,l)
        if i==j:
            return wedge(i,i,l), 1 << (i*w+l)
        theta = 0
        if len(set(values))==3 and max(values)<w:
            theta = 1 << (n*w + triples.index(tuple(sorted(values))))
        return wedge(i,j,l)^wedge(j,i,l), theta
    sym = [(i,j,l) for i,j in combinations_with_replacement(range(n),2) for l in range(w)]
    alt = [test(i,j,l)[0] for i,j,l in sym if i<j]
    r = [test(*v)[0] for v in sym]
    both = [test(*v)[0] | (test(*v)[1]<<rdim) for v in sym]
    assert rank(alt) == rdim - comb(w,3)
    assert rank(both)-rank(r) == n*w + comb(w,3)
    models = []
    for i in range(n):
        for l in range(w):
            a,b = test(i,i,l)
            if i!=l and i<w:
                t,u = test(i,l,i)
                a,b = a^t,b^u
            assert a==0
            models.append(b)
    for i,j,l in triples:
        a,b = test(i,j,l)
        c,d = test(j,l,i)
        e,f = test(l,i,j)
        assert a^c^e==0
        models.append(b^d^f)
    assert rank(models)==len(models)
    print(dict(w=w,alt=rank(alt),symmetric=rank(r),obstruction=rank(models),kernel=len(sym)-rank(both)))

if __name__ == '__main__':
    check(10)
    check(9)
