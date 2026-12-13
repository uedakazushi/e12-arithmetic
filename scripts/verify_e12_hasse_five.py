#!/usr/bin/env python3
"""Ten-input Hasse functional in characteristic five."""
import verify_e12_hasse_eighteen as bar
import verify_e12_hasse_kappa as tate


def verify():
    assert bar.P == tate.P == 5
    minima, yes, failures = bar.classify(bar.WORDS9)
    assert (len(minima), len(yes), len(failures)) == (43, 180, 48)
    for mask in sorted(failures):
        st = tate.powers(bar.word(mask), 5)
        h = bar.homology(st[-1].M)
        assert not h.get(5) and not h.get(6)
    for pattern in bar.WORDS9:
        st = tate.powers(pattern, 5)
        for x in tate.cycles(st):
            a, b = tate.raw(st, x)
            row = tate.make_L(a, b, st[0])
            for (s, word, output) in row:
                assert len(word) == 10 and output in (0, *tate.steps)
                assert tate.degree(output) + 8 == sum(map(tate.degree, word))
                v = s
                for m in (0, *word):
                    v = tate.move(v, m)
                    assert 0 <= v[0] < len(pattern)
                    assert int(pattern[v[0]]) & (1 << v[1])
                assert v == tate.move(s, output)
                assert all(m in tate.steps for m in word)
            assert not tate.transpose(row)
            z = sum(tate.symbol(r)*c for r, c in row.items()) % 5
            if z:
                print(pattern, len(row), z)
                break
        else:
            raise ValueError(pattern)
    print("p=5:", len(minima), len(yes), len(failures))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    bar.P = tate.P = 5
    verify()
