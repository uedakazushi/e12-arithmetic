"""Finite word checks for the signed central comparison, with no CAS.

These are checks of parity and algebraic cancellations, not Floer counts.
"""
from collections import Counter
from itertools import permutations, product, combinations

I = "wxyz"
A = "A"
W = list(permutations(I))


def mixed():
    """Collect inner operations in every mixed 5-input relation."""
    pairs, out = Counter(), Counter()
    zero_by_degree = Counter()
    for w in W:
        for r in range(5):
            v = w[:r]+(A,)+w[r:]
            for length in range(1,6):
                for j in range(6-length):
                    inner = v[j:j+length]
                    k = inner.count(A)
                    # Only the distinguished mixed input has odd suspended parity.
                    sign = (-1)**int(A in v[:j])
                    n = length-k
                    deg2 = n+2*(2-length)
                    if length == 1:
                        zero_by_degree["closed"] += 1
                    elif k and n == 1:
                        # A*y_i = x_i*A. mu^2 differs by the parity of
                        # the first input. Both orders replace the same pair.
                        label = ''.join(sorted(inner))
                        pairs[(j, v[:j]+(label,)+v[j+2:])] += sign*(-1)**int(inner[0] != A)
                    elif k:
                        assert (n < 4 and deg2 != n) or (n == 4 and deg2 < 0)
                        zero_by_degree["mixed"] += 1
                    elif length == 2:
                        label = ''.join(sorted(inner))
                        pairs[(j, v[:j]+(label,)+v[j+2:])] += sign*(-1)**int(inner[0] > inner[1])
                    elif length == 3:
                        assert deg2 != n
                        zero_by_degree["pure"] += 1
                    else:
                        assert length == 4 and deg2 == 0
                        out[(j,w)] += sign
    assert not any(pairs.values())
    assert len(out) == 48
    assert all(out[0,w] == 1 and out[1,w] == -1 for w in W)
    assert 2*len(pairs)+len(out)+sum(zero_by_degree.values()) == 120*15
    return len(pairs), len(out), zero_by_degree


def duplicate(i, eta, target):
    """Return the coefficient forcing eta=-1 for a given nonzero order."""
    pairs = Counter()
    val = 0
    words = set(permutations(tuple(I)+(i,)))
    assert len(words) == 60
    for w in words:
        inv = sum(x>y for k,x in enumerate(w) for y in w[k+1:])
        sign = (-eta)**inv
        for j in range(4):
            x,y = w[j:j+2]
            if x == y:
                continue
            sub = w[:j]+(''.join(sorted((x,y))),)+w[j+2:]
            pairs[(j, sub)] += sign * eta**int(x>y)
        # mu^2(unit,x)=x and mu^2(x,unit)=-x.
        if w[:4] == target:
            val += sign
        if w[1:] == target:
            val -= sign
    assert not any(pairs.values())
    return val


def non_symmetric_ratios():
    """The equality for each repeated letter alone does not imply symmetry."""
    edges = tuple(combinations(I,2))
    result = []
    for signs in product((-1,1), repeat=len(edges)):
        eta = dict(zip(edges,signs))
        if all(sum(eta[e]==1 for e in edges if i in e)%2 == 0 for i in I):
            result.append(signs)
    assert len(result) == 8
    assert [s for s in result if len(set(s)) == 1] == [(-1,)*6]
    return len(result)


if __name__ == "__main__":
    print("mixed:",mixed())
    for i,w in product(I,W):
        assert duplicate(i,-1,w) == 0
        assert abs(duplicate(i,1,w)) == 2
    print("duplicate: 4 letters * 24 orders * 2 ratios")
    print("ratio patterns surviving the vertex tests alone:",non_symmetric_ratios())
    # Nonzero choices of the same four weight bases over F3 are exactly
    # the reductions of integer signs. A change affects r and g equally.
    for rx,ry,gamma in product((-1,1),repeat=3):
        for scales in product((-1,1), repeat=4):
            m = scales[0]*scales[1]*scales[2]*scales[3]
            assert (rx*m)*(gamma*m) == rx*gamma
            assert ((rx-ry)*m % 3 == 0) == (rx==ry)
            assert (rx-ry)*m % 2 == 0
    print("mod 3 obstruction: 128 sign choices")
