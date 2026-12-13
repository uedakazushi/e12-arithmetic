"""Check the short slice, four-jet equations and the non-eighth power.

Run beside verify_e12_so_ordinary.py with assertions enabled.  SymPy 1.14
is used only for the polynomial identities in check_short_slice.
"""
from collections import defaultdict
from itertools import combinations_with_replacement


def check_short_slice():
    from sympy import GF
    from sympy.polys.rings import ring

    # e = f*r. The auxiliary variable F represents 1/f.
    R, x, f, F, b, c, d, r = ring("x f F b c d r", GF(2))

    def reduce_f(P):
        out = R.zero
        for key, a in P.items():
            exps = list(key)
            k = min(key[1], key[2])
            exps[1] -= k
            exps[2] -= k
            out += R.term_new(tuple(exps), a)
        return out

    e = f*r
    D = d*x+e*x**2+f*x**3
    C = x**7+c*x+b*x**3
    L2 = r**2*F
    L0 = b*F+d*r**2*F**2
    p = L0+L2*x**2
    D1 = D.compose(x, x+r)
    D2 = D1+p**2
    C2 = C.compose(x, x+r)+p**3+D1*p  # q^2 changes only even coefficients.
    astar, dstar, jstar = d*r+L0**2, d+f*r**2, L2**2
    cstar = c+b*r**2+r**6+dstar*L0
    assert reduce_f(D2-astar-dstar*x-f*x**3-jstar*x**4) == 0
    C2 = reduce_f(C2-cstar*x-x**7)
    assert all(key[0] % 2 == 0 for key in C2)
    assert reduce_f(e**4-f**6*jstar) == 0
    assert reduce_f(b**2+f*d*e-f**2*astar-d**2*jstar) == 0
    assert reduce_f(f*c+d*b+d**2*e**2*F**3-f*cstar-dstar*r**4) == 0
    print("short slice: six independent square-root equations and generators OK")


def check_four_jets():
    # v = V0,V1,H0,...,H3; Y = B0,...,B2,D0,...,D4,C0,...,C6.
    v, y = range(6), range(15)
    pairs = list(combinations_with_replacement(v, 2))
    index = {}
    pivots = {}

    def var(*key):
        return 1 << index.setdefault(key, len(index))

    def equation(row):
        while row:
            p = (row & -row).bit_length()-1
            if p not in pivots:
                pivots[p] = row
                break
            row ^= pivots[p]

    def product(i, j):
        if i < 2 and j < 2:
            return i+j        # B_{i+j}
        if i >= 2 and j >= 2:
            return 4+i+j      # C_{i+j-4}
        return 1+i+j          # D_{i+j-2}

    lam = {(i, j, k): var("Lambda", i, j, k) for i, j in pairs for k in y}
    quad = {(i, j): var("quadratic", i, j) for i, j in pairs}
    M = [var("M", k) for k in y]
    for w in v:
        # M dot Q(a)^2
        equation(M[product(w, w)])
        cubic = defaultdict(int)
        for i, j in pairs:
            # Lambda(v) dot m(v,a)
            for z in v:
                cubic[tuple(sorted((i, j, z)))] ^= lam[i, j, product(z, w)]
            # Lambda(v) dot Q(a) = M dot m(v,a)^2
            equation(lam[i, j, product(w, w)] ^ (M[product(w, i)] if i == j else 0))
        for row in cubic.values():
            equation(row)

    def gauge(L, T):
        row = 0
        for k in L:
            row ^= M[k]
        equation(row)  # L entries are 0 or 1.
        coefficients = defaultdict(int)
        for i, j in pairs:
            for k in L:
                coefficients[i, j] ^= lam[i, j, k]
            if i in T:
                coefficients[tuple(sorted((T[i], j)))] ^= quad[i, j]
            if j in T:
                coefficients[tuple(sorted((i, T[j])))] ^= quad[i, j]
        for row in coefficients.values():
            equation(row)

    # B=0, D=x^3, C=x^7+x
    for i in range(3):
        gauge([i, 11+i], {2+i: 0, 3+i: 1})
    gauge([5, 8, 14], {0: 1, 2: 3, 4: 5})
    assert len(index) == 351 and len(pivots) == 345
    free = {key for key, i in index.items() if i not in pivots}
    assert free == {("quadratic", i, i) for i in v}
    print("four-jet system:", len(index), "unknowns,", len(pivots), "pivots")



def check_order_four():
    from sympy import GF
    from sympy.polys.rings import ring
    data = ring("x r e b0 b1 b2 q0 q1 q2 q3 d0 d1 d2 d3 d4 c0 c1 c2 c3 c4 c5 c6",
                GF(2))
    R, x, r, e = data[:4]

    def poly(i, j):
        return sum(c*x**n for n, c in enumerate(data[i:j]))

    B, q, D, C = poly(4, 7), poly(7, 11), poly(11, 16), poly(16, 23)+x**7

    def red(P):
        return P.coeff_wrt(e, 0)+e*P.coeff_wrt(e, 1)

    def shift(P):
        return P.compose(x, x+r)

    def delta(P):
        return shift(P)+P

    # epsilon = 1+e, e^2 = 0
    a = 1+e
    V = e*x+r
    p = delta(B)+a*x*(x+r)
    H = a*q+shift(q)+(x+r)*p
    assert delta(p) == 0
    assert red(V+a*shift(V)) == red(H+a*(shift(H)+shift(V)*p)) == 0
    assert red(p+delta(B)+x**2+shift(V)*x) == 0
    ED = red(delta(D)+delta(B)*p+a*(x*delta(q)+r*q))
    assert ED == red(delta(D)+p**2+a*H*x+shift(V)*q)
    EC = red(delta(C)+p**3+shift(B)*p**2+shift(D)*p+q**2+a*H*q)
    L = ED.exquo(r)
    assert L.degree(x) == 2 and EC.degree(x) == 6
    assert delta(L) == 0 and delta(EC).exquo(r) == red(p*L)
    print("order four: fixed equations and divided differences OK")


def check_weight_40():
    from verify_e12_so_ordinary import b, d, h, g, memo
    row = {2*g[4], g[4]+b, h+b, d+g[6], g[3]+g[5], d, 2*b,
           b+2*g[6], 2*g[5]+g[6], g[4]+g[5]}
    while row:
        lead = max(row)
        assert lead in memo[40]
        row ^= memo[40][lead]
    print("weight 40: integral lift restricting to f^4 OK")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    check_short_slice()
    check_four_jets()
    check_order_four()
    check_weight_40()
