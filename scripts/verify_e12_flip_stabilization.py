"""Sign checks independent of the simplifications in the paper.

The determinant convention is kernel before quotient. The checks concern
graded permutations, not analytic orientation or regularity theorems.
"""
from itertools import product


def parity(src, tgt):
    assert set(src) == set(tgt) and len(set(src)) == len(src)
    ranks = list(map(tgt.index, src))
    return sum(x > y for i, x in enumerate(ranks) for y in ranks[i+1:]) % 2


def blocks(src, tgt, odd):
    return parity([x for x in src if odd[x]], [x for x in tgt if odd[x]])


def check_aux():
    checked = 0
    for f, j in product(range(2), repeat=2):
        for a,b,c in product(range(5), repeat=3):
            left, right, child = [[(i, j) for j in range(n)]
                                  for i,n in enumerate((a,b,c))]
            root = (['out'] if not f else []) + ['r'] + left
            root += (['node'] if j else []) + right
            sub = ([] if j else ['node']) + ['s'] + child
            glued = (['out'] if not f else []) + ['r'] + left + child + right
            # Two differences: first coordinate at a node is controlled
            # by the parent for j=1 and the child for j=0.
            # Second component controlled by the child's trivial line.
            aux_sign = (parity(root+sub, glued+['node','s']) + (1-j) + 1) % 2
            p = a + j + b
            assert aux_sign == (b*c+j*(b+1)) % 2
            move_aux = (p+f)*(c+j)
            corr = f*p+j*c+f*(a+b+c)
            assert (aux_sign+move_aux+corr) % 2 == a*(c+j)%2
            checked += 1
    return checked


def check_morse():
    checked = 0
    for row in product((0,1), repeat=10):
        f, o, a, l, b, r, c, m, j, d = row
        # Left, right and child input blocks are compressed by parity.
        # T_i represents the Morse stable plane of the i-th block.
        # On output -U contributes the same parity as S.
        degree = dict(A=a, B=b, C=c, J=j, L=l, R=r, M=m,
                      S=d, U=d, O=o, K=(c+j+m+d)%2)
        sr = blocks("ALJSBRO","LSROAJB",degree)+o
        sc = blocks("CMU","MUC",degree)+d
        sg = blocks("ALCMBRO","LMROACB",degree)+o
        # The last pair SU is evaluated as a single matching plane.
        join = blocks("LSROKMU","KLMROSU",degree)
        bare = a*(c+j)
        insertion = (a+l)*(c+j+m+d)
        assert sr%2 == (a*(l+d+r+o)+j*(d+r+o)+b*(r+o)+o)%2
        assert sc%2 == (c*(m+d)+d)%2
        assert sg%2 == (a*(l+m+r+o)+c*(m+r+o)+b*(r+o)+o)%2
        assert join%2 == ((c+j+m+d)*(l+d+r+o)+d*(r+o+m)+m*(r+o))%2
        assert (join+bare+sg-sr-sc-insertion)%2 == 0, row
        # The output exchange matters for every odd-index internal edge.
        omitted = (join+bare+sg-o-(sr-o)-(sc-d)-insertion)%2
        assert omitted == d
        checked += 1
    for d in (0,1,2):
        assert ((2-d)*d+(2-d))%2 == 0
    return checked


if __name__ == "__main__":
    print("auxiliary interpolation:",check_aux())
    print("Morse constraints:",check_morse())
