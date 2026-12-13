"""An F2 certificate of a mixed integral SO form of weight 288.
Run beside verify_e12_so_ordinary.py with assertions enabled."""
from functools import lru_cache
from collections import defaultdict
from verify_e12_so_ordinary import P, memo, pivots, deg, mask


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
        v ^= basis[key]


def mul(a, b):
    out = set()
    for x in a:
        out ^= {x+y for y in b}
    return out


mono = {}
other = []
for w in range(4, 73, 2):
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

terms = [(m, w) for (m, _), w in mono.items()]


@lru_cache(None)
def cost(m):
    if m == 0:
        return (0, 10)
    assert not (m & mask)  # tested exponents fit in the five low bits
    best = [999, 999]
    for a, w in terms:
        if ((m | mask)-a) & mask != mask:
            continue
        lo, hi = cost(m-a)
        if w % 4:
            lo, hi = hi, lo
        best[0] = min(best[0], lo+w)
        best[1] = min(best[1], hi+w)
    return tuple(best)


W = 288
# Repeated squaring in characteristic two.
polys = {}
for w, p in other:
    for i in range(4):
        if w << i > W:
            break
        q = tuple(sorted(x << i for x in p))
        key = (q, (w << i) % 4)
        polys[key] = min(polys.get(key, 999), w << i)
Z = defaultdict(list)
for (q, _), w in polys.items():
    for m in q:
        if not (m & mask):
            Z[m].append((w, q))


def relations(x):
    for m, candidates in Z.items():
        if ((x | mask)-m) & mask != mask:
            continue
        k = x-m
        c = cost(k)
        for w, p in candidates:
            if w+c[(w//2) % 2] > W:
                continue
            assert all(deg(k+t) <= W for t in p)
            yield {k+t for t in p if cost(k+t)[0] > W}


q = {x for x in P if cost(x)[0] > W}
rows, seen = {}, set()
print("tables", len(terms), len(other), len(polys), len(q), flush=True)
assert [len(terms), len(other), len(polys), len(q)] == [289,254,679,378]
for count, dimension, nleft in [(80,2316,229),(160,4526,116),(240,6019,13),(253,6281,0)]:
    for x in sorted(q-seen)[:80]:
        seen.add(x)
        for row in relations(x):
            insert(row, rows)
    q = remainder(q, rows)
    assert (len(seen), len(rows), len(q)) == (count, dimension, nleft)
    print("seen, rank, residual", len(seen), len(rows), len(q), flush=True)
assert not q
