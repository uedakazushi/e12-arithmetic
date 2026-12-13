"""Eight evaluations and the ternary correction in characteristic two.

Words denote inputs. The q-dual tensor convention in verify_e12_higgs_four_model
is obtained by replacing each letter i with i^1.
"""
from collections import Counter
from itertools import combinations, product
from verify_e12_higgs_four_model import generator
from verify_e12_higgs_shuffle import STAGE, differential

E, F = 10, 11
CORE = (*range(6), E, F)
PAIRS = ((2, 3), (2, 3), (0, 1), (0, 1))
WORDS = ('2013', '2130', '2103', '3012', '3120', '3102', '0213', '0312')
TRIPLES = {
    '145': 'e203 e302 e023 e032',
    '045': 'e213 e312 e123 e132',
    '345': 'e012 e102',
    '245': 'e013 e103',
    '015': '4e23 4e32',
    '135': '4e02',
    '125': '4e03',
    '035': '4e12',
    '025': '4e13',
    '013': '45e2 54e2',
    '012': '45e3 54e3',
    '014': '5e23 5e32',
    '134': '5e02',
    '124': '5e03',
    '034': '5e12',
    '024': '5e13',
}


def letters(word):
    return tuple(E if i=='e' else int(i) for i in word)


LAM = tuple(letters(w) for w in WORDS)
ETA = tuple((letters(w), letters(J)) for J,words in TRIPLES.items()
            for w in words.split())


def rotate(w, k=1):
    return w[k:] + w[:k]


def dual(w):
    return tuple(i^1 for i in w)


def parity(items):
    return {x for x,v in Counter(items).items() if v%2}


def delta(a,b):
    for i,j in combinations(range(6),2):
        for k in range(3):
            u,v,z = rotate((i,j,F),k)
            if (a,b)==(u^1,v^1):
                yield z,(i,j)


def adjacencies(terms):
    for k in range(4):
        qterms,dterms = [],[]
        for w,J in terms:
            a,b,c,d = rotate(w,k)
            if a==b^1:
                qterms.append(((c,d),J))
            for z,I in delta(a,b):
                if set(I)<=set(J):
                    dterms.append(((z,c,d),tuple(i for i in J if i not in I)))
        assert not parity(qterms)
        assert not parity(dterms)


def boundary(terms):
    for w,J in terms:
        for l,x in enumerate(w):
            for i in J:
                if x==E or x==(i^1):
                    y = i if x==E else F
                    yield w[:l]+(y,)+w[l+1:], tuple(j for j in J if i!=j)


def check_detection():
    assert len(LAM)==8 and len(ETA)==28
    left = [(w,(4,5)) for w in LAM]
    adjacencies(left)
    adjacencies(ETA)
    assert not parity(boundary(left))
    B = parity([(rotate(w,k),J) for w,J in left for k in (0,1)])
    assert parity(boundary(ETA)) == B
    c,g = generator()
    assert sum(g.get((dual(w),J),0) for w,J in B)%2 == 1
    assert sum(c.get((dual(w),J),0) for w,J in ETA)%2 == 1
    print("dual supports",len(LAM),len(ETA),len(B),"value 1")


def cells(r):
    for w in product(CORE,repeat=3):
        if sum(STAGE[i] for i in w)==4-r:
            for J in combinations(range(6),r):
                yield w,J


def bits(v):
    while v:
        i = v.bit_length()-1
        yield i
        v ^= 1 << i


def kernel():
    src = list(cells(1))
    idx = {x:i for i,x in enumerate(cells(2))}
    piv = {}
    for j,x in enumerate(src):
        v = 0
        for y,c in differential(*x):
            if y in idx and c%2:
                v ^= 1 << idx[y]
        a = 1 << j
        while v:
            l = v.bit_length()-1
            if l not in piv:
                piv[l] = v,a
                break
            b,c = piv[l]
            v ^= b
            a ^= c
        if not v:
            yield [src[i] for i in bits(a)]
    assert (len(src),len(idx),len(piv)) == (1512,1665,1235)


def project(vec):
    return {(*dual(w),J[0]) for w,J in vec if J[0] in (4,5) and max(w)<6}


def poly(x,y):
    v = 0
    for a,b,c,d in LAM:
        for i in (4,5):
            for j in range(6):
                if (a,b,j,i) in x and (c,d,j^1,i^1) in y:
                    v ^= 1
    return v


def endpoints(h):
    vals = Counter()
    for a,b,c,d in LAM:
        for i in (4,5):
            vals[d,i] ^= ((a,b,c,i) in h)^((b,c,a,i) in h)
            vals[a,i] ^= ((b,c,d,i) in h)^((c,d,b,i) in h)
    return any(vals.values())


def check_choice():
    basis = list(kernel())
    proj = [h for x in basis if (h:=project(x))]
    assert (len(basis),len(proj)) == (277,232)
    assert not any(endpoints(h) for h in proj)
    assert not any(poly(h,h) for h in proj)
    assert all(poly(h,g)==poly(g,h) for h,g in combinations(proj,2))
    print("binary rank, kernel, tested, polarizations",
          1235,len(basis),len(proj),len(proj)*(len(proj)-1)//2)


if __name__=="__main__":
    check_detection()
    check_choice()
