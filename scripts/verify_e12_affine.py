#!/usr/bin/env python3
"""Integral lattice, elliptic period and Jacobi input checks, independent of the Borcherds product."""
from fractions import Fraction
from math import factorial
from sympy import Matrix, eye, zeros

# g0,...,g6,d,e,h
A = -2*eye(10)
for i,j in [(i,i+1) for i in range(6)]+[(0,7),(7,8),(0,9)]:
    A[i,j] = A[j,i] = 1
weights = A.inv()
v = weights[:,6]
assert list(v) == [6,5,4,3,2,1,0,4,2,3]
u = v+eye(10)[:,6]
w = weights*Matrix([1]*10)
B = Matrix.hstack(u,v,*(eye(10)[:,i] for i in [0,1,2,3,4,7,8,9]))
G = B.T*A*B
assert abs(B.det())==1 and G[:2,:2]==Matrix([[0,1],[1,0]]) and G[:2,2:]==zeros(2,8)
E = -G[2:,2:]
rho = E.inv()*Matrix([1]*8)
assert w == 30*u+31*v-B[:,2:]*rho and (rho.T*E*rho)[0]==620
assert abs(A.det())==1
# Reflections leave no integral translation parameter, even in small characteristic.
blocks=[]
for i in range(10):
    reflection=eye(10)+eye(10)[:,i]*A[i,:]
    assert reflection.T*A*reflection==A
    blocks.append((reflection-eye(10))[i,:])
assert Matrix.vstack(*blocks)==A
todo=[tuple(eye(8)[:,i]) for i in range(8)]
roots=set(todo)
while todo:
    r=Matrix(todo.pop())
    for i in range(8):
        s=tuple(r-eye(8)[:,i]*(E*r)[i])
        if s not in roots:
            todo.append(s)
            roots.add(s)
pos=[Matrix(r) for r in roots if min(r)>=0]
assert len(pos)==120 and len(roots)==240
assert sum(pos,zeros(8,1))==2*rho
assert sum((r*r.T*E for r in pos),zeros(8,8))==30*eye(8)
print("v =",list(v),"Jacobi orders (30,31), 120 positive roots, index 30")

def mul(a,b):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(N+1)]

def H(n):
    return sum((Fraction(1,i) for i in range(1,n+1)),Fraction())

N=20
f=[factorial(6*i)//(factorial(3*i)*factorial(2*i)*factorial(i)) for i in range(N+1)]
P=[f[i]*(6*H(6*i)-3*H(3*i)-2*H(2*i)-H(i)) for i in range(N+1)]
q=[1]
for i in range(1,N+1):
    P[i]-=sum(f[j]*P[i-j] for j in range(1,i+1))
    q.append(sum(j*P[j]*q[i-j] for j in range(1,i+1))/i)
assert all(a.denominator==1 for a in q)
assert q[:3]==[1,312,107604]
theta=[int(i==0)+i*P[i] for i in range(N+1)]
assert mul(mul(mul(f,f),theta),[1,-432]+[0]*(N-1))==[1]+[0]*N
print("q_E/t =",[int(a) for a in q[:5]],"Wronskian through",N)

def divsum(n,k):
    return sum(i**k for i in range(1,n+1) if n%i==0)
E4=[1]+[240*divsum(i,3) for i in range(1,N+1)]
parts=[1]
for n in range(1,N+1):
    a=24*sum(divsum(i,1)*parts[n-i] for i in range(1,n+1))
    assert a%n==0
    parts.append(a//n)
b=mul(parts,mul(E4,E4))
# Log derivative of E4^2/Delta from Ramanujan.
E6=[1]+[-504*divsum(i,5) for i in range(1,N+1)]
E2=[1]+[-24*divsum(i,1) for i in range(1,N+1)]
assert mul(E4,[3*(i-1)*b[i] for i in range(N+1)])==mul([-x-2*y for x,y in zip(mul(E2,E4),E6)],b)
assert b[:3]==[1,504,73764]
print("b(-1)...b(4) =",b[:6])
