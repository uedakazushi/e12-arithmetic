"""Integral checks of the curve extraction and the eleven-operation formula.
Requires sympy; no coefficient choices or random values.
"""
from itertools import product
from sympy import Matrix, eye, zeros, ones, diag, Rational
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix

arms = (7,3,2)
edges = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,7),(7,8),(0,9)]
J = -2*eye(10)
for i,j in edges:
    J[i,j] = J[j,i] = 1
H = Matrix([231,195,160,126,93,61,30,153,76,115])
assert J.det()==-1 and J*H==ones(10,1) and H.dot(J*H)==1240
assert Rational(H[0]**2,42) - 1240 == Rational(61,2)


def D(m):
    return Matrix([m]+[(n-k)*(m//n)+max(m%n-k,0)
                       for n in arms for k in range(1,n)])


assert D(42).dot(J*D(42))==42
assert D(85)-D(84)==eye(10)[:,0] and (J*D(85))[0]==0
for n in arms:
    for k in range(n):
        m = 43 - 42*k//n
        start = 1+sum(t-1 for t in arms if t>n)
        support = [0,*range(start,start+k)]
        assert D(m)-D(m-1)==Matrix([int(j in support) for j in range(10)])
        assert [(J*D(m))[j] for j in support] == [-1]+[0]*k
print("OK: 10 curve sheaves, 2 central degrees, H^2 and obstruction constant")


def line(y):
    return Matrix([1,y.dot(J*y)//2,*y])


divs = [zeros(10,1)]+[eye(10)[:,i] for i in range(10)] + [eye(10)[:,0]+eye(10)[:,1]]
lines = Matrix.hstack(*(line(y) for y in divs))
assert abs(lines.det())==1
chi = diag(Matrix([[2,1],[1,0]]),-J)
gram = lines.T*chi*lines
assert gram.det()==1
h0 = Matrix(12,12,lambda i,j: int(bool(min(divs[j]-divs[i])>=0)))
# All effective differences are 0, one curve, or a connected two-curve tree.
h1 = h0+h0.T-gram
assert min(h1)==0 and h1[1:11,1:11]==J+2*eye(10)
assert [i for i in range(12) if sum(h0.row(i))==12]==[0]
assert [i for i in range(12) if sum(h0.col(i))==4]==[11]
print("OK: 12 line classes unimodular, Hom^0 distinguishes source and corner, Hom^1 gives tree")

pair = diag(chi,eye(12))
Id = eye(24)
o,p,*e = (Id[:,i] for i in range(12))


def ij(x,y):
    return x*y.T*pair


def twist(x):
    return Id-ij(x,x)


q = Id-twist(o)
ds = [twist(x)*twist(x+p)-Id for x in e]
r = ds[0]*ds[1]
assert r==ij(p,p)
for i,j in product(range(10),repeat=2):
    assert ds[i]*ds[j]==J[i,j]*r
a = [d+r for d in ds]
P = q*r+r*q-2*r
Jinv = J.inv()
matrix_units = [q,r,q*r,r*q]
for i in range(10):
    matrix_units.extend([a[i]*q,a[i]*q*r,-q*a[i],-r*q*a[i]])
    for j in range(10):
        P += Jinv[i,j]*a[i]*q*a[j]
        matrix_units.append(-a[i]*q*a[j])
assert P==diag(eye(12),zeros(12))
assert set(map(tuple,matrix_units))=={tuple(ij(x,y)) for x,y in product([o,p,*e],repeat=2)}
print("OK: 100 ordered products, 144 integral rank-one maps, projector in rank 24")
for d in (2,3,5,7,11):
    for omitted in range(-1,11):
        m = Matrix.vstack(*(t[:12,:12] for i,t in enumerate([q,*ds]) if i!=omitted))
        assert DomainMatrix.from_Matrix(m).convert_to(GF(d)).rank()==(12 if omitted==-1 else 11)
print("OK: 11 fixed-action conditions and each omission over F_2,F_3,F_5,F_7,F_11")
