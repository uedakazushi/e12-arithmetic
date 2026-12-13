"""標数三で一つの A10 を持つ係数点。"""
import sympy as sp

x, y, z = sp.symbols("x y z")
a, b, c = 1+x**2, x**3*(x-1), x**6*(x+1)
f = z**2-y**3-a*y**2-b*y-c
numerator = sp.Poly(b**3 - a**2*b**2 + a**3*c, x, modulus=3)
assert numerator == sp.Poly(x**11*(x**2+x-1),x,modulus=3)
assert sp.gcd(sp.Poly(a,x,modulus=3),sp.Poly(b,x,modulus=3)).degree()==0
g = sp.groebner([f]+[f.diff(s) for s in (x,y,z)],z,y,x,modulus=3)
print("critical quotient:",list(g))
assert g.reduce(x**10)[1]==0 and g.reduce(x**9)[1]!=0
basis = ([x**j for j in range(7)] + [x**j*y for j in range(5)]
         + [x**j*z for j in range(4)] + [x**j*y**2 for j in range(3)]
         + [x**j*y*z for j in range(2)])
m = sp.Matrix([[g.reduce(t)[1].coeff(x,i) for i in range(10)] for t in basis])
pivot=[]
for i in range(m.rows):
    if not pivot or sp.polys.matrices.DomainMatrix.from_Matrix(m[pivot+[i],:]).convert_to(sp.GF(3)).rank()>len(pivot):
        pivot.append(i)
        if len(pivot)==10:
            break
assert len(pivot)==10 and int(m[pivot,:].det())%3
print("minor rows:",[basis[i] for i in pivot],"det mod 3:",int(m[pivot,:].det())%3)
