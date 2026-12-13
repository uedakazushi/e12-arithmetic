"""Signed cyclic integral checks for the three-form comparison.

Run alongside verify_e12_higgs_shuffle.py, whose hyperbolic basis, matrix
ordering and integral unit-column operations we use. No external modules.
"""
from collections import Counter
from verify_e12_higgs_shuffle import pieces, differential, column, divide, eliminate, E


def rotations(x, p):
    word, forms = x
    return [(word[j:] + word[:j], forms) for j in range(p)]


def orbit(x, p, sign):
    a = rotations(x, p)
    if x != min(a) or (sign < 0 and len(set(a)) % 2):
        return []
    return [(v, sign**j) for j,v in enumerate(a[:len(set(a))])]


def differential_sum(v):
    out = Counter()
    for x,c in v.items():
        for y,d in differential(*x):
            out[y] += c*d
    return {y:d for y,d in out.items() if d}


def transgression(w):
    # Signed invariant zero-forms alternating e and w.
    y = {((E,w,E,w),()):1, ((w,E,w,E),()):-1}
    dy = differential_sum(y)
    a = {x:c for x,c in dy.items() if x == min(rotations(x,4))}
    assert all(dy.get(z)==c*(-1)**i
               for x,c in a.items() for i,z in enumerate(rotations(x,4)))
    assert len(dy)==4*len(a)
    b = differential_sum(a)
    h = {}
    for x in {min(rotations(z,4)) for z in b}:
        u = rotations(x,4)
        n = len(set(u))
        c = 0
        for i in range(1,n):
            c = b.get(u[i],0)-c
            if c:
                h[u[i]] = c
        assert c==b.get(u[0],0)  # h(1-t)=b
    z = differential_sum(h)
    assert all(z.get(v)==c*(-1)**i
               for x,c in z.items() for i,v in enumerate(rotations(x,4)))
    print("transgression supports",len(y),len(a),len(h),len(z))
    return z


def reduce_by(v, piv):
    v = dict(v)
    for j,a in piv.items():
        c = v.get(j,0)
        if c:
            for k,x in a.items():
                v[k] = v.get(k,0)-c*x
    return {k:c for k,c in v.items() if c}


def signed(p, sign):
    left,right = [pieces(p,2+j,p-j) for j in (0,1)]
    total = [0]*4
    for weight,xs in sorted(right.items()):
        vx = [x for x in xs if orbit(x,p,sign)]
        idx = {x:i for i,x in enumerate(vx)}
        u = [orbit(x,p,sign) for x in left[weight] if orbit(x,p,sign)]
        cols = [column(((z,a*c) for x,a in col for z,c in differential(*x) if z in idx),idx)
                for col in u]
        piv = {}
        rem,_ = eliminate(cols,piv)
        n0 = len(piv)
        for i,n in enumerate((len(u),len(vx),n0,len(rem))):
            total[i] += n
        if rem:
            assert p==4 and weight in ((0,)*5,(2,0,0,0,0))
            print("torsion block",weight,len(u),len(vx),n0,len(rem))
            if weight[0]:
                assert (len(u),len(vx),n0,len(rem))==(400,364,265,9)
                v = {idx[x]:c for x,c in transgression(0).items() if x in idx}
                residue = reduce_by(v,piv)
                assert sum(c%2 for c in residue.values())==12
                print("transgression mod 2: 12 odd entries after unit pivots")
                g = 2
            else:
                assert (len(u),len(vx),n0,len(rem))==(1710,1680,1174,16)
                g = 6
            gens = divide(rem,g)
            if g==6:
                first = gens[0]
                assert not set(first).intersection(piv)
                odd = [i for i,c in first.items() if c%2]
                assert len(odd)==172 and min(odd)==22
                assert vx[22]==((0,1,3,11),(3,6,7))
                print("line coordinate: zero-indexed row 22",vx[22],"odd entries",len(odd))
            # Unit pivot modulo all ordinary columns, then compare
            # torsion in the signed fixed complex with the ordinary one.
            ix = {x:i for i,x in enumerate(xs)}
            co = [column(differential(*x),ix) for x in left[weight]]
            ordinary = {}
            excess,_ = eliminate(co,ordinary)
            ordinary_extra = ordinary.copy()
            twos,_ = eliminate(divide(excess,2),ordinary_extra)
            if twos:
                more,_ = eliminate(divide(twos,3),ordinary_extra)
                assert not more
            for v in gens:
                raw = column(((z,c*d) for i,c in v.items() for z,d in orbit(vx[i],p,sign)), ix)
                r = reduce_by(raw,ordinary)
                assert not any(c%2 for c in r.values())
            rem,_ = eliminate(gens,piv)
            assert not rem and len(piv)==n0+1
            print("one nonunit invariant factor",g,"2-part maps to zero")
    print("signed",p,sign,"blocks",len(right),"sizes, pivots, remaining",total)
    return total


def low(p,r,cohomology):
    left,middle,right = [pieces(p,r+j,p+2-r-j) for j in (-1,0,1)]
    sizes = [0,0]
    for weight,xs in sorted(middle.items()):
        a = {x:i for i,x in enumerate(xs)}
        b = {x:i+len(xs) for i,x in enumerate(right[weight])}
        cols = [column(differential(*x),a) for x in left[weight]]
        if cohomology:
            cols += [column(differential(*x),b) for x in xs]
        piv = {}
        rem,_ = eliminate(cols,piv)
        assert not rem
        if cohomology:
            assert len(piv)==len(xs)
        sizes[0] += len(xs)
        sizes[1] += len(piv)
    print("low",p,r,len(middle),sizes)
    return sizes


if __name__=='__main__':
    for p,n in enumerate((1,26,114,2016),1):
        sizes = low(p,1,True)
        assert sizes==[n,n]
    for p,expected in enumerate(([17,1],[229,25]),1):
        sizes = low(p,2,False)
        assert sizes==expected
    two = signed(2,1)
    four = signed(4,-1)
    assert two==[117,63,49,0] and four==[3533,3465,2446,25]
