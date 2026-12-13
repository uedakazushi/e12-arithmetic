"""Exact integral and finite-ring checks for ams-ten-square.tex.

The noncommuting variables stand for maps of total bar complexes.
Finite-ring calculations use D=(Z/m)[t]/(t**length), including f-torsion.
"""
from itertools import product
from sympy import Matrix, eye, expand, symbols, zeros


def check_bar_matrices():
    d, b, e = symbols("d b e", commutative=False)
    f = symbols("f", commutative=True, nonzero=True)

    def reduce_d2(X):
        return X.applyfunc(lambda a: expand(a).subs(d**2, 0))

    def check(X):
        assert reduce_d2(X) == zeros(*X.shape), X

    h, g = b**2/f, (e*b-d*e)/f
    C = Matrix([[b, f], [-h, -b]])
    K = Matrix([[d, g, e], [0, b, f], [0, -h, -b]])
    u, v = Matrix([1, 0, 0]), Matrix([[f, -e, 0]])
    check(C*C)
    check(K*K)
    check(K*u-u*d)
    check(v*K-d*v)
    check(v*u-f*eye(1))
    # Explicit homotopy for the other composite.
    H = zeros(3)
    H[2, 1] = 1
    check(K*H+H*K-f*eye(3)+u*v)
    # Kernel of projection C -> P modulo f and its contraction.
    A = Matrix([[b, 1], [-f*h, -b]])
    S = Matrix([[0, 0], [1, 0]])
    check(A*S+S*A-eye(2))
    # Lift to the cone of multiplication by f on the diagonal.
    L = Matrix([[e, 0], [g, e]])
    Y = Matrix([[d, f], [0, -d]])
    check(Y*L-L*C)
    print("two bar matrices, maps, homotopies, and Bockstein: OK")


def check_evaluation():
    # Ext(Q,Q)=Z[a]/a^2. The two factors act on P(Q)=Q+Q[-2].
    a = symbols("a")
    first = Matrix([[0, 0], [1, 0]])
    second = a*eye(2)
    H = second-first
    ev = Matrix([[1, a]])
    assert (ev*H).applyfunc(lambda x: x.subs(a**2, 0)) == zeros(1, 2)
    r, s = symbols("r s")
    arrow = Matrix([[r*a], [s]])
    assert (H*arrow).applyfunc(lambda x: x.subs(a**2, 0)) == Matrix([0, expand((s-r)*a)])
    assert (ev*arrow)[0].subs(s, r) == 2*r*a
    # Cancellation of the diagonal in the convolution uses a unimodular map.
    transform = Matrix([[0, 1], [1, -1]])
    assert transform.det() == -1
    assert transform*Matrix([1, 1]) == Matrix([1, 0])
    print("spherical convolution, evaluated kernel, and factor two: OK")


def check_ring(m, length, poly):
    D = list(product(range(m), repeat=length))
    f = tuple((list(poly)+[0]*length)[:length])
    f = tuple(x % m for x in f)
    zero = (0,)*length

    def times_f(x):
        return tuple(sum(f[j]*x[i-j] for j in range(i+1)) % m for i in range(length))

    def diff(r, s):
        return tuple((2*x-y) % m for x, y in zip(r, times_f(s)))

    fD = {times_f(t) for t in D}
    f2D = {times_f(t) for t in fD}
    colon = {r for r in D if tuple(2*x % m for x in r) in fD}
    inverse = {}
    image = set()
    for r, s in product(D, D):
        d = diff(r, s)
        image.add(d)
        if d == zero:
            inverse[r, s] = times_f(r)
    J = set(inverse.values())
    assert J == {times_f(r) for r in colon}
    assert len(inverse)*len(image) == len(D)**2
    assert f2D <= J <= fD
    if m % 2:
        assert J == f2D
    if m == 2:
        assert J == fD
    return len(fD), len(f2D), len(J), len(inverse), len(D)//len(image)


def check_torsion():
    cases = [
        (2, 4, [0, 1]), (3, 3, [0, 1]), (4, 3, [0, 1]),
        (4, 3, [2, 1]), (4, 2, [0, 0, 1]), (8, 2, [2, 0]),
        (5, 2, [0, 1]), (7, 2, [0, 1]), (9, 2, [3, 1]),
    ]
    print("m, length, f -> |(f)|, |(f^2)|, |J2|, |Hom|, |Ext^1|")
    for c in cases:
        result = check_ring(*c)
        print(c, "->", result)
        if c == (4, 3, [0, 1]):
            assert result == (16, 4, 8, 128, 2)
        if c == (2, 4, [0, 1]):
            assert result == (8, 4, 8, 32, 2)


if __name__ == "__main__":
    check_bar_matrices()
    check_evaluation()
    check_torsion()
