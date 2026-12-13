#!/usr/bin/env python3
"""内部 A 型の局所係数と順序付き根の交叉を検算する。"""

from collections import Counter
from itertools import permutations
from math import comb, factorial

import sympy as sp


def check_coefficients():
    x, y, z = sp.symbols("x y z")
    basis = ([x**j for j in range(7)] + [x**j*y for j in range(5)]
             + [x**j*z for j in range(4)] + [x**j*y**2 for j in range(3)]
             + [x**j*y*z for j in range(2)])
    assert len(set(basis)) == 21
    # The ideals are the equation and all three derivatives.
    for p, rhs, q in [(2, x**7, 6), (3, x**3+x**7, 3)]:
        f = z**2+y*z-y**3-rhs
        g = sp.groebner([f]+[f.diff(s) for s in (x,y,z)], z,y,x, modulus=p)
        assert list(g) == [z,y,x**q]
        rows = [sp.Poly(g.reduce(a)[1],x,modulus=p) for a in basis]
        assert [v.as_expr() for v in rows[:q]] == [x**j for j in range(q)]
        print(f"p={p}: critical quotient k[x]/x^{q}, coefficient rank {q}")
    for n in range(2,12):
        for p in (0,2,3,5,7,11,13):
            q = n if p and n%p==0 else n-1
            for m in range(8,q+1):
                d = m-8
                assert 2*d+4 < m and d+6 < m
                if p in (2,3):
                    assert d <= 2 and 2*d+5 < m


def check_charts_and_group():
    x, v, r, s = sp.symbols("u v r s")
    z = r + x*v
    next_u, next_v = 1/v, v*(x*v+r-s)
    assert sp.cancel(s+next_u*next_v-z)==0
    assert sp.cancel(next_u*(z-r)-x)==0
    assert sp.expand(v*(z-s)-next_v)==0
    for n in range(2,12):
        gram = sp.Matrix(n-1,n-1,lambda i,j: -2 if i==j else int(abs(i-j)==1))
        assert gram.det()==(-1)**(n-1)*n
        delta = sp.Matrix(n,n-1,lambda i,j: int(i==j)-int(i==j+1))
        assert -delta.T*delta==gram
        reflections=[]
        for i in range(n-1):
            a = sp.eye(n-1)+sp.eye(n-1)[:,i]*gram[i,:]
            t = sp.eye(n)
            t.row_swap(i,i+1)
            assert delta*a == t*delta
            for j,b in enumerate(reflections):
                assert (a*b*a == b*a*b) if i==j+1 else (a*b == b*a)
            reflections.append(a)
        for i in range(n):
            for j in range(i+1,n):
                c = sp.Matrix([int(i<=h<j) for h in range(n-1)])
                assert (c.T*gram*c)[0] == -2
    print("n=2..11: charts, integral root matrices, braid relations OK")


def partitions(n):
    if n==0:
        yield ()
        return
    for part in partitions(n-1):
        yield part+((n-1,),)
        for i,block in enumerate(part):
            yield part[:i]+(block+(n-1,),)+part[i+1:]


def check_strata():
    total=0
    for n in range(2,8):
        identity=sp.eye(n)
        for part in partitions(n):
            total+=1
            rows=[]
            extra=0
            for block in part:
                root=block[0]
                for i in block[1:]:
                    rows.append(identity[i,:]-identity[root,:])
                    for j in block[1:]:
                        if j<i:
                            extra+=1
                            assert rows[-1]-(identity[j,:]-identity[root,:]) == (
                                identity[i,:]-identity[j,:])
            assert sum(comb(len(b),2) for b in part)==len(rows)+extra
            rows.extend(identity[b[0],:] for b in part)
            assert abs(sp.Matrix.vstack(*rows).det())==1
    assert total==1154
    print("labelled partitions for 2..7 roots:",total)


def mul(a,b):
    # F_8, u^3+u+1=0
    result=0
    while b:
        if b&1:
            result ^= a
        a <<= 1
        if a&8:
            a ^= 11
        b >>= 1
    return result


def check_degree():
    images=Counter()
    for roots in permutations(range(1,8),3):
        # In characteristic 2 the singleton is 0 in the trace-free family.
        coeff=[0,1]
        for r in roots:
            q=mul(r,r)
            coeff=[mul(v,q)^w for v,w in zip(coeff+[0],[0]+coeff)]
        images[tuple(coeff)] += 1
    assert len(images)==35 and set(images.values())=={factorial(3)}
    a,b,c=sp.symbols('a b c')
    jac = sp.Matrix([a+b+c,a*b+b*c+a*c,a*b*c]).jacobian([a,b,c])
    assert sp.expand(jac.det()-(a-b)*(a-c)*(b-c))==0
    print("F8: 35 images with 6 orderings each; squared parameters give 2^3")
    print("cycle degree for (2,2,2,1):",factorial(3)*2**3)


if __name__ == "__main__":
    check_coefficients()
    check_charts_and_group()
    check_strata()
    check_degree()
