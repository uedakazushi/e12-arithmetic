"""Minimum over F2 among 24-coordinate tests with six-direction indeterminacy."""
from collections import Counter
from itertools import combinations, product
from verify_e12_higgs_four_eight import CORE, rotate
from verify_e12_higgs_four_model import generator
from verify_e12_higgs_shuffle import STAGE, weight, differential


def cells(r,n=4):
    for w in product(CORE, repeat=n):
        if sum(STAGE[i] for i in w)!=n+2-r:
            continue
        for J in combinations(range(6),r):
            if weight(w)==weight(J):
                yield w,J


def main():
    # Zero torus weight suffices, since differential and rotation preserve it.
    free = list(cells(3))
    test = [(w,J) for w,J in cells(2) if J==(4,5) and sorted(w)==list(range(4))]
    idx = {x:i for i,x in enumerate(free+test)}
    assert (len(free),len(test)) == (1056,24)

    def bit(x):
        return 0 if x not in idx else 1 << idx[x]

    def rotation(x):
        w,J = x
        return bit(x)^bit((rotate(w,3),J))

    piv = {}
    def equation(v):
        while v:
            j = (v&-v).bit_length()-1
            if j not in piv:
                piv[j] = v
                break
            v ^= piv[j]

    for x in cells(2):
        v = rotation(x)
        for y,c in differential(*x):
            if c%2:
                v ^= bit(y)
        equation(v)
    for w,J in cells(2,2):
        for k in range(4):
            v = 0
            for i in CORE:
                v ^= bit((rotate((i,i^1)+w,k),J))
            equation(v)
    m = len(free)
    assert (len(piv),sum(i>=m for i in piv)) == (828,17)
    projected = [0]
    for i in range(m,m+len(test)):
        if i in piv:
            continue
        v = 1 << i
        for j,b in sorted(piv.items(), reverse=True):
            if j>=m and (b&v).bit_count()%2:
                v ^= 1 << j
        projected += [s^v for s in projected]

    _,g = generator()
    target = 0
    for x,c in g.items():
        if c%2:
            target ^= rotation(x)
    hist = Counter(v.bit_count() for v in projected if (v&target).bit_count()%2)
    assert len(projected)==128 and hist=={8:32,16:32}
    print("detectors over F2, by support",sorted(hist.items()))


if __name__=="__main__":
    main()
