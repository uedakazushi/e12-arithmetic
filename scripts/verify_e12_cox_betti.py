#!/usr/bin/env python3
"""節点の有限代数と原始格子上の十二反射を整数演算で確認する。"""
from functools import lru_cache
from itertools import product


def determinant(matrix):
    """Bareiss elimination."""
    m = [list(row) for row in matrix]
    sign, last = 1, 1
    for k in range(len(m)-1):
        j = next((i for i in range(k, len(m)) if m[i][k]), None)
        if j is None:
            return 0
        if j != k:
            m[k], m[j] = m[j], m[k]
            sign = -sign
        for i in range(k+1, len(m)):
            for j in range(k+1, len(m)):
                m[i][j], remainder = divmod(
                    m[k][k]*m[i][j]-m[i][k]*m[k][j], last)
                assert remainder == 0
        last = m[k][k]
    return sign*m[-1][-1]


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def mul(k,a):
    return tuple(k*x for x in a)


def critical(p, t):
    # G = 30x^7 + 76y^3 + 115z^2 + sum_{j=0}^6 x^j + y+y^2+z - t xyz
    terms = [(30,(7,0,0)), (76,(0,3,0)), (115,(0,0,2)), (-t,(1,1,1))]
    terms += [(1,(j,0,0)) for j in range(7)]
    terms += [(1,(0,1,0)), (1,(0,2,0)), (1,(0,0,1))]
    grad = []
    for i,leading in enumerate([210,228,230]):
        rem = [(d*m[i],tuple(x-(j==i) for j,x in enumerate(m)))
               for d,m in terms if m[i]]
        assert rem[0][0] == leading
        grad.append((rem[0][1],[(-c*pow(leading,-1,p)%p,n) for c,n in rem[1:]]))
    basis = list(product(range(6), range(2), range(1)))

    @lru_cache(None)
    def reduce_power(m):
        for lead, rem in grad:
            r = add(m,mul(-1,lead))
            if min(r)>=0:
                return combine(r,rem)
        return tuple(int(n==m) for n in basis)

    def combine(m, polynomial):
        v = (0,)*12
        for c,n in polynomial:
            v = add(v,mul(c,reduce_power(add(m,n))))
        return tuple(a%p for a in v)

    matrix = [combine(m,terms)[1:] for m in basis[1:]]
    minor = determinant(matrix)%p
    matrix[0],matrix[1] = matrix[1],matrix[0]
    pivots = []
    for i in range(len(matrix)):
        pivots.append(matrix[i][i])
        for j in range(i+1,len(matrix)):
            factor = -matrix[j][i]*pow(matrix[i][i],-1,p)
            matrix[j] = tuple(x%p for x in add(matrix[j],mul(factor,matrix[i])))
    return minor, pivots


def check_node():
    h = [[1330,-231,-231],[-231,458,-231],[-231,-231,230]]
    assert determinant(h) == 7766920
    minor, pivots = critical(13,231)
    assert minor == 9 and pivots == [4,12,11,2,9,12,10,11,9,7,9]
    print("Hessian det 7766920; Jacobian minor mod 13 =", minor, "pivots", pivots)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def matrix(function):
    return tuple(tuple(function(i,j) for j in range(12)) for i in range(12))


I = matrix(lambda i,j: int(i==j))
O = (0,)*12


def mv(h,x):
    return tuple(dot(row,x) for row in h)


def matmul(a,b):
    tr = tuple(zip(*b))
    return tuple(mv(tr,row) for row in a)


def compose(*factors):
    g = I
    for a in factors:
        g = matmul(g,a)
    return g


def minus(a,b):
    return matrix(lambda i,j:a[i][j]-b[i][j])


def reflection(h,u):
    # h is minus the Euler form.
    row = mv(h,u)
    return matrix(lambda i,j:I[i][j]+u[i]*row[j])


def check_grid():
    order = list(product(range(2),range(6)))
    euler = matrix(lambda i,j:sum(int(order[a][0]<=order[b][0] and
                                      order[a][1]<=order[b][1])
                                  for a,b in ((i,j),(j,i))))
    h = matrix(lambda i,j:-euler[i][j])
    w = compose(*(reflection(h,u) for u in I))
    coeff = [1,1,0,-1,-1,0,1,0,-1,-1,0,1,1]
    result = matrix(lambda i,j:0)
    for c in reversed(coeff):
        part = matmul(w,result)
        result = matrix(lambda i,j:part[i][j]+c*I[i][j])
    assert result == (O,)*12 and sum(coeff)==1
    assert compose(*([w]*42)) == I and determinant(minus(I,w)) == 1
    print("grid: Phi_42(W)=0 on marked part, Phi_42(1)=1, det(1-W)=1")


def check_roots():
    # e, f, C, C_71, ..., C_76, C_31, C_32, C_21
    edges = {(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(2,9),(9,10),(2,11)}
    h = matrix(lambda i,j: int((min(i,j),max(i,j)) in edges or i+j==1)
                          -2*int(i==j>=2))
    assert determinant(h) == 1
    e,f = I[:2]
    def pair(x,y):
        return dot(x,mv(h,y))
    def t(a,z):
        half = pair(z,z)//2
        return matrix(lambda i,j: I[i][j]+pair(a,I[j])*z[i]-
                      (pair(z,I[j])+half*pair(a,I[j]))*a[i])
    directions = [O,*I[2:],add(I[2],I[3])]
    roots = [mv(t(e,z),add(f,mul(-1,e))) for z in directions]
    assert abs(determinant(roots)) == 1
    for x,y in product(range(12),repeat=2):
        d = add(directions[x],mul(-1,directions[y]))
        assert pair(roots[x],roots[y]) == -2-pair(d,d)//2
    s = [reflection(h,v) for v in roots]
    translation = compose(s[1],s[2],s[1],s[11])
    assert translation == t(f,directions[-1])
    assert compose(s[0],translation,s[0]) == t(e,directions[-1])
    assert compose(s[1],translation,s[1]) == t(f,I[3])
    for i,j in edges:
        assert compose(s[i-1],t(f,I[j]),s[i-1],t(f,mul(-1,I[j]))) == t(f,I[i])
    r = [minus(v,I) for v in s]
    for i,j in product(range(12),repeat=2):
        if i*j:
            a = compose(r[i],r[0],r[j])
        elif i+j:
            a = minus((O,)*12,compose(r[i],r[j]))
        else:
            a = r[0]
        row = mv(h,roots[j])
        assert a == matrix(lambda k,l:roots[i][k]*row[l])
    print("roots: det =",determinant(roots),"; translation and 144 rank-one words OK")


if __name__ == "__main__":
    check_node()
    check_grid()
    check_roots()
