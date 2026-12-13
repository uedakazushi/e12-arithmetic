"""Parity of the fourth operation, with the binary scalar unconstrained.

The six-direction dual rows come from verify_e12_sphere_four_residual.
Check the ternary translation, the scaling exponents, and the
zero-constant elimination for each summand before adding the three.
All polynomials are checked as polynomials, not just on F_2 points.
"""


import verify_e12_sphere_four_residual as dual


def rotate(w):
    for i in range(len(w)):
        yield w[i:] + w[:i]


def degree(w, J):
    # Frame change e'=a e, f'=f/a, theta'=a theta.
    return w.count(dual.E) - w.count(dual.F) - len(J)


def count_z():
    # zN has an ordered triple of dual indices followed by f and their
    # cyclic rotations. All three indices are distinct and none is f.
    return sum(tuple(x ^ 1 for x in w) in rotate(J + (dual.F,))
               for w, J in dual.Eta)


def invariant_translation():
    # For all t-invariant U, verify eta(dU) = Phi'_I(T_delta(U)).
    # Elements of each orbit all have the same coefficient in char. 2.
    lhs = dual.par(min(rotate(u)) + (K,) for row in dual.Eta
                   for u, K in dual.deriv(row))
    rhs = dual.par(min(rotate(u)) + (K,) for row in dual.PHI
                   for u, K in dual.shrink(row, 0))
    assert lhs == rhs
    return len(lhs)


def run(name, answer):
    dual.dual(*map(int, name))
    for rows, expected in [(dual.PHI, -3), (dual.Lam, -2),
                           (dual.Eta, -2), (dual.K0, -1)]:
        assert all(degree(w, J) == expected for w, J in rows)
    assert all(degree(w, J) == -2 for i, w, J in dual.Kap)
    assert count_z() == answer
    assert answer % 2 == 0
    n = invariant_translation()
    assert n == 38

    def zero(a, b, c):
        return [0] * 23

    dual.test(zero)
    dual.qf(True)
    assert dual.kercheck(zero) == 0
    print(name, len(dual.Eta), answer, n)


def eliminate():
    """Express eta through the two arity-four equations and dA."""
    rows = list(dual.cells(4, 5, 3))
    # Extra rows are the undetermined p-input terms in exterior degree 5.
    extra = [(i, w, J) for i in range(3) for w, J in dual.cells(3, 5, 5)]
    assert len(rows) == 1056 and len(extra) == 54
    idx = {x: j for j, x in enumerate(rows + extra)}

    def vector(terms):
        value = 0
        for x in terms:
            value ^= 1 << idx[x]
        return value

    def rotation(x):
        w, J = x
        return w[1:] + w[:1], J

    def bracket(x):
        for j in range(4):
            yield from dual.shrink(x, j)
        yield from dual.shrink(rotation(x), 3)
        w, J = x
        for i in range(3):
            if w[i] == (w[i + 1] ^ 1):
                yield i, w[:i] + w[i + 2:], J

    terms = []
    for digits in ('0123', '0145', '2345'):
        dual.dual(*map(int, digits))
        terms.extend(dual.Eta)
    rhs = vector(terms)
    columns = [
        [vector(bracket(x)) for x in dual.cells(5, 7, 5)],
        [vector((x, rotation(x))) for x in rows],
        [vector(dual.deriv(x)) for x in dual.cells(4, 6, 4)],
    ]
    piv = {}
    labels = []
    for j, block in enumerate(columns):
        labels.extend([j] * len(block))
        for y in block:
            while y:
                i = y.bit_length() - 1
                if i not in piv:
                    piv[i] = y
                    break
                y ^= piv[i]
        assert len(block) == (1020, 1056, 264)[j]
        assert len(piv) == (663, 983, 1011)[j]
        print("block", j, len(block), "rank", len(piv))
    cols = sum(columns, [])
    sol = dual.solve(cols, rhs)
    assert sol is not None
    assert dual.sp.parity(cols[i] for i in sol) == rhs
    counts = [sum(labels[i] == j for i in sol) for j in range(3)]
    assert counts == [307, 82, 13] and rhs.bit_count() == 308
    print("dual decomposition", len(idx), len(rows), rhs.bit_count(), counts)


if __name__ == "__main__":
    for digits, expected in [("0123", 20), ("0145", 42), ("2345", 36)]:
        run(digits, expected)
    eliminate()
