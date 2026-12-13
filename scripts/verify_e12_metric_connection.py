"""Metric jets via the critical ring at four integral sections."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial


def add(u, v):
    return tuple(a+b for a, b in zip(u, v))


def sub(u, v):
    return tuple(a-b for a, b in zip(u, v))


M = (7, 3, 2)
LC = (-7, -3, 2)
E = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))
POW = tuple(tuple(x*(d-1) for x in e) for e, d in zip(E, M))
TOP = (5, 1, 0)
ONE = (0, 0, 0)


def degree(v):
    return 6*v[0]+14*v[1]+21*v[2]


MON = sorted((v for v in product(*(range(d) for d in M)) if degree(v) < 42),
             key=degree)
assert len(MON) == len(set(map(degree, MON))) == 21
WEIGHT = {v: Q(42-degree(v), 42) for v in MON}


def evaluator(p):
    k = M.index(p) if p in M else None
    L = E[k] if k is not None else ONE

    @lru_cache(None)
    def trace(m, delta):
        for i in range(3):
            if m[i] >= M[i]-1:
                b = sub(m, POW[i])
                s = trace(b, delta) if i == k else 0
                for j, v in enumerate(delta):
                    if v[i]:
                        s += v[i]*trace(add(b, sub(v, E[i])), delta[:j]+delta[j+1:])
                return -Q(s, LC[i])
        return int(not delta and m == TOP)

    @lru_cache(None)
    def linear(m, delta):
        if k is not None and not m[k]:
            s = LC[k]*linear(add(m, POW[k]), delta)
            for j, v in enumerate(delta):
                if v[k]:
                    s += v[k]*linear(add(m, sub(v, L)), delta[:j]+delta[j+1:])
            return -s
        b = sub(m, L)
        s = trace(b, delta)
        for j, v in enumerate(delta):
            s -= WEIGHT[v]*linear(add(b, v), delta[:j]+delta[j+1:])
        return s/WEIGHT[L]

    def metric(a, b, *delta):
        return -linear(add(a, b), tuple(sorted(delta)))/42

    @lru_cache(None)
    def hasse(delta):
        v = tuple(p-1-sum(d[i] for d in delta) for i in range(3))
        if min(v) < 0 or len(delta) > p-1:
            return 0
        ans = 0
        for ell in range(p-len(delta)):
            rem = tuple(a-ell*b for a, b in zip(v, L))
            if any(a < 0 or a % b for a, b in zip(rem, M)):
                continue
            x, y, z = (a//b for a, b in zip(rem, M))
            if x+y+z+ell == p-1-len(delta):
                coeff = factorial(p-1)//factorial(ell)
                ans += (-1)**(x+y)*coeff//(factorial(x)*factorial(y)*factorial(z))
        return ans % p
    return metric, hasse


def mod(q, p):
    assert q.denominator % p, (q, p)
    return q.numerator*pow(q.denominator, -1, p) % p


def chart(g, p):
    mat = [[mod(g(a, b), p) for b in MON] for a in MON]
    basis = []
    for col in range(21):
        idx = next((i for i in range(len(basis), 21) if mat[i][col]), None)
        if idx is None:
            continue
        r = len(basis)
        mat[r], mat[idx] = mat[idx], mat[r]
        inv = pow(mat[r][col], -1, p)
        for i in range(r+1, 21):
            k = mat[i][col]*inv
            mat[i] = [(x-k*y) % p for x, y in zip(mat[i], mat[r])]
        basis.append(MON[col])
    assert len(basis) == 10
    return basis


def minors(p, I, pairing):
    """Check the normalization of the determinant and the bad-prime pencils."""
    from sympy import Matrix, Poly, groebner, symbols
    x, y, z, t = symbols("x y z t")
    L = {2: z, 3: y, 7: x}.get(p, 1)
    f = z**2-y**3-x**7+L
    d = [f.diff(u) for u in (x, y, z)]
    B = [d[0]]+[x**i*d[1] for i in range(3)]
    B += [x**i*y**j*d[2] for i, j, k in MON if 6*i+14*j < 21 and k == 0]
    B += [42*f-6*x*d[0]-14*y*d[1]-21*z*d[2]]
    cols = [Poly(poly, x, y, z) for poly in B]
    det = int(Matrix([[c.coeff_monomial(a) for c in cols] for a in MON if a not in I]).det())
    N = Q(1)
    if p in M:
        N = Q(p-1, p)**12 * Q((-1)**(p-1), LC[M.index(p)])**(12//(p-1))
    disc = 2**24*3**18*7**14*N
    assert mod(disc, p) and disc*pairing**10 == det**2
    if p in M:
        G = f+x*y*z+(x if p == 3 else 0)
        eq = [G.diff(v) for v in (x, y, z)] + [t-G]
        basis = groebner(eq, x, y, z, t, modulus=p, order='lex')
        assert basis.is_zero_dimensional
        v = Poly(basis.polys[-1].as_expr(), t, modulus=p)
        assert v.sqf_part().degree() >= 3
        print("critical values", p, v.sqf_part().as_expr())


def check(p):
    g, h = evaluator(p)
    I = chart(g, p)
    partner = dict(zip(I, reversed(I)))
    s = -Q(1, 42-(42//p if p in M else 0))
    minors(p, I, s)
    for i, j in product(I, repeat=2):
        assert g(i, j) == (s if j == partner[i] else 0)

    @lru_cache(None)
    def lowered(a, i, j, *d):
        return (g(i, j, a, *d)+g(a, j, i, *d)-g(a, i, j, *d))/2

    def gamma(a, i, j):
        return lowered(a, i, partner[j])/s

    def A(a, j):
        return g(a, partner[j])/s

    beta = {}
    for b, i, j in product(MON, I, I):
        k = partner[j]
        t = (g(b, k, i)-sum(A(b, r)*g(r, k, i) for r in I))/s
        u = gamma(b, i, j)-t-sum(A(b, r)*gamma(i, r, j) for r in I)
        if i == j:
            assert u == beta.setdefault(b, u)
        else:
            assert not u
        mod(gamma(b, i, j), p)
    for a in MON:
        mod(beta[a], p)
        assert (h((a,))-mod(beta[a], p)*h(())-sum(
            mod(A(a, i), p)*h((i,)) for i in I)) % p == 0

    @lru_cache(None)
    def R(j, b, i, l):
        r = lowered(b, i, l, j)-lowered(j, i, l, b)
        return r+sum(gamma(j, i, k)*lowered(b, l, k)
                     - gamma(b, i, k)*lowered(j, l, k) for k in I)

    T = {(b, i): sum(R(j, b, i, partner[j]) for j in I)/s
         for b, i in product(MON, I)}
    rho = -sum(T[i, partner[i]] for i in I)/s/18
    P = {(j, i): (-T[j, i]-g(j, i)*rho)/8 for i, j in product(I, I)}
    for b, i in product(MON, I):
        pv = (-T[b, i]+sum(A(b, j)*P[j, i] for j in I)-g(b, i)*rho)/9
        assert P.setdefault((b, i), pv) == pv
        mod(pv, p)
    # Middle block of [nabla_j,nabla_b], including all extra directions.
    for j, b, i, l in product(I, MON, I, I):
        assert (R(j, b, i, l)+g(j, l)*P[b, i]-g(b, l)*P[j, i]
                + g(b, i)*P[j, l]-g(j, i)*P[b, l]) == 0

    # Independently compute the Hasse jets, checking horizontality at the point.
    vals = set()
    for b, i in product(MON, I):
        v = (mod(P[b, i], p)*h(())-h((b, i))+sum(
             mod(gamma(b, i, j), p)*h((j,)) for j in I)) % p
        d = mod(g(b, i), p)
        if d:
            vals.add(v*pow(d, -1, p) % p)
        else:
            assert not v
    assert len(vals) == 1
    print(p, "weights", [42-degree(a) for a in I], "pairing", s,
          "Hasse", h(()), "q(w,n)", vals.pop(),
          "nonzero P", sum(bool(z) for z in P.values()), flush=True)


if __name__ == "__main__":
    for prime in (2, 3, 7, 43):
        check(prime)
