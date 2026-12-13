"""Exact tests for the restriction of the integral invariant algebra to the arc.

Run with Python 3 beside verify_e12_so_ordinary.py and e12_so_arc_products.txt.
The certificate contains only indices of products. All pivots are recomputed
modulo a tracked positive power of two. Variable indices use six-bit slots.
Through weight 96 every variable has exponent <=16, also before reduction.
"""
from collections import defaultdict
from pathlib import Path

from verify_e12_so_ordinary import b, d, deg, g, h, seeds

LIMIT = 96
START = 128


def arc_image(row, weight):
    """Coordinates are powers of t,c,e,f,b_*,l,u. Remove u after cancellation."""
    out = set()
    for m, coefficient in row.items():
        if not coefficient & 1 or any((m // v) & 63 for v in (b, d, h, g[0])):
            continue
        a1, a2, a3, a4, a5, a6 = [(m // g[i]) & 63 for i in range(1, 7)]
        for i in range(a4+1):
            if i & a4 != i:
                continue
            for j in range(a5+1):
                if j & a5 != j:
                    continue
                for k in range(a6+1):
                    if k & a6 != k:
                        continue
                    u = weight-deg(m)-2*a2-a4-i-j-3*a6-3*k
                    out ^= {(a4-i+j+3*a6+k, a1, 2*a2+a4-i,
                             2*i+j, a3, a5-j, u)}
    assert all(x[-1] >= 0 for x in out)
    return {x[:-1] for x in out if x[-1] == 0}


def verify():
    products = defaultdict(list)
    path = Path(__file__).with_name("e12_so_arc_products.txt")
    for line in path.read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        weight, left, right = map(int, line.split())
        assert 4 <= weight <= LIMIT and weight % 2 == 0
        products[weight].append((left, right))
    base = dict(seeds)
    assert len(base) == len(seeds) == 11
    dimensions = [1]+[0]*LIMIT
    for degree in base:
        for n in range(degree, LIMIT+1):
            dimensions[n] += dimensions[n-degree]

    tables = [{}, {}]
    rows = []
    images = {}

    def insert(weight, p, precision):
        table = tables[(weight//2) % 2]
        while True:
            pivot = max((x for x, value in p.items() if value & 1), default=None)
            if pivot is None:
                bits = 0
                for value in p.values():
                    bits |= value
                assert bits
                drop = (bits & -bits).bit_length()-1
                assert 0 < drop < precision
                precision -= drop
                p = {x: s >> drop for x, s in p.items() if s >> drop}
                continue
            if pivot not in table:
                modulus = 1 << precision
                inv = pow(p[pivot], -1, modulus)
                row = {x: s*inv % modulus for x, s in p.items() if s % modulus}
                assert all(deg(m) <= weight for m in row)
                table[pivot] = (precision, row)
                rows.append((weight, precision, row))
                image = arc_image(row, weight)
                if image:
                    images.setdefault(weight, []).append(image)
                return
            level, other = table[pivot]
            precision = min(precision, level)
            mask = (1 << precision)-1
            factor = p[pivot]
            for x, z in other.items():
                p[x] = (p.get(x, 0)-factor*z) & mask

    insert(0, {0: 1}, START)
    for weight in range(4, LIMIT+1, 2):
        for a, c in products[weight]:
            assert 0 <= a < len(rows) and 0 <= c < len(rows)
            wa, na, pa = rows[a]
            wc, nc, pc = rows[c]
            assert wa+wc == weight
            p = defaultdict(int)
            for x, j in pa.items():
                for y, z in pc.items():
                    p[x+y] += j*z
            insert(weight, p, min(na, nc))
        if weight in base and weight != 4:
            insert(weight, base[weight].copy(), START)
        assert len(tables[(weight//2) % 2]) == dimensions[weight]

    def rank(vectors):
        pivots = {}
        for row in vectors:
            v = set(row)
            while v:
                key = max(v)
                if key not in pivots:
                    pivots[key] = v
                    break
                v ^= pivots[key]
        return len(pivots)

    for weight in range(LIMIT+1):
        expected = [{(4*i+8*k, 0, 4*k, 4*j, 0, 0)}
                    for i in range(9) for j in range(3) for k in range(2)
                    if 12*i + 40*j + 88*k == weight]
        actual = images.get(weight, [])
        assert rank(actual) == len(expected) == rank(actual + expected)
        if expected:
            print(weight, "image basis in t,c,e,f,b,l:", expected)
    assert len(rows) == 1461
    print("rows:", len(rows), "final ranks:", dimensions[94], dimensions[96])
    print("minimum precision:", min(x[1] for x in rows))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    verify()
