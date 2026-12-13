"""Finite coefficient slices at 2 and 3 and a nonreduced stabilizer.
Run with assertions enabled and SymPy 1.14. This verifies the polynomial
computations in the proof, not descent or the cohomological conclusions.
"""
from math import prod
from sympy import GF, Poly, expand, groebner, symbols
from sympy.polys.rings import ring


def compare_ideals(p, variables, a, b):
    left = groebner(a, *variables, modulus=p)
    right = groebner(b, *variables, modulus=p)
    assert left == right
    assert left.is_zero_dimensional


def check_series(removed, params, powers):
    t = symbols("t")
    basis = prod(sum(t**(i*w) for i in range(n)) for w, n in powers)
    lhs = prod(1-t**w for w in removed)
    rhs = basis * prod(1-t**w for w in params)
    assert Poly(lhs, t) == Poly(rhs, t)
    return int(basis.subs(t, 1))


def fibers():
    x, y, z, r = symbols("x y z r")
    p = symbols("p:3")
    s = symbols("s:2")
    q = symbols("q:4")
    P, S, Q = [sum(a*x**i for i, a in enumerate(v)) for v in (p, s, q)]
    f = expand((z+S*y+Q)**2 - (y+P)**3 - (x+r)**7)
    # For the first slice use all ten equations, including A2 and
    # both end coefficients of A4, before eliminating variables.
    data = {2: range(3), 1: (0, 4), 0: (0, 2, 4, 5, 6)}
    a = [f.coeff(z, 0).coeff(y, j).coeff(x, i)
         for j, indices in data.items() for i in indices]
    b = [p[0]-s[0]**2, p[1], p[2]-s[1]**2, r-q[3]**2,
         s[0]**4, s[1]**4, q[0]**2, q[1]**2, q[2]**2, q[3]**4]
    compare_ideals(2, [*p, r, *s, *q], a, b)
    degree = check_series(
        [14, 8, 2, 28, 4, 42, 30, 18, 12, 6],
        [14, 8, 2, 6, 7, 1, 21, 15, 9, 3],
        [(1, 4), (3, 4), (7, 4), (9, 2), (15, 2), (21, 2)])
    assert degree == 512
    print("characteristic 2 central fiber and Hilbert series:", degree)

    a = [expand((x+r)**7 + P**3).coeff(x, i) for i in (0, 3, 4, 6)]
    b = [r+p[2]**3, p[0]**3, p[1]**3, p[2]**9]
    compare_ideals(3, [r, *p], a, b)
    degree = check_series([42, 24, 18, 6], [6, 14, 8, 2],
                          [(14, 3), (8, 3), (2, 9)])
    assert degree == 81
    orbit_sum = sum(P.subs(x, x+i*r) for i in range(3))
    assert Poly(orbit_sum + p[2]*r**2, x, r, *p, modulus=3).is_zero
    print("characteristic 3 central fiber, Hilbert series, orbit sum:", degree)


def infinitesimal_stabilizer():
    # Coefficients a_i,b_i span J/J^2, eps spans J^2. Compute over the
    # full coefficient ring of W_0, using the relation a_i b_j = m_ij eps.
    names = "x y z B0 B1 B2 D0 D1 D2 D3 D4 C0 C1 C2 C3 C4 C5 C6"
    data = ring(names + " " + " ".join(f"{v}{i}" for v in "ab" for i in range(6))
                + " eps", GF(2))
    R, x, y, z = data[:4]
    a, b, eps = data[-13:-7], data[-7:-1], data[-1]

    def poly(coefficients):
        return sum(c*x**i for i, c in enumerate(coefficients))

    B, D, C = poly(data[4:7]), poly(data[7:12]), x**7 + poly(data[12:19])
    e = (R.one, x, x**2, x**3, y, x*y)
    rhs = C.diff(x) + B.diff(x)*D + D.diff(x)*y
    rhs.strip_zero()  # formal differentiation may leave explicit zero coefficients
    matrix = {}
    for i in range(7):
        matrix[min(i, 3), max(0, i-3)] = rhs.coeff_wrt(y, 0).coeff_wrt(x, i)
    for i in range(3):
        matrix[i, 4] = rhs.coeff_wrt(y, 1).coeff_wrt(x, i)
    assert sum(c*e[i]*e[j] for (i, j), c in matrix.items()) == rhs

    def reduce_algebra(f):
        out = R.zero
        for m, c in f.items():
            w = sum(m[-13:-1]) + 2*m[-1]
            if w < 2 or (w == 2 and m[-1]):
                out += R.term_new(m, c)
            elif w == 2 and sum(m[-13:-7]) == sum(m[-7:-1]) == 1:
                ij = (m[-13:-7].index(1), m[-7:-1].index(1))
                out += R.term_new(m[:-13]+(0,)*13, c)*matrix.get(ij, 0)*eps
        return out

    S = sum(v*w for v, w in zip(a, e))
    T = S + sum(v*w for v, w in zip(b, e))
    s, q = S.coeff_wrt(y, 1), S.coeff_wrt(y, 0)
    V, H = T.coeff_wrt(y, 1), T.coeff_wrt(y, 0)
    assert reduce_algebra(S*T) == eps*rhs
    p = reduce_algebra(B.diff(x)*eps + V*s)
    f = z**2 + T*z + y**3 + B*y**2 + D*y + C
    moved = f.compose({x: x+eps, y: y+p, z: z+s*y+q})
    assert reduce_algebra(moved-f) == 0
    assert reduce_algebra(eps) != 0
    print("nonzero infinitesimal x-translation over the full W_0: OK")


if __name__ == "__main__":
    fibers()
    infinitesimal_stabilizer()
