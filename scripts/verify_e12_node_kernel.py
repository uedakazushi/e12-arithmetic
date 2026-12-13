#!/usr/bin/env python3
"""一節点の対応の局所式と標数二の三節点例の有限検算。"""
from itertools import product

import sympy as sp


def check_incidence():
    x, y, t, v, w, d = sp.symbols("X Y t v w d")
    # Z-r = X*t on the first chart, Z-r = Y*w on the opposite second chart.
    first_y = t*(x*t+d)
    same = x*(v-t)-d
    mixed = x*(1-w*t)-w*d
    assert sp.expand(v*(x*v-d)-first_y-(v+t)*same) == 0
    assert sp.expand((x*t-w*first_y)-t*mixed) == 0
    assert sp.expand(x-w*(w*first_y+d)-(1+w*t)*mixed) == 0
    assert sp.expand(x-w*(w*y+d)-mixed-w*(x*t-w*y)) == 0
    assert sp.expand(same.subs(d, 0) - x*(-t+v)) == 0
    assert sp.expand(mixed.subs(d, 0) - x*(1-w*t)) == 0
    a = sp.symbols("a0:11")
    b = sp.symbols("b0:11")
    difference = sum(b[i]*t**(-i)-a[i]*t**(i+2) for i in range(11))-d*t
    assert sp.expand(difference).coeff(t,1) == -d
    print("graph charts: integral identities OK; Laurent obstruction -d")


def check_cover():
    r = sp.symbols("r0:3")
    b = sp.symbols("b0:3")
    c = sp.symbols("c0:3")
    delta = sp.prod(2*x+y for x,y in zip(r,b))
    norm = sp.prod(y**2-4*z for y,z in zip(b,c))
    h = sp.prod(b)
    theta = sp.expand((h+delta)/2)
    assert sp.Poly(theta, *r, *b).domain == sp.ZZ
    assert sp.Poly(sp.expand((h**2-norm)/4), *b, *c).domain == sp.ZZ
    eliminate = {z:-x**2-y*x for x,y,z in zip(r,b,c)}
    assert sp.expand(delta**2-norm.subs(eliminate)) == 0
    assert sp.expand((theta**2-h*theta+(h**2-norm)/4).subs(eliminate)) == 0
    images = []
    for eps in product(range(2),repeat=3):
        sigma = {r[i]:-b[i]-r[i] for i in range(3) if eps[i]}
        transformed = sp.expand(theta.xreplace(sigma))
        images.append(transformed)
        assert sp.expand(transformed-(theta if sum(eps)%2==0 else h-theta)) == 0
    assert len(set(images)) == 2
    print("three root pairs: 8 orders, 2 orientation values, integral norm OK")


# F4 = F2[a]/(a^2+a+1), represented by coefficients in bits 0 and 1.
def mul(x,y):
    p = ((y&1)*x) ^ ((y>>1)*(x<<1))
    return p ^ (7 if p & 4 else 0)


def power(x,n):
    r = 1
    for _ in range(n):
        r = mul(r,x)
    return r


def rank(matrix):
    m = [list(row) for row in matrix]
    k = 0
    for j in range(len(m[0])):
        pivot = next((i for i in range(k,len(m)) if m[i][j]),None)
        if pivot is None:
            continue
        m[k],m[pivot] = m[pivot],m[k]
        inv = power(m[k][j],2)
        m[k] = [mul(inv,v) for v in m[k]]
        for i in range(k+1,len(m)):
            m[i] = [x^mul(m[i][j],y) for x,y in zip(m[i],m[k])]
        k += 1
    return k


def check_f4():
    field = range(4)
    assert all(power(x,3)==1 for x in range(1,4))
    a = 2
    last = power(a,2)
    def cubic(x):
        return mul(mul(x,x^1),x^a)
    nodes = []
    for x,y,z in product(field,repeat=3):
        dx = power(cubic(x),2)
        dy = z^power(y,2)
        dz = y
        f = power(z,2)^mul(y,z)^power(y,3)^mul(dx,x^last)
        if (f,dx,dy,dz)==(0,0,0,0):
            nodes.append((x,y,z))
            # The radical of the Hessian is the x axis.
            dcubic = power(x,2)^a
            assert mul(power(dcubic,2),x^last)
    assert nodes == [(0,0,0),(1,0,0),(a,0,0)]
    matrix = []
    for x,_,_ in nodes:
        matrix.append([power(x,j) for j in range(7)])
        matrix.append([power(x,j-1) if j%2 else 0 for j in range(7)])
    assert rank(matrix)==6
    print("F4: 3 nodes; all tangent cones smooth; Tjurina image rank 6")


if __name__ == "__main__":
    check_incidence()
    check_cover()
    check_f4()
