"""Check the fixed-pair specialization and two liftable Hasse coefficients.

Run beside verify_e12_so_ordinary.py with assertions enabled. All variables
of the fixed families remain symbolic, including the translation parameter.
"""
from sympy import GF
from sympy.polys.rings import ring


def fixed_pairs():
    names = "x r b0 b1 b2 d0 d1 d2 d3 d4 q0 q1 q2 q3 c0 c1 c2 c3 c4 c5 c6"
    data = ring(names, GF(2))
    R, x, r = data[:3]

    def poly(a):
        return sum(t*x**i for i, t in enumerate(a))

    B, D, q, C = (poly(data[i:j]) for i, j in
                  [(3, 6), (6, 11), (11, 15), (15, 22)])
    C += x**7
    q0 = data[11]

    def delta(f):
        return f.compose(x, x+r)+f

    def at_zero(f):
        return f.coeff_wrt(r, 0)

    p = delta(B) + x**2 + r*x
    H = delta(q) + (x+r)*p
    assert delta(p) == 0 and delta(H) == r*p
    F = delta(D)+p**2+H*x+r*q
    assert delta(F) == 0 and F.degree(x) <= 2
    assert at_zero(F) == 0
    J = F.exquo(r)
    G = delta(C)+p**3+(B+delta(B))*p**2+(D+delta(D))*p+q**2+H*q
    assert delta(G) == F*p
    assert G.degree(x) <= 6
    assert at_zero(G).coeff_wrt(x, 0) == q0**2

    # At r=0 and q(0)=0, the two parts recover every coefficient of D.
    l = poly(data[12:15])
    expected = D + l**2 + x**2*l + x**4 + B*x**2
    J0 = at_zero(J).coeff_wrt(q0, 0)
    G0 = at_zero(G).coeff_wrt(q0, 0)
    for i in range(5):
        row = G0.coeff_wrt(x, i+2) if i % 2 == 0 else J0.coeff_wrt(x, i-1)
        assert row == expected.coeff_wrt(x, i)
    print("Translation specialization: the six equations recover W_y at r=0")


def height_three():
    R, U, r, T, f, d, e, b, c, x = ring("U r T f d e b c x", GF(2))
    # Reduce in the order U, r, T using the three monic equations.
    def red(y):
        for m in [U**2+d*r+e*r**2+f*r**3, r**2+f*T, T**2]:
            y = y.rem(m)
        return y

    D = d*x + e*x**2 + f*x**3
    C = x**7 + c*x + b*x**3
    p = U + T*x**2
    D1 = D.compose(x, x+r)+p**2
    C1 = C.compose(x, x+r)+p**3+D.compose(x, x+r)*p
    a, h, j, k = d+f*r**2, e+f*r, b+f*U+d*T, c+b*r**2+(d+f*r**2)*U
    assert red(D1+a*x+h*x**2+f*x**3) == 0
    for w, value in [(7, 1), (5, 0), (3, j), (1, k)]:
        assert red(C1.coeff_wrt(x, w)+value) == 0

    def invariants(d, e, b, c):
        return [f*d+e**2, b**2+f*d*e, f**3*(f*c+d*b)+d**2*e**2, e**4]

    assert all(red(x+y) == 0 for x, y in
               zip(invariants(a, h, j, k), invariants(d, e, b, c)))
    assert red(j**4+b**4) == f**5*d**2*T
    assert red(j**8+b**8) == 0
    print("Reduced slice: rank-eight relation of exponent three OK")


def hasse_coefficients():
    from verify_e12_so_ordinary import P, memo, g, h

    def mul(a, b):
        out = set()
        for x in a:
            out ^= {x+y for y in b}
        return out

    def reduce_row(q, rows):
        while q and max(q) in rows:
            q ^= rows[max(q)]
        return q

    # The g_0 slot is the most significant digit. Lucas' criterion gives
    # [t^j](g_0 + t)^m over F_2 by checking the binary digits of m.
    def hasse(j):
        return {m-j*g[0] for m in P if (m//g[0]) & j == j}

    assert max(m//g[0] for m in P) == 5
    assert hasse(5) == {h}
    assert not reduce_row(hasse(5), memo[42])
    print("Top Hasse coefficient: h on u=1, lifts in weight 42")

    rows = {}
    for w in range(52, 85, 2):
        rows = {}
        for j in range(4, 51, 2):
            if w-j < 4:
                continue
            for a in memo[j].values():
                for b in memo[w-j].values():
                    v = reduce_row(mul(a, b), rows)
                    if v:
                        rows[max(v)] = v
        memo[w] = rows
    assert len(rows) == 360
    assert len(hasse(4)) == 9
    assert not reduce_row(hasse(4), rows)
    print("Fourth Hasse coefficient: 9 terms in the 360-dimensional product span")


if __name__ == "__main__":
    fixed_pairs()
    height_three()
    hasse_coefficients()
