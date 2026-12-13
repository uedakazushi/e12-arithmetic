"""Finite checks for the cap on ordinary words.

Exterior monomials are bit masks for 1,y,z,yz. A letter (i,j,v)
denotes E_ij v. Auxiliary bar and ordinary words use the same tuple
of real letters, with h=1-r and N=sum r^j in the two chosen bases.
The matrix check tests the varying contraction in the block identities.
No finite calculation here replaces transversality or compactness.
"""
from collections import Counter
from itertools import product
from sympy import Matrix, eye, symbols, zeros


def parity(a):
    return a[2].bit_count() - 1


def sign(d):
    return -1 if d % 2 else 1


def act(x, *ops):
    for op in ops:
        y = Counter()
        for w, c in x.items():
            for v, d in op(w):
                y[v] += c*d
        x = {v: d for v, d in y.items() if d}
    return x


def add(*xs):
    y = Counter()
    for x in xs:
        y.update(x)
    return {v: d for v, d in y.items() if d}


def rotate(w):
    return w[-1:] + w[:-1], sign(parity(w[-1]) * sum(map(parity, w[:-1])))


def h(w):
    yield w, 1
    v, s = rotate(w)
    yield v, -s


def norm(w):
    s = 1
    for _ in range(len(w)):
        yield w, s
        w, t = rotate(w)
        s *= t


def mu(a, c):
    i, j, v = a
    k, m, w = c
    if j != k or v & w:
        return
    s = sign(v.bit_count() + (v >> 1) * (w & 1))
    yield (i, m, v | w), s


def bar(w):
    for i in range(len(w)-1):
        for a, s in mu(w[i], w[i+1]):
            yield w[:i] + (a,) + w[i+2:], s*sign(sum(map(parity, w[:i])))


def b(w):
    for v, s in bar(w):
        yield v, -s
    if len(w) > 1:
        v, t = rotate(w)
        for a, s in mu(v[0], v[1]):
            yield (a,) + v[2:], -s*t


def unit(w):
    for i in (1, 2):
        yield ((i, i, 0),) + w, 1


def contract(w):
    yield from act({w: 1}, unit, bar, unit).items()


def circle(w):
    for v, s in act({w: 1}, norm, contract, h).items():
        yield v, -s


def check_word(w):
    x = {w: 1}
    assert not act(x, b, b)
    assert not act(x, bar, bar)
    assert not add(act(x, h, b), act(x, bar, h))
    assert not add(act(x, norm, bar), act(x, b, norm))
    assert not act(x, h, norm) and not act(x, norm, h)
    assert not act(x, contract, contract)
    assert add(act(x, contract, bar), act(x, bar, contract)) == x
    assert not add(act(x, b, circle), act(x, circle, b))
    assert not act(x, circle, circle)


def check_defect():
    a = (1, 2, 3)
    c = (2, 1, 3)
    d = (1, 1, 3)
    w = a, c, (1, 1, 1), (1, 1, 2)
    check_word(w)
    x = {w: 1}
    assert act(x, b) == {(a, c, d): 1}
    chi = (2, 2, 0), a, c, d
    defect = act(x, circle, b)[chi]
    correction = act(x, b, circle)[chi]
    assert abs(defect) == 1 and correction + defect == 0
    print("chi b B, chi B b =", defect, correction)


def blocks(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))


def same(x, y):
    assert (x-y).expand() == zeros(*x.shape)


def check_matrix():
    u, t = symbols("u t")
    A = Matrix([[t, t*t], [0, 2*t]])
    O, I = zeros(2), eye(2)
    Z, E = zeros(4), eye(4)
    d = blocks(O, O, I, O)
    h1 = blocks(O, O, I, O)
    N = blocks(O, O, I, O)
    D = blocks(Z, h1, u*N, d)

    def contraction(V):
        k = blocks(-V, I, -V*V, V)
        same(k*k, Z)
        same(k*d + d*k, E)
        p = E.row_join(-h1*k)
        j = E.col_join(-u*k*N)
        H = blocks(Z, Z, Z, k)
        dc = -u*h1*k*N
        same(p*D, dc*p)
        same(D*j, j*dc)
        same(p*j, E)
        same(j*p + H*D + D*H, eye(8))
        correction = u*p*j.diff(t)
        same(correction, u**2*h1*k*k.diff(t)*N)
        return p, j, H, dc, correction

    p0, j0, H0, d0, c0 = contraction(O)
    p1, j1, H1, d1, c1 = contraction(A)
    assert c1.expand() != Z and c0.expand() == Z
    f = p1*j0
    L = u*p1*(H1.diff(t)*j0+(H1-H0)*j0.diff(t))
    same(f*c0-u*f.diff(t)-c1*f, d1*L+L*d0)
    same(p1*(H1-H0)*j0, Z)
    # Arbitrary coboundary on the auxiliary complex, evaluated at J.
    q = Matrix([[1, 3, 5, 7, 2, 4, 6, 8]])
    o = q*D
    same(o*D, zeros(1, 8))
    same(o*j1*d1, zeros(1, 4))
    # Conjugated constant differential with a positive perturbation.
    s = blocks(I, A, O, Matrix([[1, t], [0, 1]]))
    dn = (s*d*s.inv()).expand()
    k0 = blocks(O, I, O, O)
    delta = dn-d
    k = k0*(E+delta*k0).inv()
    same(dn*k+k*dn,E)
    same(k*k,Z)
    assert k.diff(t).expand() != Z
    same(k.diff(t),-k*delta.diff(t)*k)
    same(k*k.diff(t),Z)
    print("block transfer, u^2 connection, positive perturbation: OK")


def check_completion():
    # Coefficients in t represented by (power, index).
    for q in range(16):
        image = Counter()
        for j in range(q+1):
            image[(j,j)] += 1
            image[(j+1,j+1)] -= 1
        assert {a:v for a,v in image.items() if v} == {(0,0):1,(q+1,q+1):-1}
    print("geometric series on completed direct sums through t^15: OK")


def main():
    for m in range(1, 5):
        for ds in product(range(4), repeat=m):
            check_word(tuple((1, 1, v) for v in ds))
    print("ordinary / bar mixed identities on 340 exterior words: OK")
    check_defect()
    check_matrix()
    check_completion()


if __name__ == "__main__":
    main()
