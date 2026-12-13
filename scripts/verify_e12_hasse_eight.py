#!/usr/bin/env python3
"""Second binary height coefficient from eight inputs on the spherical grid.

Python standard library + verify_e12_hasse_support.py. All linear algebra
in this script is over F_2. read_second uses no transfer, polynomial or
universal-family data once its coefficient functional has been certified.
"""
from collections import Counter
from functools import lru_cache
from random import Random

from verify_e12_hasse_support import rows, boundary, steps, move, binary


PATTERNS = ('1133', '1233', '1323', '1331', '2233', '2332',
            '3132', '3311', '3312', '3322', '11132', '13222')


# Compute the mixed ac term of the transfer for z^2 + a y^3 + c w^3 x^3 z.
# A term denotes l_I eps_J times a monomial. The exponent of w,x,z is
# stored in three nibbles, total n for y. ac stores c=1 and a=4 as bits.
# Only the ac coefficient is needed, so both squares are set equal to 0.
def multiply(left, right):
    i, j, m, n, ac = left
    k, l, o, p, bd = right
    if ac & bd:
        return
    bits = j & k
    d = bits
    while True:
        if not (j ^ d) & l:
            r = i & (k ^ d)
            if not (r & 2 or (ac | bd) & r):
                yield (i ^ k ^ d, j ^ d ^ l, m+o+(0x131 if r & 1 else 0),
                       n+p+int(bool(r & 4)), ac | bd | (r & 5))
        if not d:
            break
        d = (d-1) & bits


def hom(term, reverse):
    i, j, m, n, ac = term
    order = ((1, 1), (2, 0x10), (4, 0), (8, 0x100))
    for bit, part in (reversed(order) if reverse else order):
        if j & bit:
            return None
        exponent = n if bit == 4 else m & (15*part)
        if exponent:
            return i, j | bit, m-part, n-int(bit == 4), ac
    return None


@lru_cache(None)
def lift(word, reverse):
    if len(word) == 1:
        return ((word[0], 0, 0, 0, 0),)
    out = set()
    for term in branch(word, reverse):
        h = hom(term, reverse)
        if h is not None:
            out.symmetric_difference_update((h,))
    return tuple(out)


def branch(word, reverse):
    for j in range(1, len(word)):
        for a in lift(word[:j], reverse):
            for b in lift(word[j:], reverse):
                yield from multiply(a, b)


@lru_cache(None)
def symbol(word, v, reverse=False):
    return sum(x == (v, 0, 0, 0, 5) for x in branch(word, reverse)) % 2


def mask(text):
    return sum(int(a) << (2*i) for i, a in enumerate(text))


def support(row):
    s, word, _ = row
    value = 0
    for x in (0, *word):
        s = move(s, x)
        value |= 1 << (s[0]*2 + s[1])
    return value


def matrix8():
    # Only precompute columns touched by rows. An unused column evaluates
    # to zero in all our tests. Zero equations are kept for the row counts.
    index = {}
    matrix = []
    for row in rows('333333', 8, 6):
        cols = tuple(index.setdefault(k, len(index)) for k, v in boundary(row).items()
                     if v % 2)
        matrix.append((support(row), cols, symbol(*row[1:]), row))
    return matrix


def certificate(t, matrix, positive):
    """Return L with L B8=0, L V8=1, or check a solution B8 h=V8."""
    m = mask(t)
    sub = [(a, b, row) for u, a, b, row in matrix if not (u & ~m)]
    pivots, history = {}, []
    witness = None
    for j, (a0, b, _) in enumerate(sub):
        a, path = set(a0), []
        history.append(path)
        while a:
            k = max(a)
            if k not in pivots:
                pivots[k] = (a, b, j)
                break
            z, c, i = pivots[k]
            path.append(i)
            a ^= z
            b ^= c
        if not a and b and witness is None:
            witness = {j}
            for i in range(j, -1, -1):
                if i in witness:
                    witness.symmetric_difference_update(history[i])
    if not positive:
        assert witness is None
        g = set()
        for k in sorted(pivots):
            a, b, _ = pivots[k]
            if (b + len(a & g)) % 2:
                g.add(k)
        assert all(sum(k in g for k in a) % 2 == b for a, b, _ in sub)
        return None
    assert witness is not None
    cert = [sub[j][2] for j in sorted(witness)]
    assert sum(symbol(*row[1:]) for row in cert) % 2 == 1
    # The same linear form must read 1 if the Koszul order is reversed.
    assert sum(symbol(*r[1:], reverse=True) for r in cert) % 2 == 1
    test = set()
    for row in cert:
        test.symmetric_difference_update(k for k, v in boundary(row).items() if v % 2)
    assert not test
    print(t, 'rows8,rank8,V8,L:', len(sub), len(pivots), sum(b for _, b, _ in sub), len(cert))
    return cert


def system(t, n, drop, rhs=None):
    pivots = {}
    count = 0
    for row in rows(t, n, drop):
        count += 1
        a = {k for k, v in boundary(row).items() if v % 2}
        b = 0 if rhs is None else rhs(row)
        while a:
            i = max(a)
            if i not in pivots:
                pivots[i] = a, b
                break
            z, c = pivots[i]
            a ^= z
            b ^= c
        assert a or not b
    sol = set()
    for k in sorted(pivots):
        a, b = pivots[k]
        if (b + len(a & sol)) % 2:
            sol.add(k)
    return count, len(pivots), sol


def insert(row, f, *args):
    """f{g1,...,gs}. Each gi is a pair (arity,set of nonzero entries)."""
    s, xs, v = row

    def rec(start, word, first, pos):
        if pos == len(args):
            return int((s, word, v) in f)
        n, g = args[pos]
        ans = 0
        for j in range(first, len(word)-n+1):
            for a in steps:
                if (start, word[j:j+n], a) in g:
                    ans ^= rec(move(start, a), word[:j]+(a,)+word[j+n:], j+1, pos+1)
            start = move(start, word[j])
        return ans

    return rec(s, xs, 0, 0)


def cup(row, i, g, f):
    s, xs, v = row
    u = s
    for a in xs[:i]:
        u = move(u, a)
    return sum((s, xs[:i], a) in g and (u, xs[i:], a ^ v) in f
               and bool(binary(a, a ^ v)) for a in (0, *steps)) % 2


def corr6(row, b4, g):
    return insert(row, b4, (3, g)) ^ cup(row, 3, g, g)


def corr8(row, b4, b6, g, f):
    return (insert(row, b6, (3, g)) ^ insert(row, b4, (5, f))
            ^ insert(row, b4, (3, g), (3, g))
            ^ cup(row, 3, g, f) ^ cup(row, 5, f, g))


def read_second(t, cert, b4, b6, b8):
    """Each b is the set of entries whose scalar in F_2 is 1."""
    g = system(t, 4, 2, lambda row: int(row in b4))[2]
    f = system(t, 6, 4, lambda row: (row in b6) ^ corr6(row, b4, g))[2]
    return sum((row in b8) ^ corr8(row, b4, b6, g, f) for row in cert) % 2


# Zero-based indices in rows("1331", 8, 6), ordered by vertex and
# lexicographic sequence of masks, with the zero mask for the unit.
# These constants allow the reader to run without any Tate computation.
INDICES_1331 = (
    5, 19, 60, 83, 108, 110, 184, 210, 220, 222, 262, 360, 409, 462, 465, 591, 614,
    639, 641, 715, 741, 751, 753, 793, 875, 898, 923, 925, 1009, 1011, 1017, 1297,
    1301, 1303, 1328, 1332, 1334, 1725, 1774, 1827, 1830, 1924, 1927, 1931, 1933, 2148,
    2163, 2165, 2171, 2212, 2214, 2220, 2346, 2350, 2352, 2377, 2381, 2383, 2423, 2427,
    2429, 2484, 2499, 2501, 2507, 2548, 2550, 2556, 2961, 2963, 2984, 2987, 2991, 2993,
    3029, 3032, 3036, 3038, 3248, 3604, 3680, 3691, 3886, 4155, 4166, 4715, 4915, 5019,
    5121, 5126, 5131, 5136, 5777, 5853, 5864, 6059, 6328, 6339, 7008, 7084, 7095, 7290,
    7391, 7394, 7405, 7445, 7456, 7476, 7505, 7508, 7519, 7692, 7702, 7721, 8562, 8581,
    8592, 8673, 8692, 8703, 10160, 10360, 10464, 10566, 10571, 10576, 10581, 10838,
    10848, 10867, 10910, 10915, 10920, 10925, 10931, 10933, 10938, 10942, 10943, 10944,
    10949, 10959, 10978, 12741, 15014, 15692, 15711, 15742, 17609, 18284, 18430, 18449,
    18793, 18796, 19248, 19267, 20129, 20452, 20631, 20634, 20783, 20786, 20792, 20796,
    20799, 20805, 24403, 24409, 24410, 27609
)


def fixed_certificate():
    positions = set(INDICES_1331)
    return [row for j, row in enumerate(rows("1331", 8, 6)) if j in positions]


def read_1331(b4, b6, b8):
    return read_second("1331", fixed_certificate(), b4, b6, b8)


def test_gauge(t, cert):
    rng = Random(179)
    g = {e for e in rows(t, 3, 2) if rng.randrange(2)}
    f = {e for e in rows(t, 5, 4) if rng.randrange(2)}

    def d(e, a):
        return sum(v for k, v in boundary(e).items() if k in a) % 2

    b4 = {e for e in rows(t, 4, 2) if d(e, g)}
    b6 = {e for e in rows(t, 6, 4) if d(e, f) ^ corr6(e, b4, g)}
    # Readout accesses b8 only on the certificate.
    b8 = {e for e in cert if symbol(*e[1:]) ^ corr8(e, b4, b6, g, f)}
    assert read_second(t, cert, b4, b6, b8) == 1
    b8 ^= {e for e in cert if symbol(*e[1:])}
    assert read_second(t, cert, b4, b6, b8) == 0


def verify():
    good = [mask(t) << (2*k) for t in PATTERNS for k in range(7-len(t))]
    assert len(set(good)) == len(good) == 34 and all(m.bit_count() == 6 for m in good)
    bad = {m for m in range(4096) if not any(m & s == s for s in good)}
    maximal = [m for m in bad if not any((m | (1 << i)) in bad for i in range(12)
                                        if not m & (1 << i))]
    assert len(bad) == 3446 and len(maximal) == 55
    counts = Counter(m.bit_count() for m in range(4096) if m not in bad)
    print('Sufficient by size:', sorted(counts.items()))
    assert all('33' in p or '132' in p for p in PATTERNS)
    matrix = matrix8()
    for t in PATTERNS:
        count, r, _ = system(t, 6, 4)
        _, q, _ = system(t, 7, 4)
        assert r + q == count
        print(t, 'rows6,rank6,rank7:', count, r, q)
        cert = certificate(t, matrix, True)
        if t == '1331':
            assert cert == fixed_certificate()
            test_gauge(t, cert)
        if t in ('1133', '11132'):
            test_gauge(t, cert)
    for m in maximal:
        certificate(''.join(str((m >> (2*i)) & 3) for i in range(6)), matrix, False)
    print('34 minimal and 650 sufficient subsets. All 55 maximal failures certified.')


if __name__ == '__main__':
    verify()
