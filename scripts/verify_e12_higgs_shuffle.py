"""Exact three-term Koszul tests for the ten Kodaira--Spencer directions.

No finite-field sampling.  We certify the maximum possible rank by
column operations over Z[1/3]. The columns of a fixed torus weight
do not meet those of other weights. Signed permutations of the five
hyperbolic pairs identify their complexes, including shuffle.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product

E, F = 10, 11
STAGE = (1,) * 10 + (2, 0)


@lru_cache(None)
def weight(word):
    counts = [0] * 5
    for i in word:
        if i < E:
            counts[i // 2] += 1 - 2 * (i % 2)
    return tuple(counts)


@lru_cache(None)
def dominant(v):
    return min(v) >= 0 and tuple(sorted(v, reverse=True)) == v


def pieces(p, r, t):
    """Words of tensor stage t and exterior degree r, dominant weights only."""
    out = defaultdict(list)
    for word in product(range(12), repeat=p):
        if sum(STAGE[i] for i in word) != t:
            continue
        w = weight(word)
        for form in combinations(range(10), r):
            v = tuple(a - b for a, b in zip(w, weight(form)))
            if dominant(v):
                out[v].append((word, form))
    return out


def differential(word, form):
    for h, a in enumerate(word):
        directions = range(10) if a == E else (a ^ 1,) if a != F else ()
        for i in directions:
            if i in form:
                continue
            v = word[:h] + (i if a == E else F,) + word[h+1:]
            J = tuple(sorted(form + (i,)))
            yield (v, J), (-1) ** (int(a != E) + sum(j < i for j in form))


def shuffle(word, form):
    a, b, c, d = word
    yield (word, form), 1
    yield ((b, a, c, d), form), -1
    yield ((c, a, b, d), form), 1


def column(terms, index):
    data = Counter()
    for x, coefficient in terms:
        data[index[x]] += coefficient
    return {i: c for i, c in data.items() if c}


def eliminate(cols, pivots, invert_three=False):
    """Reduce in increasing support order. A pivot column never changes.

    Its entries at earlier pivot rows are zero. Revisit put-aside
    columns if any pivot was added. Divide only a whole column by 3.
    """
    divisions = 0
    while cols:
        previous = len(pivots)
        later = []
        for v in sorted(cols, key=len):
            while v:
                i = next((j for j in v if j in pivots), None)
                if i is None:
                    i = next((j for j in v if abs(v[j]) == 1), None)
                    if i is None:
                        later.append(v)
                    else:
                        pivots[i] = {j: c * v[i] for j, c in v.items()}
                    break
                h = v[i]
                for j, c in pivots[i].items():
                    n = v.get(j, 0) - h * c
                    if n:
                        v[j] = n
                    else:
                        v.pop(j, None)
        cols = later
        if previous == len(pivots) and cols:
            if not invert_three:
                break
            before = divisions
            for v in cols:
                while all(c % 3 == 0 for c in v.values()):
                    for i in v:
                        v[i] //= 3
                    divisions += 1
            assert divisions > before, "no further unit pivot"
    return cols, divisions


def divide(vectors, n):
    assert all(c % n == 0 for v in vectors for c in v.values())
    return [{i: c // n for i, c in v.items()} for v in vectors]


def torsion(v, cols, current, idx, idx2):
    """Compute the exact cokernel torsion of d_- and the S4 action at 3."""
    pivots = {}
    left, _ = eliminate([dict(w) for w in cols], pivots)
    if not left:
        return (0, 0)
    r = len(pivots)
    two, _ = eliminate(divide(left, 2), pivots)
    s = len(pivots)
    print("d_-", v, "unit rank", r, "even columns", len(left),
          "after halving", s-r, "remaining", len(two))
    if not two:
        return (s-r, 0)
    assert v == (0,)*5 and len(two) == 34
    # d_- has been reduced to unit pivots plus 2 times a matrix
    # with unit pivots and a final block divisible by 3.
    gen = divide(two, 3)
    z = gen[0]
    assert len(z) == 34 and all(abs(c) == 1 for c in z.values())
    assert set(z).isdisjoint(pivots)
    dz = Counter()
    for i, n in z.items():
        for j, c in column(differential(*current[i]), idx2).items():
            dz[j] += n*c
    assert not any(dz.values())
    # At 3 the pivot columns before the last division generate the
    # full image modulo 3. Check z + tau(z) belongs to it for each tau.
    for h in range(3):
        vec = Counter(z)
        for i, n in z.items():
            x, J = current[i]
            y = list(x)
            y[h], y[h+1] = y[h+1], y[h]
            vec[idx[(tuple(y), J)]] += n
        for j, w in pivots.items():
            a = vec[j] % 3
            if a:
                for i, c in w.items():
                    vec[i] -= a*c
        assert all(n % 3 == 0 for n in vec.values())
    last, _ = eliminate(gen, pivots)
    assert not last and len(pivots) == s + 1
    print("generator of order 3 localized at 3: 34 terms, all adjacent swaps act by -1")
    return (s-r+1, 1)


def test(p, r, t):
    parts = [pieces(p, r+j, t-j) for j in (-1, 0, 1)]
    left, middle, right = parts
    elementary = {}
    total = 0
    divisions = 0
    for v, current in sorted(middle.items()):
        n = len(current)
        idx = {x: i for i, x in enumerate(current)}
        idx2 = {x: n+i for i, x in enumerate(right[v])}
        cols = [column(differential(*x), idx) for x in left[v]]
        if p == 4:
            pair = torsion(v, cols, current, idx, idx2)
            if pair != (0, 0):
                elementary[v] = pair
        for x in current:
            col = column(differential(*x), idx2)
            if p == 4:
                col.update(column(shuffle(*x), idx))
            cols.append(col)
        pivots = {}
        residual, k = eliminate(cols, pivots, invert_three=True)
        assert not residual and len(pivots) == n
        if p == 4:
            print("weight", v, "middle", n, "divisions", k)
        total += n
        divisions += k
    print((p, r, t), "blocks", len(middle), "pivots", total, "divisions", divisions)
    if p < 4:
        assert not divisions
    else:
        assert elementary == {(0, 0, 0, 0, 0): (4, 1),
                              (1, 1, 0, 0, 0): (1, 0),
                              (2, 0, 0, 0, 0): (1, 0)}
        assert divisions == 6257


if __name__ == "__main__":
    for params in ((1, 3, 0), (2, 3, 1), (3, 3, 2),
                   (2, 5, 0), (3, 5, 1), (3, 7, 0), (4, 3, 3)):
        test(*params)
