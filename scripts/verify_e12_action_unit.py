#!/usr/bin/env python3
"""Finite integer checks for the two open-closed homotopies and the HH unit."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement as cuts, product
from math import comb


def compositions(n, parts):
    if parts == 1:
        yield (n,)
    else:
        for val in range(n+1):
            for rest in compositions(n-val, parts-1):
                yield (val,) + rest


def word(a, b, ns):
    # x_0 stays distinguished. b_i is the insertion just after x_i.
    out = [("b", a)]*ns[0]
    for x in range(a+1,b+1):
        out += [("x", x)] + [("b", x)]*ns[x-a]
    return tuple(out)


def cut_test(s, h):
    left = Counter()
    for ns in compositions(h,s+1):
        whole = word(0,s,ns)
        for c in cuts(range(len(whole)+1),4):
            edges = (0,)+c+(len(whole),)
            left[tuple(whole[a:b] for a,b in zip(edges,edges[1:]))] += 1
    right = Counter()
    for c in cuts(range(s+1),4):
        edges = (0,)+c+(s,)
        for ns in compositions(h,s+5):
            five = tuple(word(a,b,ns[a+i:b+i+1])
                         for i,(a,b) in enumerate(zip(edges,edges[1:])))
            right[five] += 1
    assert left == right and max(left.values())==1
    assert len(left) == comb(s+4,4) * comb(s+h+4,h)
    return len(left)


def permutation(order, parity):
    assert sorted(order) == list(range(len(parity)))
    return sum(parity[i]*parity[j] for m,i in enumerate(order)
               for j in order[m+1:] if i>j) % 2


def sign_test(s):
    n = 0
    for c in cuts(range(s+1),4):
        j,k,l,m = c
        x = tuple(range(1,s+2))
        # Index 0 is the cochain. x[0] is the distinguished input.
        order = x[k+1:l+1]+(0,)+x[l+1:m+1]+x[m+1:]+x[:j+1]+x[j+1:k+1]
        for parity in product(range(2), repeat=s+2):
            a, b = parity[0], parity[1:]
            sign = (sum(b[k+1:])*sum(b[:k+1])+a*sum(b[k+1:l+1])) % 2
            assert permutation(order,parity) == sign
            n += 1
    # Relabeling the output n_- rather than d is an even cycle.
    assert permutation((1,2,0),(1,1,1))==0
    return n


def domain_test():
    for i in range(1, 100):
        t=F(i,100)
        rho=(1-t)/(1+t)
        for eps in (1,-1):
            w=lambda z: (1-eps*z)/(1+eps*z)
            assert rho/w(eps*t)==1
            for z in [F(0), F(2,5), F(-3,7)]:
                assert w(z)*w(-z)==1


# Matrix coefficients in Z/q[x,y]/(x^(r+1),y^(N+1)).  x denotes one external
# input, y a positive coefficient.  Degree 0 contains basis 0 and 1;
# degree 1 contains basis 2.  d maps 1 to 2.
def unit_test(q,r,N):
    def term(i,j,c=1,x=0,y=0):
        return {(i,j,x,y):c%q}
    def add(*ms):
        a=Counter()
        for m in ms: a.update(m)
        return {i:c%q for i,c in a.items() if c%q}
    def neg(m):
        return {i:-v for i,v in m.items()}
    def mul(a,b):
        out=Counter()
        for (i,j,x,y),c in a.items():
            for (k,l,z,w),v in b.items():
                if j==k and x+z<=r and y+w<=N:
                    out[i,l,x+z,y+w]+=c*v
        return add(out)
    one=add(*(term(i,i) for i in range(3)))
    d=term(2,1)
    dh=lambda h: add(mul(d,h),mul(h,d))
    h=add(term(0,2,3),term(1,2,1))
    b=add(h,term(1,2,1,x=1),term(0,2,-1,x=1),term(1,2,-1,y=1))
    f=add(one,dh(b))
    k=mul(f,b)
    assert dh(k)==add(mul(f,f),neg(f))
    p=add(f,neg(dh(h)))
    u=add(one,neg(p))
    inv=power=one
    for _ in range(r+N):
        power=mul(power,u)
        inv=add(inv,power)
    assert not mul(power,u)
    assert mul(p,inv)==mul(inv,p)==one
    k2=add(k,neg(mul(f,h)),neg(mul(h,f)),mul(h,dh(h)),h)
    g=add(h,mul(inv,k2))
    assert dh(g)==add(f,neg(one))
    assert mul(h,f)!=mul(f,h)


if __name__ == "__main__":
    domain_test()
    print("common real smoothing parameter checked at both ends at 99 positions")
    print("cut and insertion distributions",sum(cut_test(s,h) for s in range(6)
                                                    for h in range(4)))
    print("Koszul signs",sum(sign_test(s) for s in range(7)))
    for q,r,N in product((2,3,4,5,7,9,16,1009),range(1,6),range(1,5)):
        unit_test(q,r,N)
    print("160 filtered matrix homotopies OK")
