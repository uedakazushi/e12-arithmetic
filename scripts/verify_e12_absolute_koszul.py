"""Koszul word filtration and a strict ternary obstruction over Z."""
from itertools import product


def words():
    # Hyperbolic pair a,b, plus one symbol c for the complement.
    letters = "bca"
    for n in range(1, 9):
        avoid = cubes = 0
        for w in product(letters, repeat=n):
            w = ''.join(w)
            hits = [i for i in range(n-1) if w[i:i+2] == "ab"]
            assert all(i+1 not in hits for i in hits)
            for i in range(n-1):
                if w[i:i+2] in ("ba", "cc"):
                    y = w[:i]+"ab"+w[i+2:]
                    assert tuple(map(letters.index, y)) > tuple(map(letters.index, w))
            if not hits:
                avoid += 1
                continue
            def apply(mask, contracting):
                for j, i in enumerate(hits):
                    if contracting and j != 0:
                        continue
                    if bool(mask & (1 << j)) != contracting:
                        continue
                    pos = i-(mask & ((1 << j)-1)).bit_count()
                    yield (-1)**(pos+1), mask ^ (1 << j)
            cubes += 1
            for mask in range(1 << len(hits)):
                ans = {}
                for h in (False, True):
                    for a, i in apply(mask, h):
                        for b, j in apply(i, not h):
                            ans[j] = ans.get(j,0)+a*b
                assert {k:v for k,v in ans.items() if v} == {mask:1}
        print("N", n, "normal types", avoid, "contractible cubes", cubes)


def example():
    # Coefficients are Z + Z*xi with xi^2=0 and xi odd.
    names = "1PaAbBhzkw"
    deg = dict(zip(names, (0,0,2,-2,0,0,3,4,-1,0)))
    wt = dict(zip(names, (0,2,0,2,1,1,0,0,2,2)))
    rules = {"aA":"P", "bB":"P", "aa":"z", "bb":"w", "hb":"B",
             "ka":"A", "hw":"P", "kz":"P"}
    def mul(x, y):
        c, u, a = x
        d, v, b = y
        if not c*d or u+v > 1:
            return (0,0,"1")
        s = c*d*(-1)**(v*deg[a])
        if a == "1" or b == "1":
            return (s,u+v,a if b=="1" else b)
        if a+b not in rules:
            a,b = b,a
            s *= (-1)**(deg[a]*deg[b])
        if a+b not in rules:
            return (0,0,"1")
        t = rules[a+b]
        r = int(a+b in ("hb","ka","hw","kz"))
        assert deg[a]+deg[b] == deg[t]+3*r
        assert wt[a]+wt[b] == wt[t]
        if u+v+r > 1:
            return (0,0,"1")
        return (s,u+v+r,t)
    def d(x):
        c,r,a = x
        if not c or a not in "hk":
            return (0,0,"1")
        return (c*(-1)**r,r,("z" if a=="h" else "w"))
    def vec(t):
        n,k,z = t
        return tuple(n if j==z and i==k else 0 for i in range(2) for j in names)
    gen = [(1,0,a) for a in names]
    for x,y in product(gen,repeat=2):
        s = (-1)**deg[x[-1]]
        assert vec(d(mul(x,y))) == tuple(a+s*b for a,b in zip(vec(mul(d(x),y)),vec(mul(x,d(y)))))
        for z in gen:
            assert mul(mul(x,y),z)==mul(x,mul(y,z)), (x,y,z)
    assert mul((-1,0,"h"),(1,0,"b")) == (-1,1,"B")
    print("100 Leibniz pairs, 1000 associative triples, obstruction -xi B")


if __name__ == "__main__":
    words()
    example()
