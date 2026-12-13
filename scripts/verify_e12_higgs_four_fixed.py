"""Detect failure of a comparison with the specified unary and binary maps."""
from itertools import product, combinations
from verify_e12_higgs_four_model import generator, rank2
from verify_e12_higgs_shuffle import weight, differential, STAGE
from verify_e12_higgs_cyclic_four import rotations
def check_change(g):
    directions = (0, 1, 2, 3, 4)
    restriction = {**{i: i for i in directions}, 5: 4}

    def reduced_weight(w):
        v = weight(w)
        return v[:2]+v[3:]

    def labels(r,n=4):
        for w in product(range(12), repeat=n):
            if sum(STAGE[x] for x in w) != 2+n-r:
                continue
            for J in combinations(directions, r):
                if reduced_weight(w) == reduced_weight(J):
                    yield w,J

    target = {x: i for i, x in enumerate(list(labels(3))+list(labels(2)))}
    def vec(terms):
        m = 0
        for (w, J), c in terms:
            if c % 2 and all(i in restriction for i in J):
                u = tuple(sorted(restriction[i] for i in J))
                if (w, u) in target:
                    m ^= 1 << target[w, u]
        return m

    cols = [vec(differential(*x)) for x in labels(1)]
    n1=len(cols)
    def step(x):
        # Evaluations rotate left, so the tensor coefficients rotate right.
        orbit = rotations(x, 4)
        return vec((k, 1) for k in (orbit[0], orbit[-1]))
    cols.extend(step(x)^vec(differential(*x)) for x in labels(2))
    e=0
    for x,c in g.items():
        if c%2:
            e^=step(x)
    print('restricted',len(target),n1,len(cols),rank2(cols),rank2(cols+[e]))
    cols.extend(vec((((i,i^1)+w,J),1) for i in range(12)) for w,J in labels(2,2))
    print('plusq',len(cols),rank2(cols),rank2(cols+[e]))
    return len(target),n1,len(cols),rank2(cols),rank2(cols+[e])
if __name__ == '__main__':
    _, g = generator()
    assert check_change(g) == (3884, 824, 3496, 2453, 2454)
