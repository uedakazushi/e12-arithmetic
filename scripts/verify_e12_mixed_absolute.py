"""Checks finite inputs to thm:ams-mixed-absolute, over the integers.

Only incidence combinatorics and signed formal sums are checked.  This
does not replace regularity, compactness or determinant-line arguments.
"""
from collections import Counter
from itertools import permutations, product
from math import prod


letters = (0, 1, 2, 3)
orders = tuple(permutations(letters))


def inversions(word):
    return sum(i > j for r, i in enumerate(word) for j in word[r + 1:])


def check_incidence():
    # Each coordinate belongs to one of two or three nonempty blocks.
    for t, expected in [(2, 14), (3, 36), (4, 24)]:
        n = 0
        for labels in product(range(t), repeat=4):
            if len(set(labels)) != t:
                continue
            sizes = [labels.count(i) for i in range(t)]
            # p_K = -E_K after normalization. Test the critical signs.
            E = [[4 * int(i == j) - sizes[i] for j in labels]
                 for i in range(t)]
            assert all(sum(row) == 0 for row in E)
            assert all(sum(col) == 0 for col in zip(*E))
            for i in range(t):
                assert [x > 0 for x in E[i]] == [i == j for j in labels]
            # Generic pole coordinates: leading coefficient at infinity.
            poles = (0, 1, 3, 10)[:t]
            v = [sum(poles[i] * E[i][j] for i in range(t)) for j in letters]
            assert all((v[i] < v[j]) == (labels[i] < labels[j])
                       for i in letters for j in letters)
            n += 1
        assert n == expected
    # A4 transitivity on ordered pairs.
    assert len({p[:2] for p in orders if inversions(p) % 2 == 0}) == 12
    print("ordered partitions: 14, 36, 24; even permutations cover 12 pairs")


def check_mixed(eta):
    xi = -eta
    sums = Counter()
    for order in orders:
        sign = xi ** inversions(order)
        for cut in range(5):
            word = tuple(("X" if i < cut else "Y", k)
                         for i, k in enumerate(order))
            word = word[:cut] + (("A",),) + word[cut:]
            for r in range(4):
                left, right = word[r:r+2]
                # Only A is odd after suspension.
                earlier = (-1) ** int(cut < r)
                if left[0] == right[0]:
                    a, b = left[1], right[1]
                    arrow = (left[0], min(a, b), max(a, b))
                    coefficient = -1 if a < b else -eta
                elif left[0] == "A":
                    arrow = ("M", right[1])
                    coefficient = 1
                else:
                    assert right[0] == "A"
                    arrow = ("M", left[1])
                    coefficient = -1
                reduced = word[:r] + (arrow,) + word[r+2:]
                sums[reduced] += sign * earlier * coefficient
            if cut == 0:
                sums[("Y4", order)] -= sign
            if cut == 4:
                sums[("X4", order)] += sign
    remaining = {key: x for key, x in sums.items() if x}
    assert len(remaining) == 48
    for order in orders:
        assert remaining["X4", order] == xi ** inversions(order)
        assert remaining["Y4", order] == -xi ** inversions(order)


def check_repeat(eta, letter):
    xi = -eta
    words = sorted(set(permutations(letters + (letter,))))
    assert len(words) == 60
    sums = Counter()
    for word in words:
        sign = xi ** inversions(word)
        for r in range(4):
            a, b = word[r:r+2]
            if a == b:
                continue
            rest = word[:r] + ((min(a, b), max(a, b)),) + word[r+2:]
            sums[rest] += -sign * (1 if a < b else eta)
        if set(word[:4]) == set(letters):
            sums["out", word[:4]] += sign
        if set(word[1:]) == set(letters):
            sums["out", word[1:]] -= sign
    expected = xi ** (3-letter) - xi ** letter
    for order in orders:
        value = sums.pop(("out", order), 0)
        assert value == expected * xi ** inversions(order)
    assert all(not x for x in sums.values())
    assert (expected == 0) == (eta == -1)


if __name__ == "__main__":
    check_incidence()
    for eta in (-1, 1):
        check_mixed(eta)
        for letter in letters:
            check_repeat(eta, letter)
        print(f"eta={eta}: 120 mixed words; 4 x 60 ordinary words OK")
    for gamma, tau in product((-1, 1), repeat=2):
        q, tau0, tau2 = -gamma, tau, tau
        assert prod((tau0, tau2, q, gamma)) == -1
    print("all four residual basis choices give s=-1")
