"""Integral six-letter check at 2.

The monomial expansion of the two-simplex trace is checked by listing
all cuts marked with pairwise disjoint exterior indices. No pointwise
sampling is used to infer polynomial identities.
"""

from collections import Counter
from itertools import combinations, permutations, product


def stages():
    rows = {}
    for a in range(5):
        rows[a] = [
            j
            for j in range(1, 12)
            if 0 <= 1 + 2 * a - j <= 4 and 0 <= 5 - 2 * a + j <= 2 * (4 - a)
        ]
    assert rows == {0: [1], 1: [1, 2, 3], 2: [1, 2, 3], 3: [3], 4: []}
    print("positive columns, length four", rows)
    words = Counter()
    for u in product(range(3), repeat=3):
        if 6 <= 2 * sum(u) <= 10:
            words[2 * sum(u), tuple(sorted(u))] += 1
    assert words == Counter(
        {
            (6, (0, 1, 2)): 6,
            (6, (1, 1, 1)): 1,
            (8, (0, 2, 2)): 3,
            (8, (1, 1, 2)): 3,
            (10, (1, 2, 2)): 3,
        }
    )
    print("ordered stage triples, length six", dict(sorted(words.items())))
    reps = set()
    for u in product(range(20), repeat=3):
        reps.add(min(u, u[1:] + u[:1], u[2:] + u[:2]))
    assert len(reps) == 2680


def parts(cuts):
    blocks = []
    for i in sorted(cuts):
        b = [i]
        while (b[-1] + 1) % 6 not in cuts:
            b.append((b[-1] + 1) % 6)
        blocks.append(tuple(b))
    return blocks


def mate(pair):
    return frozenset((tuple((i + 3) % 6 for i in b), I) for b, I in pair)


def coarse(pair):
    h = dict(pair)
    # For the word fvwfvw only: join each cut v|w when neither
    # singleton is part of an f-block, and take the union of labels.
    for i in [1, 4]:
        if (i,) in h and (i + 1,) in h:
            I = h.pop((i,)) + h.pop((i + 1,))
            h[(i, i + 1)] = tuple(sorted(I))
    return frozenset(h.items())


def check(word):
    n = 6 - word.count("f")
    colored = set()
    for z in range(1, 64):
        blocks = parts({i for i in range(6) if z >> i & 1})
        if any(sum(word[i] == "f" for i in b) >= 2 for b in blocks):
            continue
        for perm in permutations(range(n)):
            offset = 0
            pair = set()
            for b in blocks:
                width = sum(word[i] != "f" for i in b)
                I = tuple(sorted(perm[offset : offset + width]))
                pair.add((b, I))
                offset += width
            colored.add(frozenset(pair))
    for pair in colored:
        p = mate(pair)
        assert pair != p and p in colored
        assert sum(b[0] < 3 for b, I in list(pair) + list(p)) == len(pair)
        if n == 4:
            assert coarse(pair) != coarse(p)
            assert mate(coarse(pair)) == coarse(p)
            # Partition terms in the internal Cech differential and
            # adjacent-product terms have exactly matching refinements.
            for b, I in pair:
                if len(b) == 2 and all(word[i] != "f" for i in b):
                    for x, y in permutations(I):
                        refined = (pair - {(b, I)}) | {((b[0],), (x,)), ((b[1],), (y,))}
                        assert refined in colored and coarse(refined) == coarse(pair)
    print(word, "decorated partitions and free pairs", len(colored), len(colored) // 2)


def polynomial():
    # Determinants [ij] over F2, using parity sets of exponent lists.
    def times(A, B):
        C = set()
        for u, v in product(A, B):
            C.symmetric_difference_update([tuple(sorted(u + v))])
        return C

    def minor(i, j):
        return {tuple(sorted((2 * i, 2 * j + 1))), tuple(sorted((2 * i + 1, 2 * j)))}

    z = [minor(1, 2), minor(2, 0), minor(0, 1)]
    for k in range(2):
        A = set()
        for i in range(3):
            A ^= times({(2 * i + k,)}, z[i])
        assert not A
    D = set()
    for i, j in combinations(range(3), 2):
        D ^= times(minor(i, j), times(z[i], z[j]))
    assert D == times(z[0], times(z[1], z[2])) and D
    print("three-minor identity", len(D), "nonzero monomials")


def signs():
    # Coefficients of beta*theta_i*theta_j for i<j, with two
    # distinct formal derivative letters in a block of length three.
    def rot(u, j):
        return u[j:] + u[:j]

    U = (0, 1, 2)
    for i, j in product(range(3), repeat=2):
        A = U[:i] + (3,) + U[i + 1 :]
        B = U[:j] + (4,) + U[j + 1 :]
        expected = Counter()
        out = Counter()
        for k in range(6):
            expected[rot(A + B, k)] += (-1) ** k
        for k in range(3):
            out[rot(A + B, k)] += (-1) ** k
            out[rot(B + A, k)] -= (-1) ** k
        assert out == expected
    print("half-norm identity checked")


if __name__ == "__main__":
    stages()
    check("ffvffv")
    check("fvwfvw")
    polynomial()
    signs()


def arcs():
    circle = set(range(5))
    edges = [{i, (i + 1) % 5} for i in circle]
    for i, j in permutations(range(5), 2):
        assert any(i in a and j in b and not a & b for a, b in product(edges, repeat=2))
    assert (10**3 + 20) // 3 + 100 + 40 == 480


if __name__ == "__main__":
    arcs()
