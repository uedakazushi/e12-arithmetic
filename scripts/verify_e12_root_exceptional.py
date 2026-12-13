"""Local full and partial collisions. Run with Python and SymPy."""
from itertools import combinations

from sympy import Poly, cyclotomic_poly, expand, invert, symbols

x = symbols("x")


class Cyclotomic:
    """F_p[t]/Phi_n, where n is prime and p generates (Z/n)^*."""

    def __init__(self, p, n):
        f = Poly(cyclotomic_poly(n, x), x, modulus=p)
        assert f.is_irreducible
        q = p**(n-1)
        self.q = q
        self.digits = [[(a // p**j) % p for j in range(n-1)] for a in range(q)]
        pack = lambda d: sum((v % p)*p**j for j, v in enumerate(d))
        if p == 2:
            self.add = int.__xor__
            self.neg = list(range(q))
        else:
            table = [[pack([u+v for u, v in zip(a, b)]) for b in self.digits]
                     for a in self.digits]
            self.add = lambda a, b: table[a][b]
            self.neg = [pack([-v for v in a]) for a in self.digits]

        def times_t(a):
            return pack([v - a[-1] for v in [0] + a[:-1]])

        self.pows = [1]
        for _ in range(n-1):
            self.pows.append(times_t(self.digits[self.pows[-1]]))
        assert times_t(self.digits[self.pows[-1]]) == 1
        self.products = {}
        self.inv = [0] + [self.pow(a, q-2) for a in range(1, q)]
        assert all(self.mul(a, self.inv[a]) == 1 for a in range(1, q))

    def mul(self, a, b):
        key = (a, b)
        if key not in self.products:
            d = self.digits
            self.products[key] = self.total(
                self.pows[(i+j) % len(self.pows)]
                for i, ni in enumerate(d[a]) if ni
                for j, nj in enumerate(d[b]) if nj
                for _ in range(ni*nj))
        return self.products[key]

    def total(self, terms):
        s = 0
        for a in terms:
            s = self.add(s, a)
        return s

    def pow(self, a, n):
        if not n:
            return 1
        s = self.pow(a, n//2)
        r = self.mul(s, s)
        return self.mul(r, a) if n % 2 else r

    def sub(self, a, b):
        return self.add(a, self.neg[b])

    def independent(self, matrix):
        rows = [list(row) for row in matrix]
        for col in range(len(rows[0])):
            pivot = next((row for row in rows if row[col]), None)
            if pivot is None:
                continue
            rows.remove(pivot)
            q = self.inv[pivot[col]]
            pivot = [self.mul(q, v) for v in pivot]
            for row in rows:
                t = row[col]
                if t:
                    row[:] = [self.sub(a, self.mul(t, b)) for a, b in zip(row, pivot)]
            if not rows:
                return True
        return False


def binary():
    # z^2=y^3+xy+x^7 with x^12+x=0, y=x^6 and z=x^9.
    f = Cyclotomic(2, 11)
    points = [0] + f.pows
    assert all(f.pow(a, 12) == a for a in points)
    # lambda(z C) extracts the x^2 coefficient.
    assert [f.total(f.pow(t, i+9) for t in points) for i in [0, 1, 2, 3, 6, 7]] == [
        0, 0, 1, 0, 0, 0]
    counts = []
    for exps in ([0, 1, 3, 6, 7], [0, 1, 2, 3, 6, 7], [0, 1, 2, 3, 6, 7, 9]):
        rows = [[f.pow(t, i) for i in exps] for t in points]
        count = 0
        for M in combinations(rows, len(exps)):
            assert f.independent(M)
            count += 1
        counts.append(count)
    assert counts == [792, 924, 792]
    print("p=2 nonsingular minors, sizes 5,6,7:", counts)


def ternary():
    # z^2=y^3+x^7+x^2 with x^6-x=0, y=x^4, c''=-1.
    f = Cyclotomic(3, 5)
    points = [0] + f.pows
    y = lambda t: f.pow(t, 4)
    for A in combinations(points, 3):
        def lagrange(t, a):
            s = y(a)
            for b in A:
                if b != a:
                    s = f.mul(f.mul(s, f.sub(t, b)), f.inv[f.sub(a, b)])
            return s

        V = lambda t: f.total(lagrange(t, a) for a in A)
        assert all(V(a) == y(a) for a in A)
        assert f.total(f.pow(f.sub(y(t), V(t)), 2) for t in points) != 0
    for A in combinations(points, 4):
        assert f.independent([[1, t, f.pow(t, 2), y(t)] for t in A])
        a, b = [t for t in points if t not in A]
        coeff = f.total(f.inv[f.mul(f.sub(t, a), f.sub(t, b))] for t in A)
        assert coeff == f.neg[f.inv[f.pow(f.sub(a, b), 2)]] != 0
    print("p=3 nonzero triple and quadruple obstruction coefficients: 20, 15")


def quintic():
    # A=1, B=-1 gives two distinct quintuple roots modulo five.
    T = x**5
    M = T-1
    L = 4*T+27*M**2
    H = (x-2)**5*(x-3)**5
    poly = lambda expr: Poly(expr, x, modulus=5)
    modulus = poly(L)
    assert modulus == poly(27*H)
    mi = invert(poly(M), modulus)
    xi = invert(poly(x), modulus)
    for j in range(1, 5):
        assert (mi * poly(x**(j+2))).rem(modulus).nth(7) == 0
    for j in range(1, 7):
        assert (xi**2 * poly(x**j)).rem(modulus).nth(7) == 0
    divided = Poly(expand((L-27*H)/5), x, domain="ZZ")
    obstruction = (mi * poly(divided.as_expr())).rem(modulus).nth(7)
    assert obstruction != 0
    r = symbols("r")
    assert expand((r+1)**6 - (r**6+r**5+r+1)).as_poly(r, modulus=5).is_zero
    print("p=5 x^7 obstruction modulo five:", obstruction)


if __name__ == "__main__":
    binary()
    ternary()
    quintic()
