"""Finite checks of the PD tests on a split quadratic and actual E12 nodes."""
from collections import Counter
from math import comb, factorial as fac, prod
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from verify_e12_cyclic_pole import ZERO, TERMS, power, gradient, step


def binary_columns(n, t):
    # Vector monomials (XY)^a B^b Z^z. Reduce Z^2=BZ-t+XY.
    def times(form, op):
        out = Counter()
        for (a, b, z), c in form.items():
            if op == 'D':
                out[a, b+2, z] += c
                out[a+1, b, z] += 4*c
            else:
                out[a, b+1, z] += c
                if z == 0:
                    out[a, b, 1] -= 2*c
                else:
                    out[a, b+1, 1] -= 2*c
                    out[a, b, 0] += 2*t*c
                    out[a+1, b, 0] -= 2*c
        return out

    def moments(form):
        v = []
        for _ in range(n+1):
            v += [form.get((0, 0, z), 0) for z in range(2)]
            out = Counter()
            for (a, b, z), c in form.items():
                if a:
                    out[a-1, b, z] += a*c
                elif b:
                    if b > 1:
                        out[a, b-2, z] += 2*(b-1)*c
                    if z:
                        out[a, b-1, 0] += c
            form = out
        return v

    def formula(form):
        v = [0]*(2*n+2)
        for (a, b, z), c in form.items():
            m = (b+1)//2
            if a+m <= n and (b % 2 == 0 or z == 1):
                pos = 2*(a+m)+z-b % 2
                v[pos] += c*fac(a)*fac(b)//fac(b//2)
        return v

    L = {(a, b, z): (-1)**(a+z)*(3+4*b+2*a+2*z)
         for a in range(3) for b in range(4) for z in range(2)}
    columns = []
    for j in range(n+1):
        for form in (L, times(L, 'b')):
            v = moments(form)
            assert v == formula(form)
            assert all(x % 2**j == 0 for x in v)
            columns.append(v)
        L = times(L, 'D')
    smith = smith_normal_form(Matrix(columns), domain=ZZ)
    weights = [int(abs(d)) for d in smith.diagonal()]
    assert all(weights)
    exponents = [(u & -u).bit_length()-1 for u in weights]
    assert exponents == sorted([*range(n+1), *range(n), 2*n+1])


def product(a, b, r, p):
    return [sum(a[i]*b[k-i] for i in range(k+1)) % p for k in range(r)]


def radial_period(h, r, p):
    # For Q=xy+z^2, expand the integral over Q+(h-Q)<=T by
    # Taylor expansion in the perturbation, then differentiate in T.
    # At order n this differentiates the weighted Q-period n times.
    # Multiply its spherical average by the falling factorial before
    # reducing mod p to cancel the possibly singular odd factorial.
    perturbation = {u: c for u, c in h.items() if sum(u) > 2}
    v = [0]*r
    for n in range(2*r-1):
        coeff = power(perturbation, n, p, 2*(n+r-1))
        for (a, b, z), c in coeff.items():
            j = a+z//2-n
            if a != b or z % 2 or not 0 <= j < r:
                continue
            num = (-1)**n * c * 2**a * fac(a) * prod(range(1, z, 2))
            den = fac(n) * 2**n * prod(range(1, 2*j+2, 2))
            v[j] = (v[j] + num * pow(den, -1, p)) % p
    return v


def odd_nodes(p, x4, precision, cubic=0):
    # One local branch, q=xy+z^2 and t=T.
    r = (p-1)//2
    K = r*p if precision > 2 else 2*r
    N = K+r-1
    mod = p**precision
    h = {**TERMS, (1, 1, 1): 1, (2, 2, 0): x4}
    if cubic:
        h[3, 0, 0] = cubic
    grad = gradient(h)
    early = power(h, K-r, mod, 2*N)

    def column(P, rev):
        tail = []
        for n in range(N+1):
            const = P.get(ZERO, 0) % mod
            if n < K:
                assert not const
            else:
                assert const % (p**(precision-1)) == 0
                tail.append(const // (p**(precision-1)))
            P = step(P, grad, mod, 2*(N-n), rev)
        return tail

    def ratio(rev):
        lhs = Matrix([column(power(h, K+j, mod, 2*N), rev)
                      for j in range(r)]).T
        rhs = Matrix(column({u: p*c for u, c in early.items()}, rev))
        assert int(lhs.det()) % p
        return [int(d) % p for d in lhs.inv_mod(p)*rhs]

    R = ratio((0, 1, 2))
    assert R == ratio((2, 1, 0))
    W = radial_period(h, r, p)
    if not cubic:
        # Period of z^2+u(1+z)+x4*u^2, u=xy, via the inverse Jacobian.
        # Terms x^7 and y^3 must appear in multiplicities 3d and 7d
        # to balance x,y. They first enter at T^11.
        assert r <= 11
        jacobian = []
        for j in range(r):
            total = 0
            for d in range(j+1):
                e = j-d
                c = (-x4)**d * comb(2*d, d)*comb(2*j, 2*e)
                total += c*fac(d)*prod(range(1, 2*e, 2))*2**d
            jacobian.append(total * pow(prod(range(1, 2*j+2, 2)), -1, p) % p)
        assert W == jacobian

    # det Hessian = -2, so (-2G)^r=1.
    reconstructed = product(R, W, r, p)
    exact = [power(h, p-1-j, p, 3*(p-1)).get((p-1,)*3, 0)
             for j in range(r)]
    assert reconstructed == exact, (p, x4, R, W, reconstructed, exact)
    print('modulus', mod, 'x4', x4, 'x3', cubic, 'R', R, 'period', W, 'Hasse', exact)


def nonconstant():
    # For the branch without xyz, only weight-42 T can contribute.
    p, r, K, N = 43, 21, 42, 43
    h = TERMS
    grad = gradient(h)
    def column(exponent, scalar, rev):
        data = []
        P = {u: scalar*c for u, c in power(h, exponent, p*p, 2*N).items()}
        for n in range(N+1):
            a = P.get(ZERO, 0) % (p*p)
            if n < K:
                assert a == 0
            else:
                assert a % p == 0
                data.append(a//p)
            P = step(P, grad, p*p, 2*(N-n), rev)
        return data

    def ratio(rev):
        mat = Matrix([column(k, 1, rev) for k in (K, K+1)]).T
        rhs = Matrix(column(K-r, p, rev))
        return [int(v) % p for v in mat.inv_mod(p)*rhs]

    result = ratio((0, 1, 2))
    assert result == ratio((2, 1, 0))
    # The T coefficient selects x^7 six times, y^3 fourteen times,
    # z^2 twenty-one times and -T once. W(0)=1, R(0)=0.
    exact = -fac(42)//(fac(6)*fac(14)*fac(21)) % p
    assert result == [0, exact] and exact != 0
    print('modulus', p*p, 'R', result, 'Hasse linear coefficient', exact)


if __name__ == '__main__':
    for N in range(11):
        for t in (0, 2, -4):
            binary_columns(N, t)
    print('33 binary matrices: division, factorials and Smith exponents agree')
    for prime in (3, 5, 7):
        for coefficient in (0, 1):
            odd_nodes(prime, coefficient, 2)
            if prime > 3:
                odd_nodes(prime, coefficient, (prime+1)//2)

    for prime in (11, 13, 17):
        for coefficient in (-2, 1):
            odd_nodes(prime, coefficient, 2)
    # Compare the radial expansion when x^3 and y^3 can balance.
    for prime in (5, 7, 11, 13):
        odd_nodes(prime, 1, 2, cubic=1)
    nonconstant()
