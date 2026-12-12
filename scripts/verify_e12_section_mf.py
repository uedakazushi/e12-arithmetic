"""Explicit graded matrix factorizations over F_729 at the Artin-3 point.

No computer algebra library is used. A vector maps (basis, exponent tuple)
to nonzero field entries. A matrix maps a source index to a column vector.
"""
import argparse
import json
from verify_e12_section_modules import add, mul, neg, plus, power, section, times, minus, cube

ONE = (0, 0, 0, 0)
Z = (0, 0, 0, 1)
F = {(0, 0, 3, 0): 1, (28, 0, 1, 0): 2, (0, 7, 0, 0): 1}


def mons(n, nz=1):
    for z in range(nz):
        for y in range((n-z*21)//14+1):
            for x in range((n-z*21-y*14)//6+1):
                yield n-z*21-y*14-x*6, x, y, z


def product(a, b):
    return a[0]+b[0], a[1]+b[1], a[2]+b[2], a[3]+b[3]


def inc(row, i, x):
    t = add(row.get(i, 0), x)
    if t:
        row[i] = t
    else:
        row.pop(i, None)


def update(row, other, c=1):
    for i, v in other.items():
        inc(row, i, mul(c, v))


def scaled(row, c):
    return {j: mul(v, c) for j, v in row.items()}


def vec(j, m=ONE, c=1):
    return {(j, m): c}


def apply(M, col, c=1, out=None):
    if out is None:
        out = {}
    for (i, a), v in col.items():
        for (j, b), t in M.get(i, {}).items():
            inc(out, (j, product(a, b)), mul(c, mul(v, t)))
    return out


class Gauss(dict):
    """Highest-pivot echelon form with explicit certificates."""
    def insert(self, row, trace):
        while row:
            i = max(row)
            if i in self:
                c = neg[row[i]]
                old, previous = self[i]
                update(row, old, c)
                update(trace, previous, c)
            else:
                c = power(row[i], -1)
                self[i] = scaled(row, c), scaled(trace, c)
                return None
        return trace

    def solve(self, row):
        v = self.insert(scaled(row, 2), {})
        assert v is not None
        return v


def presentation(a, b, d):
    gd, rd = {2: ([12, 14, 21], [26]), 6: ([21, 24, 26, 28], [38, 40])}[d]
    g = {}
    for n in gd:
        plane = Gauss()
        for i, pol in g.items():
            for m in mons(n-gd[i]):
                plane.insert(apply(g, vec(i, m)), {})
        ev = Gauss()
        for m in mons(n+6*d, 2):
            _, x, y, z = m
            t = b if z else [1]
            for _ in range(y):
                t = times(t, a)
            row = {x+i: v for i, v in enumerate(t) if v}
            sol = ev.insert(row, vec(-1, m))
            if sol and plane.insert(dict(sol), {}) is None:
                g[len(g)] = sol
        assert len(g) == gd.index(n)+1

    def span(n):
        basis = Gauss()
        for i in g:
            for m in mons(n-gd[i]):
                v = vec(i, m)
                basis.insert(apply(g, v), v)
        return basis

    rel = {}
    for n in rd:
        old = Gauss()
        for i in rel:
            for m in mons(n-rd[i]):
                old.insert(apply(rel, vec(i, m)), {})
        new = Gauss()
        for i in g:
            for m in mons(n-gd[i]):
                v = vec(i, m)
                syz = new.insert(apply(g, v), v)
                if syz and old.insert(dict(syz), {}) is None:
                    rel[len(rel)] = syz
        assert len(rel) == rd.index(n)+1
    assert not any(apply(g, v) for v in rel.values())

    # Every degree-N monomial is in the ideal of the maximal minors.
    minors = []
    if d == 2:
        for i in g:
            minors.append({m: c for (j, m), c in rel[0].items() if i == j})
    else:
        for i in g:
            for j in g:
                if i < j:
                    det = {}
                    for (l, m), c in rel[0].items():
                        for (r, t), e in rel[1].items():
                            if (l, r) == (i, j):
                                inc(det, product(m, t), mul(c, e))
                            if (l, r) == (j, i):
                                inc(det, product(m, t), neg[mul(c, e)])
                    minors.append(det)
    for n in range(80, 94):
        test = Gauss()
        for pol in minors:
            if pol:
                u, x, y, _ = next(iter(pol))
                for k in mons(n-u-6*x-14*y):
                    test.insert({product(m, k): c for m, c in pol.items()}, {})
        assert len(test) == len(list(mons(n)))

    # The generators span a rank-two module over k[w,x,y].
    def coefficient(i, z):
        return {m[:3]+(0,): c for (j, m), c in g[i].items() if m[3] == z}

    det = {}
    for z in (0, 1):
        for m, c in coefficient(0, z).items():
            for t, e in coefficient(1, 1-z).items():
                inc(det, product(m, t), mul(1+z, mul(c, e)))
    assert det

    action, lifted = {}, {}
    for i in g:
        zp = {}
        for (j, m), c in g[i].items():
            if m[3] == 0:
                inc(zp, (j, product(m, Z)), c)
            else:
                for t, e in F.items():
                    inc(zp, (j, product(m[:3]+(0,), t)), mul(c, e))
        action[i] = span(gd[i]+21).solve(zp)
        assert apply(g, action[i]) == zp
    for i in rel:
        basis = Gauss()
        for j in rel:
            for m in mons(rd[i]+21-rd[j]):
                basis.insert(apply(rel, vec(j, m)), vec(j, m))
        lifted[i] = basis.solve(apply(action, rel[i]))
        assert apply(rel, lifted[i]) == apply(action, rel[i])
    homotopy = {}
    for i in g:
        basis = Gauss()
        for j in rel:
            for m in mons(gd[i]+42-rd[j]):
                basis.insert(apply(rel, vec(j, m)), vec(j, m))
        rhs = apply(action, action[i])
        update(rhs, {(i, a): neg[c] for a, c in F.items()})
        homotopy[i] = basis.solve(rhs)
    return gd, rd, rel, action, lifted, homotopy


def transpose(matrix, u, v):
    out = {}
    for i, col in matrix.items():
        for (j, m), a in col.items():
            out.setdefault(u+j, {})[v+i, m] = a
    return out


class Window:
    """Resolve the nonnegative part of the A-dual presentation."""
    def __init__(self, a, b, d):
        gd, rd, rel, action, lifted, homotopy = presentation(a, b, d)
        r = len(gd)
        self.weight = [21-n for n in gd+rd]
        self.degree = [0]*r + [1]*len(rd)
        self.cut = len(self.weight)
        self.diff = transpose(rel, 0, r)
        self.z = transpose(action, 0, 0) | transpose(lifted, r, r)
        # Index < cut: 2-term A-dual T. Later indices: free complex G.
        self.homotopy = transpose(homotopy, r, 0)
        self.aug = {}
        self.resolve()
        self.ds = {i: c for i, c in self.diff.items() if i >= self.cut}

    def indices(self):
        return range(self.cut, len(self.degree))

    def entries(self, n, level, free):
        for i, d in enumerate(self.degree):
            if (i >= self.cut) == free and d == level:
                for m in mons(n-self.weight[i]):
                    yield vec(i, m)

    def cone(self, n, level):
        # (v,u) in T^level + G^(level+1), d(v,u)=(dv+au,-du).
        for v in self.entries(n, level, False):
            yield apply(self.diff, v), v
        for u in self.entries(n, level+1, True):
            yield apply(self.diff, u, 2, apply(self.aug, u)), u

    def resolve(self):
        for n in range(21):
            for level in (1, 0, -1, -2):
                old, new = Gauss(), Gauss()
                for boundary, _ in self.cone(n, level-1):
                    old.insert(boundary, {})
                for row, v in list(self.cone(n, level)):
                    cycle = new.insert(row, v)
                    if cycle and old.insert(dict(cycle), {}) is None:
                        i = len(self.degree)
                        self.degree.append(level)
                        self.weight.append(n)
                        self.diff[i], self.aug[i] = {}, {}
                        for (j, m), x in cycle.items():
                            if j < self.cut:
                                self.aug[i][j, m] = x
                            else:
                                self.diff[i][j, m] = neg[x]
                        assert apply(self.diff, self.diff[i]) == {}
                        assert apply(self.diff, self.aug[i]) == apply(self.aug, self.diff[i])
        assert min(self.degree) == -1

    def lift_z(self):
        # aZ - za = dh + hd. Solve the cone boundary equation.
        Zm, h = {}, {}
        for i in sorted(self.indices(), key=lambda j: -self.degree[j]):
            level = self.degree[i]
            n = self.weight[i]+21
            basis = Gauss()
            for row, v in self.cone(n, level-1):
                basis.insert(row, v)
            target = apply(self.z, self.aug[i])
            apply(h, self.ds[i], 1, target)
            apply(Zm, self.ds[i], 2, target)
            sol = basis.solve(target)
            Zm[i], h[i] = {}, {}
            for (j, m), x in sol.items():
                if j < self.cut:
                    h[i][j, m] = neg[x]
                else:
                    Zm[i][j, m] = x
            assert apply(self.ds, Zm[i]) == apply(Zm, self.ds[i])
            assert apply(self.aug, Zm[i]) == apply(self.diff, h[i], 1, apply(h, self.ds[i], 1, apply(self.z, self.aug[i])))
        self.compare = h
        return Zm


    def nullhomotopy(self, rhs, order, z=None):
        # dL - (-1)^order Ld = rhs. Top cohomological degree first.
        bound, result = {}, {}
        for i in sorted(self.indices(), key=lambda j: -self.degree[j]):
            level = self.degree[i] - order
            n = self.weight[i] + 21*(order+1)
            if (level, n) not in bound:
                basis = Gauss()
                if order == 1:
                    for row, v in self.cone(n, level-1):
                        basis.insert(row, v)
                else:
                    for v in self.entries(n, level, True):
                        basis.insert(apply(self.ds, v), v)
                bound[level, n] = basis
            target = apply(result, self.ds[i], 2 if order == 1 else 1, dict(rhs[i]))
            if order == 1:
                tr = apply(self.homotopy, self.aug[i])
                apply(self.z, self.compare[i], 1, tr)
                apply(self.compare, z[i], 1, tr)
                update(tr, target, 2)
                sol = bound[level, n].solve(tr)
                result[i] = {(j,m):x for (j,m),x in sol.items() if j >= self.cut}
            else:
                result[i] = bound[level, n].solve(target)
            assert apply(self.ds, result[i]) == target
        return result

    def factorization(self):
        z = self.lift_z()
        rhs = {}
        for i in self.indices():
            f = {(i, a): neg[c] for a, c in F.items()}
            rhs[i] = apply(z, z[i], 1, f)
        h = self.nullhomotopy(rhs, 1, z)
        rhs = {i: apply(z, h[i], 1, apply(h, z[i], 2)) for i in self.indices()}
        k = self.nullhomotopy(rhs, 2)
        # In this ordering the column with parity p and index i uses
        # theta^(p - degree[i] mod 2).
        matrices = [{}, {}]
        weights = [self.weight[i]+21*self.degree[i] for i in self.indices()]
        for parity in (0, 1):
            for i in self.indices():
                col = dict(self.ds[i])
                update(col, h[i])
                sign = 1 if parity == 0 else 2
                update(col, z[i], sign)
                update(col, k[i], sign)
                inc(col, (i, Z), 1 if self.degree[i] % 2 == 0 else 2)
                matrices[parity][i-self.cut] = {(j-self.cut, a): v
                                                 for (j, a), v in col.items()}
        for p, M in enumerate(matrices):
            for i, col in M.items():
                for (j, (a, b, c, e)), v in col.items():
                    assert a+6*b+14*c+21*e+weights[j] == weights[i]+21
                test = {(i, a): neg[v] for a, v in F.items()}
                test[i, (0, 0, 0, 2)] = 1
                assert apply(matrices[1-p], col) == test
        return weights, matrices


def generate(t, c, d):
    a, b = section(t, c)
    if d == 6:
        a, b = plus(times(b, b), a, [2]), minus(cube(b))
    model = Window(a, b, d)
    weights, matrices = model.factorization()
    return weights, matrices



def endomorphism_boundary(weights, matrices):
    """Matrix of the anticommutator from End^1 to End^2."""
    basis = Gauss()
    count = 0
    for p in (0, 1):
        M = matrices[1-p]
        for i, a in enumerate(weights):
            for j, b in enumerate(weights):
                for m in mons(a+21-b, 4):
                    row = {}
                    for (k, u), v in M[j].items():
                        inc(row, (p, i, k, product(m, u)), v)
                    for l, col in M.items():
                        for (k, u), v in col.items():
                            if k == i:
                                inc(row, (1-p, l, j, product(m, u)), v)
                    count += 1
                    basis.insert(row, {(p, i, j, m): 1})
    assert (count, len(basis)) == (566, 475)
    return basis


def scalar(weights, i, j):
    return {(p, l, l, (42-6*i-14*j, i, j, 0)): 1
            for p in (0, 1) for l in range(len(weights))}


def obstruction_test(weights, matrices):
    basis = endomorphism_boundary(weights, matrices)
    base = scalar(weights, 5, 0)
    # The test for nonmembership modifies its echelon data: use a copy.
    test = Gauss(basis)
    assert test.insert(dict(base), {}) is None
    directions = [(3, 0), (4, 0), (5, 0), (1, 1), (2, 1),
                  (3, 1), (4, 1), (0, 2), (1, 2), (2, 2)]
    coefficients = [0, 0, 1, 420, 432, 29, 524, 265, 531, 604]
    for (i, j), c in zip(directions, coefficients):
        target = scalar(weights, i, j)
        update(target, base, neg[c])
        first = basis.solve(target)
        if (i, j) == (1, 1):
            h = [{}, {}]
            for (p, a, b, t), v in first.items():
                h[p].setdefault(a, {})[b, t] = v
            second = {}
            for p in (0, 1):
                for l, col in matrices[p].items():
                    u = apply(h[1-p], col)
                    apply(matrices[1-p], h[p].get(l, {}), 1, u)
                    assert u == {(l, m): v for (q, k, _, m), v in target.items()
                                 if q == p and k == l}
                    for (n, t), v in apply(h[1-p], h[p].get(l, {})).items():
                        second[p, l, n, t] = v
            update(second, base, neg[432])
            basis.solve(second)
    print("End^1: dim 566, rank 475; linear", coefficients, "quadratic 432")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", help="export all 18 pairs as sparse json arrays")
    args = parser.parse_args()
    pairs = [(103, 546), (143, 273), (140, 468), (71, 655),
             (119, 656), (143, 275), (131, 78), (145, 80),
             (142, 614), (49, 656), (43, 328), (104, 273)]
    objects = []
    for i, (t, c) in enumerate(pairs, 1):
        for d in ((2, 6) if i in (1, 2, 3, 4, 5, 8) else (2,)):
            weights, matrices = generate(t, c, d)
            expected = ([22, 6, 7, 14, 15, -1] if d == 2 else
                        [21]*4+[22]+[6]*5+[7]+[14]*5+[15]+[-1]*5)
            assert weights == expected
            if i == 1 and d == 2:
                obstruction_test(weights, matrices)
            objects.append({
                "label": ("lambda" if d == 2 else "delta") + str(i),
                "weights": weights,
                "blocks": [[[j, k, *m, v] for k, col in M.items()
                            for (j, m), v in sorted(col.items())] for M in matrices]
            })
    print("12 pairs of size 6 and 6 pairs of size 22: both products checked")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump({"entry": ["row", "column", "w", "x", "y", "z", "coefficient"],
                       "objects": objects}, f, separators=(",", ":"))


if __name__ == "__main__":
    main()
