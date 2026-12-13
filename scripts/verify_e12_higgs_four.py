"""Finite checks for the two-form comparison (standard library only).

Check graded cyclic/bar identities, Tate orbits, and the Pfaffian
null-homotopy as a polynomial identity over F_2, not just pointwise.
"""
from collections import Counter
from itertools import product, combinations


def lin(terms):
    out = Counter()
    for key, c in terms:
        out[key] += c
    return {k:v for k, v in out.items() if v}


def app(op, u):
    return lin((v, c*d) for w, c in u.items() for v, d in op(w))


def sign(x):
    return (-1)**(x % 2)


def rotate(w, i):
    u, v = w[:i], w[i:]
    return v+u, sign(sum(p for p,_ in u)*sum(p for p,_ in v))


def one_minus(w):
    yield w, 1
    a, b = rotate(w, len(w)-1)
    yield a, -b


def norm(w):
    for i in range(len(w)):
        yield rotate(w, i)


def block(w, shift=0):
    return (sum(p for p,_ in w)+shift) % 2, sum((x for _, x in w), ())


def bar(w):
    for i in range(len(w)-1):
        yield (w[:i]+(block(w[i:i+2],1),)+w[i+2:],
               sign(sum(p for p,_ in w[:i])))


def hoch(w):
    yield from bar(w)
    if len(w) >= 2:
        a, b = rotate(w, len(w)-1)
        yield (block(a[:2],1),)+a[2:], b


def partitions(w):
    for cut in product([False,True], repeat=len(w)-1):
        pos = [0]+[i+1 for i,b in enumerate(cut) if b]+[len(w)]
        yield tuple(block(w[i:j]) for i,j in zip(pos,pos[1:])), 1


def cyclic_partitions(w):
    for i in range(len(w)):
        a, b = rotate(w, i)
        for v,_ in partitions(a):
            if w[0][1][0] in v[0][1]:
                yield v,b


def cyclic_checks():
    count = 0
    for n in range(1,7):
        for p in product([0,1], repeat=n):
            w = {tuple((x,(i,)) for i,x in enumerate(p)):1}
            assert app(hoch,app(one_minus,w)) == app(one_minus,app(bar,w))
            assert app(bar,app(norm,w)) == app(norm,app(hoch,w))
            assert app(one_minus,app(partitions,w)) == app(cyclic_partitions,app(one_minus,w))
            assert app(partitions,app(norm,w)) == app(norm,app(cyclic_partitions,w))
            count += 1
    print('graded bar, Hochschild and partitions:', count, 'parity words')


def orbit_checks():
    # 20 letters of level 1 plus e and f of levels 2 and 0.
    weight = (1,)*20+(2,0)
    orbits = Counter()
    for w in product(range(22), repeat=4):
        s = sum(weight[i] for i in w)
        if not 4 <= s <= 6:
            continue
        cyc = {w[i:]+w[:i] for i in range(4)}
        if w == min(cyc):
            orbits[s,len(cyc)] += 1
    assert orbits[4,1] == 20 and orbits[6,1] == 0
    assert orbits[5,1] == orbits[5,2] == 0
    assert orbits[6,2] > 0
    print('orbits indexed by (level, period):', sorted(orbits.items()))
    # Independent monomials in the final polarization argument.
    assert len({tuple(sorted((i,)*4+(j,))) for i,j in product(range(20),repeat=2)}) == 400


def times(a,b):
    ab=set()
    for i,x in a:
        for j,y in b:
            if not i & j:
                ab ^= {(i|j,tuple(sorted(x+y)))}
    return ab


def divided_square(a):
    out=set()
    for x,y in combinations(a,2):
        out ^= times({x},{y})
    return out


def pfaffian():
    # A basis of rank four. Monomials keep repeated polynomial variables.
    def generic(name,k):
        return {(i,((name,i),)) for i in range(16) if i.bit_count()==k}
    a,c = [generic(name,1) for name in 'ac']
    u,v = [generic(name,2) for name in 'uv']
    r,s = [generic(name,3) for name in 'rs']
    def primitive(x,y,z):
        return times(x,z)^divided_square(y)
    def border(x,y,z):
        return primitive(a,u,r)^primitive(c,v,s)^primitive(x,y,z)
    assert not divided_square(times(a,c))
    lhs = border(a^c, u^v^times(a,c), r^s^times(a,v)^times(u,c))
    rhs = times(a,s)^times(r,c)^times(u,v)
    assert lhs == rhs and len(rhs) == 14
    print('Pfaffian homotopy over F_2 with 28 variables:',len(rhs),'terms after reduction')


if __name__=='__main__':
    cyclic_checks()
    orbit_checks()
    pfaffian()
