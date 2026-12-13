"""Check the integral Cech homotopies and the cyclic primitive mod-2 obstruction.

The second test constructs a closed one-form modulo two and divides its
*integral differential* by two. It tests membership in the image in degree
two independently by binary elimination. No sign division is used in F_2.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product


def sign(n):
    return (-1)**n


def faces(a):
    for j in range(len(a) if len(a) > 1 else 0):
        yield a[:j]+a[j+1:], sign(j)


def add(v, w, factor=1):
    for key, value in w.items():
        v[key] += factor*value
        if not v[key]:
            del v[key]


def boundary(v):
    out = Counter()
    for (a, b), k in v.items():
        for c, l in faces(a):
            out[c, b] += l*k
        for c, l in faces(b):
            out[a, c] += sign(len(a)-1)*l*k
    return Counter(
        {key: value for key, value in out.items() if value})


def cone(v, start):
    out = Counter()
    for (a, b), m in v.items():
        if a[0] != start:
            out[(start,)+a, b] += m
        if len(a) == 1 and b[0] != start:
            out[(start,), (start,)+b] += m
    return Counter({key: value for key, value in out.items() if value})


@lru_cache(None)
def diagonal(j, face):
    if not j:
        return Counter({(face[:i+1], face[i:]): 1 for i in range(len(face))})
    prev = diagonal(j-1, face)
    z = prev.copy()
    for (a, b), val in prev.items():
        z[b, a] += sign(j+(len(a)-1)*(len(b)-1))*val
    for subface, val in faces(face):
        add(z, diagonal(j, subface), sign(j)*val)
    result = cone(z, face[0])
    assert boundary(result) == z
    return result


N = 10
basis = range(N)
e, f = N, N+1


def orbit(word):
    return {word[i:]+word[:i] for i in range(3)}


def q(i, j):
    return int(i ^ j == 1)


def act(i, word):
    for j, a in enumerate(word):
        if a == e or (a in basis and q(i, a)):
            w = word[:j]+(i if a == e else f,)+word[j+1:]
            yield w, 1 if a == e else -1


def diff(degree, v):
    out = Counter()
    for (directions, word), value in v.items():
        assert len(directions) == degree
        for i in basis:
            if i not in directions:
                I = tuple(sorted((i,)+directions))
                for w, c in act(i, word):
                    out[I, w] += value*sign(I.index(i))*c
    return Counter({key: val for key, val in out.items() if val})


def columns(r):
    weight = [1]*N + [2, 0]
    for w in product(range(N+2), repeat=3):
        if sum(weight[i] for i in w) != 4-r or w != min(orbit(w)):
            continue
        for I in combinations(basis, r):
            yield diff(r, {(I, a): 1 for a in orbit(w)})


def witness():
    # First argument chosen relative to the smallest letter in the multiset.
    def A(i, j, a, l):
        rest = [j, a, l]
        b = min(i, *rest)
        if b == i:
            return 0
        rest.remove(b)
        c, d = rest
        return (q(b, d)*q(i, c) + q(i, d)*q(b, c)) % 2

    h = Counter()
    for i in basis:
        for w in orbit((e, i, f)):
            h[(i,), w] += 1
    for i, j, a, l in product(basis, repeat=4):
        assert (A(i, j, a, l) - A(j, i, a, l)
                - q(j, l)*q(i, a) + q(i, l)*q(j, a)) % 2 == 0
        if A(i, j, a, l):
            h[(i,), (j ^ 1, l ^ 1, a ^ 1)] = 1
    d = diff(1, h)
    assert all(v % 2 == 0 for v in d.values())
    half = {w: m//2 for w, m in d.items()}
    assert not diff(2, half)
    return half


def eliminate(r, extra=None):
    rows, piv = {}, {}
    number = 0

    def reduce(v):
        mask = 0
        for key, val in v.items():
            if val % 2:
                mask ^= 1 << rows.setdefault(key, len(rows))
        while mask and mask.bit_length() in piv:
            mask ^= piv[mask.bit_length()]
        return mask

    for v in columns(r):
        number += 1
        mask = reduce(v)
        if mask:
            piv[mask.bit_length()] = mask
    if extra is not None:
        assert reduce(extra) != 0
    return number, len(piv)


def two_directions(v):
    # Evaluate on the first hyperbolic pair, using its dual pair in W.
    def coeff(w):
        return v.get(((0, 1), w), 0)
    return coeff((1, 0, f)) - coeff((0, 1, f)) + coeff((f, f, e))


if __name__ == '__main__':
    for n in range(9):
        face = tuple(range(n+1))
        for j in (1, 2):
            diagonal(j, face)
    top = (0, 1, 2)
    assert diagonal(2, top) == {(top, top): 1}
    print('Higher diagonals: boundary identities through dimension 8, top sign +1')
    print('Cyclic columns, ranks and mod-2 Bockstein test')
    assert (zero := eliminate(0)) == (101, 101)
    assert (one := eliminate(1, witness())) == (3600, 2784)
    print(zero, one, 'H^1 dimension', one[0]-one[1]-zero[1])
    print('The integral half is closed and nonzero modulo boundaries mod 2.')
    values = {two_directions(col) for col in columns(1)}
    detected = two_directions(witness())
    assert values == {-2, 0, 2} and detected == -1
    print('Two directions: image on columns', sorted(values), 'on witness', detected)
