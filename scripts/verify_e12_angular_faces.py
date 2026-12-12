"""Check the proposed corrected triangle and word operations in the OC calculation.
Each orientation has the inward pointing normal at the end.
The checks cover real parameters and formal words, without counting maps.
"""
from fractions import Fraction
from itertools import permutations, product

def determinant(matrix):
    if not matrix:
        return 1
    return sum((-1)**j * v * determinant([r[:j]+r[j+1:] for r in matrix[1:]])
               for j,v in enumerate(matrix[0]))

t, theta, phi = (1,0,0), (0,1,0), (0,0,1)
sectors = {
    "S_vee": [t,phi,(0,1,0)],
    "U_vee": [t,theta,(0,0,-1)],
    "H2wedge_B": [t,(0,1,1),phi],
    "OCwedge_J": [phi,theta,(-1,0,0)],
}
signs = {name:determinant(rows) for name, rows in sectors.items()}
assert signs == dict(S_vee=-1,U_vee=-1,H2wedge_B=1,OCwedge_J=1)
print(signs)

# theta,phi are between a fixed cut 0 and 1. Move base to delta.
def sector(cut,theta,phi):
    return int((theta-cut)%4 < (phi-cut)%4)
for delta,th,ph in permutations((1,2,3)):
    assert sector(0,th,ph)-sector(delta,th,ph)==(th<delta)-(ph<delta)
print("All six interior cyclic orders checked.")

# delta H1, H2 as in (29),(30), but use the full d=b+uB Hom differential.
# normalize delta H3 so the seam S is cancelled, delta H4 so U is cancelled.
# unknown coefficients of u H2 B (in H3), u O J, u D(O).
solutions = [(b,a,c) for b,a,c in product((1,-1),repeat=3)
             if (1+b,a+1,c+1) == (0,0,0)]
assert solutions == [(-1,-1,-1)]
print('Boundary-square test',solutions)

# Terms are tuples of letters, with a letter (i,r) denoting delta applied
# at cyclic position i to r inputs, including r=0 for the curvature.
from collections import Counter


def check_words(degrees):
    n = len(degrees)
    letters = tuple(range(n))
    terms = Counter()

    def degree(letter):
        if isinstance(letter, int):
            return degrees[letter]
        i, r = letter
        return 1 + sum(degrees[j % n] for j in range(i, i+r))

    def parity(xs):
        return sum(map(degree, xs)) % 2

    def rotate(xs, k):
        return xs[k:]+xs[:k], (-1)**(parity(xs[k:])*parity(xs[:k]))

    # +b_delta, including words with the initial letter under delta.
    for i in range(n):
        cyclic, sign = rotate(letters, i)
        for r in range(n+1):
            if 0 in cyclic[:r]:
                terms[((i,r),)+cyclic[r:]] += sign
            else:
                j = i or n
                terms[letters[:j]+((i,r),)+letters[j+r:]] += (-1)**parity(letters[:j])

    # -E N: rotate first, then let delta act on a suffix. Move the
    # suffix across both the auxiliary unit and the other letters.
    for k in range(n):
        cyclic, sign = rotate(letters, k)
        for r in range(n+1):
            prefix, suffix = cyclic[:n-r], cyclic[n-r:]
            child = ((k-r) % n,r)
            koszul = (-1)**(parity(suffix)*(1+parity(prefix)))
            unit = (-1)**(degree(child)+1)
            terms[(child,)+prefix] -= sign*koszul*unit

    # h J: cut before position g, with the marked child between the
    # cut and the leading letter in clockwise order.
    count = 0
    for g in range(1,n+1):
        cyclic, sign = rotate(letters, g)
        for i in range(g,n+1):
            for r in range(n-i+1):
                first = i-g
                result = cyclic[:first]+((i % n,r),)+cyclic[first+r:]
                coeff = sign*(-1)**parity(cyclic[:first])
                last_to_front, shift = rotate(result, len(result)-1)
                terms[result] += coeff
                terms[last_to_front] -= coeff*shift
                count += 1
    assert not any(terms.values()), (degrees, terms)
    assert count == n*(n+1)*(n+2)//6
    return count


total = sum(check_words(d) for n in range(1,9) for d in product((0,1), repeat=n))
print("hJ - EN = -b_delta: 510 parity patterns, J terms:", total)
# For two letters, the incorrect sector admits a child at a0 as it
# approaches 2*pi from the left. The correct sector admits only a1.
for phi0 in [1, 2, 3]:
    assert sector(0, 3.99, phi0) == 0
    assert sector(0, 0.01, phi0) == 1
print("Excluded the marked one-input child at the distinguished letter.")

# Signed degree check for the shifted-cut proof. Coordinates are in
# 1/12 turns. The cut eta is 1/24 turn, so no vertex lies on a wall.
# An integer crossing k corresponds to an oriented passage through eta+k.
def passages(start, end):
    if start > end:
        return -passages(end, start)
    return sum(start < level < end for level in range(-8, 9))


def shifted_angles(th, ps):
    x, y = Fraction(2*th-1, 24), Fraction(ps, 12)
    return x, x-y, int(0 < x%1 < y)


vertices = [shifted_angles(th, ps) for th in range(-24,25) for ps in range(13)]
for x0, diff0, value0 in vertices:
    for x1, diff1, value1 in vertices:
        jumps = passages(x0, x1)-passages(diff0, diff1)
        assert value0-value1+jumps == 0
for th in range(-24,25):
    assert shifted_angles(th, 0)[-1] == 0
    assert shifted_angles(th, 12)[-1] == 1
for ps in range(1,12):
    assert shifted_angles(0, ps)[-1] == 0
    for node in range(1,12):
        if node != ps:
            assert shifted_angles(node, ps)[-1] == int(node < ps)
print(f"Shifted cut: {len(vertices)**2} oriented segments, including full windings")
