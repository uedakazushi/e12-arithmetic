"""Check the two-digit comparison of vanishing periods and formal group ghosts."""
from math import factorial as fac, comb, prod
from fractions import Fraction
from functools import lru_cache


fac = lru_cache(None)(fac)


@lru_cache(None)
def odd(n):
    return prod(range(1, 2*n, 2))


def reduce(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def harmonic(n):
    return sum((Fraction(1, i) for i in range(1, n+1)), Fraction())


def defect(A, J):
    if A >= J:
        return (-1)**(A-J)*comb(A, J)*(
            harmonic(A)+(harmonic(A-J)-harmonic(J))/2)
    return Fraction(fac(A)*fac(J-A-1), 2*fac(J))


def weights(p, max_j):
    n = p*p
    R = (n-1)//2
    total = 0
    exceptions = 0
    for j in range(max_j+1):
        J, i = divmod(j, p)
        for a in range(R+j+1):
            b = R+j-a
            A, d = divmod(a, p)
            D = Fraction(n*2**a*fac(a)*odd(b), odd(a+b+1))
            C = (-1)**j*comb(n-1, a)*comb(a, j)
            error = 0
            if d >= i:
                error = (-1)**(d-i)*comb(d, i)*defect(A, J)
            assert reduce(D-C-p*error, n) == 0, (p, j, a, b, D, C, error)
            total += 1
            exceptions += int(reduce(p*error, n) != 0)
    print('p', p, 'weights', total, 'nonzero corrections', exceptions)
    assert exceptions


def ghost(n, j, d):
    # f = z^2+xy-y^3-x^7+d*x^3-T.  The counts of x^7,x^3,y^3,xy
    # in f^(n-1) are 3v,i,l,b; those of z^2 and -T are r and j.
    r = (n-1)//2
    total = 0
    for v in range((r+j)//11+1):
        i = r+j-11*v
        l = i+7*v
        b = 2*r-3*l
        if b >= 0:
            total += (-1)**(3*v+l+j) * d**i * fac(2*r)//(
                fac(r)*fac(j)*fac(3*v)*fac(i)*fac(l)*fac(b))
    return total


def period(m, d):
    # Expand the spherical average on xy+z^2=T by radial derivatives.
    x = Fraction()
    for v in range(m//11+1):
        i = m-11*v
        l = i+7*v
        x += Fraction((-d)**i * fac(3*l), fac(i)*fac(3*v)*fac(l))
    return 2**m*x/odd(m+1)


def second(p, d):
    n, R = p**2, (p**2-1)//2
    assert all(ghost(p, j, d) % p == 0 for j in range((p-1)//42+1))
    if d == 0:
        # Only m divisible by 11 can contribute to the period.
        assert all(ghost(n, j, d) == 0 for j in range((n-1)//42+1)
                   if (R+j) % 11)
    values = [reduce(p*period(R+j, d), p) for j in range((n-1)//42+1)]
    assert all(ghost(n, j, d) % n == p*v for j, v in enumerate(values))
    nz = {j: v for j, v in enumerate(values) if v}
    if p == 53:
        assert nz == {4: 30, 15: 12, 26: 49, 37: 49, 59: 26}
    print('p', p, 'd', d, 'second coefficient', nz)
    return values


def blind():
    # Multiplication by W on the rescaled coefficient lattice.
    p = 5
    for d in (0, 1):
        assert second(5, d) == [4*d]
        W = [period(m, d) for m in range(52)]
        inv = [Fraction(1)]
        for m in range(1, len(W)):
            inv.append(-sum(W[k]*inv[m-k] for k in range(1, m+1)))
        for k in range(len(W)):
            for j in range(len(W)-k):
                for coeff in (W[j], inv[j]):
                    assert (coeff * odd(j+k+1) / odd(k+1)).denominator % p
    print('two 5-adic lattices, forward and inverse: OK')



def binary_second():
    # Specialize the integral two-dimensional Morse period by formal
    # expansion about xy. Retain (XY)^a Z^z, weighted degree 2*a+z<=2N.
    from collections import Counter
    from sympy import Matrix
    from verify_e12_cyclic_pole import power

    def times(form, op, t):
        result = Counter()
        for (a, b, z), c in form.items():
            if op == "D":
                result[a, b+2, z] += c
                result[a+1, b, z] += 4*c
                continue
            if op == "b":
                result[a, b+1, z] += c
                c *= -2
            if z == 0:
                result[a, b, 1] += c
            else:
                result[a, b+1, 1] += c
                result[a, b, 0] -= t*c
                result[a+1, b, 0] += c
        return result

    def moments(form, N):
        v = [0]*(2*N+2)
        for (a, b, z), c in form.items():
            m = (b+1)//2
            if a+m <= N and (b % 2 == 0 or z == 1):
                pos = 2*(a+m)+z-b % 2
                v[pos] += c*fac(a)*fac(b)//fac(b//2)
        return v

    def coefficient(a, z, d):
        # Choose -x^7, -y^3, x^2 Z, d x^3 Z in the radial expansion.
        value = 0
        for k in range(3*a+1):
            for i in range(z+1):
                tot = 7*k+2*(z-i)+3*i
                if tot % 3:
                    continue
                l = tot//3
                if 3*l-k-l-z != a:
                    continue
                value += (-1)**z*d**i*fac(3*l)//(
                    fac(a)*fac(k)*fac(l)*fac(z-i)*fac(i))
        return value

    for d in (0, 1):
        assert coefficient(0, 0, d) == 1
        assert coefficient(1, 1, d) == -6*d
        # B4/2 using the original polynomial at b=t=0.
        f = {(0, 0, 2): 1, (1, 1, 0): 1, (0, 3, 0): -1,
             (7, 0, 0): -1, (2, 0, 1): 1, (3, 0, 1): d}
        assert power(f, 3, 4, 9).get((3, 3, 3), 0) == 2*d
        for N in range(11):
            for t in (0, 2, -4):
                L = Counter()
                for a in range(N+1):
                    for z in range(2*(N-a)+1):
                        m = coefficient(a, z, d)
                        if not m:
                            continue
                        form = {(a, 0, 0): m}
                        for _ in range(z):
                            form = times(form, "Z", t)
                        L.update(form)
                cols = []
                for j in range(N+1):
                    for parity, f0 in enumerate([L, times(L, "b", t)]):
                        scale = 2**(j+parity)
                        v = moments(f0, N)
                        assert all(x % scale == 0 for x in v)
                        cols.append([(x//scale) % 2 for x in v])
                    L = times(L, "D", t)
                assert Matrix(cols).det() % 2 == 1
    print('2-adic Hasse-zero: 66 normalized matrices, two derivatives and B4 OK')



if __name__ == "__main__":
    for prime in (3, 5, 7, 11, 13, 17, 19):
        weights(prime, (prime**2-1)//2)

    blind()
    for prime in (3, 7, 11, 19, 29):
        second(prime, 1)
    second(53, 0)
    binary_second()
