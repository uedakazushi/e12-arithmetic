"""Checks for ams-ten-global.tex. Uses only Python's standard library."""


def reduced(*words):
    stack = []
    for word in words:
        for letter in word:
            if stack and stack[-1] == -letter:
                stack.pop()
            else:
                stack.append(letter)
    return tuple(stack)


def inv(word):
    return tuple(-a for a in reversed(word))


def conj(w, u):
    return reduced(w, u, inv(w))


def z(i):
    return (1+i % 2,)


def g(i):
    if i < 0:
        return inv(sum((z(j) for j in range(i, 0)), ()))
    return sum((z(j) for j in range(i)), ())


def t(i):
    return conj(g(i), z(i))


def n(i):
    return reduced(t(i), t(i))


def cover(word):
    # A positive left step and a negative right step are the non-tree steps.
    pos = 0
    basis = []
    for letter in word:
        if abs(letter) == z(pos)[0]:
            if letter < 0:
                basis.append((pos, -1))
            pos += 1
        else:
            if letter > 0:
                basis.append((pos-1, 1))
            pos -= 1
    assert pos == 0
    return basis


def monodromy():
    for i in range(-20, 21):
        assert cover(n(i)) == [(i, 1)]
        for j in range(-20, 21):
            if i == j:
                continue
            r = 2*i-j
            h = reduced(t(i), g(j), inv(g(r+1)))
            if j > i:
                want = [(k, 1) for k in range(i, r, -1)]
            else:
                want = [(k, -1) for k in range(i+1, r+1)]
            assert cover(h) == want
            assert conj(t(i), t(j)) == conj(h, t(r))
            # Erase loops outside i+|i-j| Z and compress the line.
            d = abs(i-j)
            compact = [(q-i, p) for q, p in want if (q-i) % d == 0]
            assert compact == ([(0, 1)] if j > i else [(d, -1)])
            if d == 1:
                assert t(r) == conj(inv(t(i)) if j > i else t(i), t(j))
    print("Schreier generators and 1640 ordered conjugation pairs: OK")


def mat(A, B):
    (a, b, c, d), (e, f, g1, h) = A, B
    return (a*e+b*g1, a*f+b*h, c*e+d*g1, c*f+d*h)


def act(A, v):
    a, b, c, d = A
    x, y = v
    return a*x+b*y, c*x+d*y


identity = (1, 0, 0, 1)
splus, sminus = (5, -6, 4, -5), (5, 6, -4, -5)
rho, back = (5, 6, 4, 5), (5, -6, -4, 5)


def power(i):
    T = rho if i >= 0 else back
    a = identity
    for _ in range(abs(i)):
        a = mat(a, T)
    return a


def orbit(i):
    return act(power(i), (1, 1))


def chi(u, v):
    return -4*u[0]*v[0]+6*u[1]*v[1]


def lattice():
    assert mat(rho, back) == identity
    assert mat(splus, sminus) == power(2)
    assert mat(mat(splus, rho), splus) == back
    for i in range(-32, 33):
        a, b = orbit(i)
        G = identity
        for letter in g(i):
            G = mat(G, splus if abs(letter) == 1 else sminus)
        assert (a, b) == act(G, (1, (-1)**(i % 2)))
        assert a % 2 == b % 2 == 1 and 3*b*b-2*a*a == 1
        for j in range(-32, 33):
            c, d = orbit(j)
            q = chi((a, b), (c, d))
            assert q == 2*power(i-j)[0]
            assert i == j or abs(q) >= 10
            assert (q*a-c, q*b-d) == orbit(2*i-j)
    print("integral reflection orbits, 4225 pairings and double reflection: OK")


def valuation(n, p):
    assert n
    out = 0
    while n % p == 0:
        out += 1
        n //= p
    return out


def powers():
    def C(m):
        return orbit((m-1)//2)[1]

    for m in range(1, 120, 2):
        assert C(3*m) == 3*C(m)*(4*C(m)**2-1)
    assert [C(3**s) for s in range(3)] == [1, 9, 8721]
    for s in range(1, 8):
        assert valuation(C(3**s), 3) == s+1

    good = []
    for p in range(5, 250):
        if any(p % r == 0 for r in range(2, p)):
            continue
        # alpha = 5+2 sqrt(6) inside F_p[t]/(t^2-6).
        a, b = 1, 0
        first = None
        for d in range(1, p+2):
            a, b = (5*a+12*b) % p, (2*a+5*b) % p
            if d % 2 and C(d) % p == 0 and first is None:
                first = d
            if (a, b) == (1, 0):
                break
        else:
            raise AssertionError(p)
        if p % 24 in (17, 19):
            assert d % 4 == 2
        if d % 4 == 2:
            assert first == d//2
            v = valuation(C(first), p)
            assert valuation(C(first*p), p) == v+1
            good.append((p, first, v))
        else:
            assert first is None
    print("arithmetic progressions (p, first odd m, valuation) up to 250:", good)


def rotations():
    def reflection(i):
        a, b = orbit(i)
        return 1+4*a*a, -6*a*b, 4*a*b, 1-6*b*b

    assert power(2)[2]//4 == 10 and power(2)[0] % 5 == 4
    assert power(3)[2]//4 == 99 and valuation(power(6)[2]//4, 3) == 2
    for m in range(-40, 41):
        A, _, k, _ = power(m)
        B = k//4
        assert A*A-24*B*B == 1
        assert power(2*m)[0] == 2*A*A-1
        assert power(2*m)[2]//4 == 2*A*B
        for i in range(-20, 21):
            assert mat(reflection(i+m), reflection(i)) == power(2*m)
            assert orbit(i+m)[1] == 4*B*orbit(i)[0]+A*orbit(i)[1]
    print("3321 rotation factorizations and the examples in p=3,5: OK")


if __name__ == "__main__":
    monodromy()
    lattice()
    powers()
    rotations()
