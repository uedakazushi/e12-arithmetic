"""Parity checks for prop:ams-mixed-closure. No geometry is inferred."""
from itertools import product


def koszul(source, target, degrees):
    assert len(set(source)) == len(source)
    assert sorted(source) == sorted(target)
    return sum(
        degrees[x] * degrees[y]
        for i, x in enumerate(source)
        for y in source[i + 1:]
        if target.index(y) < target.index(x)
    ) % 2


def check():
    n = 0
    for d, v in product(range(2), repeat=2):
        # D1 = F Q, D2 = P G, separate closing lines p and q.
        # The even evaluation planes and F are spectators.
        deg = dict(p=d, q=d, P=d, Q=d, G=v)
        separate = koszul("QpPGq", "pQPqG", deg)
        glued = koszul("QPG", "PQG", deg)
        pq = koszul("QpPGq", "QPGpq", deg)
        qp = koszul("QpPGq", "QPGqp", deg)
        assert separate == (d+d*v) % 2 and glued == d
        assert (separate+glued) % 2 == qp == (pq+d) % 2

    for a, b, c, l, r, m, d, o, g in product(range(2), repeat=9):
        h = (c+m+d) % 2
        deg = dict(a=a, b=b, c=c, l=l, r=r, m=m, p=d, q=d, o=o, h=h)
        p1 = koszul("alpbro", "lproab", deg) + o
        p2 = koszul("cmq", "mqc", deg) + d
        p3 = koszul("alcmbro", "lmroacb", deg) + o
        j = koszul("lprohmq", "hlmropq", deg)
        assert j == (h*(l+d+r+o)+d*(r+o+m)+m*(r+o)) % 2
        # g = 1 if the parent output is an ordinary end.
        lhs = j+d+p3+g*o+a*c
        rhs = p1+g*o+p2+d+h*(a+l)
        assert (lhs-rhs) % 2 == 0
        assert ((lhs-d)-rhs) % 2 == d
        n += 1
    print(f"ordinary cap exchanges: 4, insertions: {n}, all OK")


if __name__ == "__main__":
    check()
