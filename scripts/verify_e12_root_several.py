"""Check simultaneous deformation ranks from the affine Jacobian algebra.
Use Python with SymPy. No random choices or field extensions are needed.
"""
from itertools import product

from sympy import GF, Matrix, Poly, diff, groebner, symbols
from sympy.polys.matrices import DomainMatrix

x, y, z = symbols("x y z")
xyz = (z, y, x)
directions = [x**j * m for m, d in [(1, 6), (y, 4), (z, 3), (y**2, 2), (y*z, 1)]
              for j in range(d+1)]
assert len(directions) == 21


def deformation(p, f, extra=()):
    relations = [f, *(diff(f, v) for v in xyz), *extra]
    gb = groebner(relations, *xyz, modulus=p, order="lex")
    assert gb.is_zero_dimensional
    initial = [g.LM().exponents for g in gb.polys]
    bounds = [min(e[i] for e in initial if sum(e) == e[i]) for i in range(3)]
    normal = [a for a in product(*map(range, bounds))
              if not any(all(ai >= ei for ai, ei in zip(a, e)) for e in initial)]
    rows = []
    for direction in directions:
        reduced = Poly(gb.reduce(direction)[1], *xyz, modulus=p).as_dict()
        assert set(reduced).issubset(normal)
        rows.append([reduced.get(a, 0) for a in normal])
    rank = DomainMatrix.from_Matrix(Matrix(rows)).convert_to(GF(p)).rank()
    return len(normal), rank


def verify(p, name, rhs, relation, expected):
    # relation generates the direct sum of the socles for p | n.
    f = z**2 - y**3 - rhs
    q, r = deformation(p, f)
    u, v = deformation(p, f, [relation])
    assert (q, r, u, v) == (*expected, expected[-1]), (p, q, r, u, v)
    print(f"p={p:2} {name:10}  Q={q}, rank={r}, Q'={u}, rank'={v}, "
          f"adjacent rank={u-q+r}")


def main():
    # z=x^9 on x^12+x=0, and y=x^4 on x^6-x=0.
    verify(2, "12A1", x*y + x**7, z-x**9, (24, 17, 12))
    verify(3, "6A2", x**7 + x**2, (y-x**4)**2, (18, 14, 12))
    for b, name, u in [(1, "A2+2A4", 10), (2, "A2+A9", 11)]:
        h = Poly(4*x + 27*(x+b)**2, x, modulus=5)
        # Divide h^5 once by the reduced support, retain x=0.
        reduced = h.sqf_part()
        relation = x*(h**5).exquo(reduced).as_expr()
        verify(5, name, x**3*y + x**2*(x**5+b), relation, (12, 11, u))
    verify(7, "2A6", y + x**7, (4+27*x**2)**6, (14, 12, 12))
    verify(11, "A1+A10", x*y + x**7, x*(4+27*x)**10, (12, 11, 11))

    # Descending coefficient elimination for 3a'b-2ab' in the mixed case.
    a = symbols("a0:5")
    b = symbols("b0:7") + (1,)
    A = sum(ai*x**i for i, ai in enumerate(a))
    B = sum(bi*x**i for i, bi in enumerate(b))
    start = numerator = (3*diff(A, x)*B - 2*A*diff(B, x)).expand()
    for j in range(4, 0, -1):
        assert numerator.coeff(x, j+6) == (3*j-14)*a[j]
        assert (3*j-14) % 7 != 0
        numerator = numerator.subs(a[j], 0)
    assert numerator.coeff(x, 6) == -14*a[0]
    print("p=7 elimination ends at -14*a0, a0 a unit; total order=42")

    numerator = start
    for j in range(4, 1, -1):
        assert (3*j-14) % 11 != 0
        numerator = numerator.subs(a[j], 0)
    assert numerator.coeff(x, 7) == -11*a[1]
    assert [j for j in range(8) if (3-2*j) % 11 == 0] == [7]
    v, w = symbols("v w")
    assert (3*w*(2*v**3) - 2*(-3*v**2)*(-w*v)).expand() == 0
    print("p=11 elimination ends at -11*a1, a1 a unit; total order=56")


if __name__ == "__main__":
    main()
from sympy import symbols, diff
x,u,v = symbols("x u v")
b0,b1,b2,b3,b4,b5,b6 = bs = symbols("b0:7")
a = x**3+u*x+v
b = x**7 + sum(t*x**j for j,t in enumerate(bs))
d = (3*diff(a,x)*b - 2*a*diff(b,x)).expand()
assert d.coeff(x,1) == b1*u-4*b2*v
assert d.coeff(x,2) == 9*b0-b2*u-6*b3*v
assert d.coeff(x,3) == 7*b1-3*b3*u-8*b4*v
for i in (8,7,6,5,3,2):
    assert d.coeff(x,i).coeff(bs[i-2]) % 5
    assert d.coeff(x,i).subs({u:0,v:0,bs[i-2]:0}) == 0
print("p=5 elimination coefficients verified")
