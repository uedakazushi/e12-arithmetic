"""Exact checks for the ten-object orthogonality and the square -6 example."""
from sympy import Matrix, Poly, groebner, symbols


def monomials(m):
    # In (w,x) all spaces needed have weights <=12.
    return [(m-6*i, i) for i in range(m//6+1)]


def check_orthogonality():
    h = [len(monomials(m)) for m in range(13)]
    assert h == [1]*6 + [2]*6 + [3]
    v = [3-h[12-j] for j in range(12)]
    assert v == [0]+[1]*6+[2]*5
    kernels = {}
    for j in range(1, 12):
        shifted = {(e+1, f) for e, f in monomials(12-j)}
        quotient = set(monomials(13-j))-shifted
        assert len(quotient) == v[j]-v[j-1]
        if quotient:
            kernels[j] = quotient
    assert kernels == {1: {(0, 2)}, 7: {(0, 1)}}
    assert {(e, f+1) for e, f in kernels[7]} == kernels[1]
    # Arbitrary monic cubic, so the pairing check also includes bad reductions.
    x, u, v0, t = symbols("x u v t")
    cubic = Poly(x**3+u*x**2+v0*x+t, x, domain="ZZ[u,v,t]")

    def trace(n):
        return Poly(x**n, x, domain=cubic.domain).rem(cubic).nth(2)

    assert Matrix(3, 3, lambda i, j: trace(int(i+j))).det() == -1
    for j in range(1, 12):
        a, b = h[12-j], h[j-1]
        assert v[j] == b == 3-a
        assert all(trace(r+s) == 0 for r in range(a) for s in range(b))
        pairing = Matrix(b, 3-a, lambda r, s: trace(a+int(r+s)))
        assert pairing.det() == (-1)**(b*(b-1)//2)
    print("w-kernels at 1,7 and x isomorphism, 11 integral pairings: OK")


def check_lattice():
    H = Matrix(12, 12, lambda i, j: len(monomials(abs(int(i-j))))+int(i == j))
    assert H.det() == 1 and H[1:11, 1:11].det() == -4
    a = Matrix([0, -2, -1, 1, 2, 1, -1, 1, 2, 1, -1, -2])
    A = Matrix.hstack(a, Matrix(list(a)[::-1]))
    assert H*A == Matrix.eye(12)[:, [0, 11]]
    assert A.T*H*A == Matrix([[0, -2], [-2, 0]])
    assert Matrix.ones(1, 12)*A == Matrix([[1, 1]])
    # On Y, [V]=L1+L12-3[pt], and E has additional c1=lambda.
    V = Matrix.eye(12)[:, 0]+Matrix.eye(12)[:, 11]-3*H.inv()*Matrix.ones(12, 1)
    assert V == A*Matrix.ones(2, 1)
    assert (V.T*H*V)[0, 0] == -4
    assert -4+6 == 2
    print("ten-object discriminant -4, dual plane U(2), V and E: OK")


def check_section():
    x, y, z, c, d = symbols("x y z c d")
    W = z**2-y**3+(x+c)*(y-x**6)+d*(z-x**3*y)
    assert W.subs({y: x**6, z: x**9}).expand() == 0
    assert {i*6+j*14+k*21 for i, j, k in Poly(W, x, y, z).monoms()} <= set(range(43))
    # Eliminate y from the singularity conditions without dividing by 3.
    W0 = W.subs(d, 0)
    assert (W0.subs(z, 0)-W0.diff(y)*(y-x**6)-y**2*(2*y-3*x**6)).expand() == 0
    assert (W0.diff(x).subs(y, 3*x**6/2)-x**5*(x-12*(x+c))/2).expand() == 0
    assert (W0.diff(y).subs({y: 3*x**6/2, c: -11*x/12})-x*(1-81*x**11)/12).expand() == 0
    assert Poly(W.diff(z).subs(d, 1)-1, x, y, z, modulus=2).is_zero
    choices = {}
    for p in [0, 2, 3, 5, 7, 11, 13, 17, 19]:
        opts = {"modulus": p} if p else {"domain": "QQ"}
        for value in range(1, p or 2):
            G = W.subs({c: value, d: int(p == 2)})
            I = groebner([G]+[G.diff(q) for q in [x, y, z]], z, y, x, **opts)
            if list(I) == [1]:
                choices[p] = value
                break
        assert p in choices
    print("section and smooth examples (characteristic: c):", choices)


if __name__ == "__main__":
    check_orthogonality()
    check_lattice()
    check_section()
