"""An F2 certificate of mixed integral SO forms of weights 284 and 286.
Run beside verify_e12_so_ordinary.py with assertions enabled."""
from functools import lru_cache
from collections import defaultdict
from verify_e12_so_ordinary import P, memo, pivots, deg, mask, g


def remainder(v, basis):
    left = set()
    while v:
        key = max(v)
        if key in basis:
            v ^= basis[key]
        else:
            left.add(key)
            v.remove(key)
    return left


def insert(v, basis):
    while v:
        key = max(v)
        if key not in basis:
            basis[key] = v
            return
        if len(v) < len(basis[key]):
            v, basis[key] = basis[key], v
        v ^= basis[key]


def mul(a, b):
    out = set()
    for x in a:
        out ^= {x+y for y in b}
    return out


mono = {}
other = []
for w in range(4, 93, 2):
    if w <= 64:
        if w not in memo:
            memo[w] = pivots(w)
        rows = memo[w]
    else:
        rows = {}
        for j in range(4, w//2+1, 2):
            for p in memo[j].values():
                for q in memo[w-j].values():
                    insert(mul(p, q), rows)
    reduced = {}
    for m, p in sorted(rows.items()):
        q = remainder(p.copy(), reduced)
        assert max(q) == m and all(deg(k) <= w for k in q)
        if m and len(q) == 1:
            mono.setdefault((m, w % 4), w)
        if len(q) > 1:
            other.append((w, q))
        reduced[m] = q
    memo[w] = reduced

# Compute the entire square-root space through weight 32. The full
# saturated computation (not just products) is used through weight 64.
memo[0] = {0: {0}}
memo[2] = {}
odd = sum(1 << (6*i) for i in range(10))
expected = [(1,1), (0,1), (1,1), (0,1), (1,1), (1,1), (2,2), (1,2),
            (3,3), (2,3), (4,4), (4,5), (6,7), (5,7), (9,9), (8,10),
            (12,12)]
for n in range(0, 33, 2):
    span, nonsquare = {}, {}
    for k in (n, n-2):
        for p in memo.get(k, {}).values():
            insert(p.copy(), span)
    for p in memo[2*n].values():
        insert({m for m in p if m & odd}, nonsquare)
    roots = len(memo[2*n]) - len(nonsquare)
    pair = len(memo[n]), len(span)
    assert pair == expected[n//2] and roots == len(span) + (n == 28)
    print("n, R, R[u^2], roots", n, *pair, roots)
    if n == 28:
        assert remainder({g[3]}, span)
        assert not remainder({2*g[3]}, memo[56])
for w in (30, 32):
    assert not remainder({g[3]}, memo[w])


for W, cutoff in ((284, 92), (286, 88)):
    terms = [(m, w) for (m, _), w in mono.items() if w <= cutoff]

    index = defaultdict(list)
    for m, w in terms:
        for i in range(10):
            if (m >> (6*i)) & 63:
                index[i].append((m, w))

    def divides(a, m):
        # Exponent of g6 may exceed 31. All others are < 32 by weight.
        return a % 64 <= m % 64 and ((m | mask)-(a-a%64)) & mask == mask

    @lru_cache(None)
    def cost(m):
        if m == 0:
            return (0, 10)
        assert not (m & (mask-32))
        best = [999, 999]
        # Any factorization must cover the highest occupied variable.
        for a, w in index[(m.bit_length()-1)//6]:
            if not divides(a, m):
                continue
            lo, hi = cost(m-a)
            if w % 4:
                lo, hi = hi, lo
            best[0] = min(best[0], lo+w)
            best[1] = min(best[1], hi+w)
        return tuple(best)

    # Repeated squaring in characteristic two.
    polys = {}
    for w, p in other:
        if w > cutoff:
            continue
        for i in range(4):
            if w << i > W:
                break
            q = tuple(sorted(x << i for x in p))
            key = (q, (w << i) % 4)
            polys[key] = min(polys.get(key, 999), w << i)
    Z = defaultdict(list)
    for (q, _), w in polys.items():
        for m in q:
            assert not m & (mask-32)
            Z[m].append((w, q))

    def relations(x):
        for m, candidates in Z.items():
            if not divides(m, x):
                continue
            k = x-m
            c = cost(k)
            for w, p in candidates:
                if w+c[(W//2 - w//2) % 2] > W:
                    continue
                assert deg(k) + w <= W
                yield {k+t for t in p if cost(k+t)[(W//2) % 2] > W}

    q = {x for x in P if cost(x)[(W//2) % 2] > W}
    rows, seen = {}, set()
    print("tables", len(terms), sum(w <= cutoff for w, _ in other), len(polys), len(q), flush=True)

    for i in range(9):
        for x in sorted(q-seen, reverse=True)[:60]:
            seen.add(x)
            for row in relations(x):
                insert(row, rows)
        q = remainder(q, rows)
        print("seen, rank, residual", len(seen), len(rows), len(q), flush=True)
        if not q:
            break
    assert not q
    assert (len(seen), len(rows)) == {284: (504, 24255), 286: (439, 21166)}[W]
