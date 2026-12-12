#!/usr/bin/env python3
"""Exhaust all admissible dimensions for the mixed saturation formula."""
from math import factorial
from fractions import Fraction


def check(s):
    r = 6-s
    total = 0
    for t in range(2*r+1):
        for d in range(t+1):
            delta = t-d
            if delta >= r:
                continue
            for e in range(d % 2, 3, 2):
                if d == 0 and e != 2:
                    continue
                w = r-t+(d-e)//2
                if w < 0:
                    continue
                h = s-1+w+e
                beta = max(0, h-2*s)
                assert h == 5-t+(d+e)//2
                assert t+h == 10-(s-1+delta+w)
                assert beta <= delta+w <= r-1
                for b in range(delta+1):
                    for q in range(w+1):
                        a = b+q
                        next_s = s+a
                        next_t = t-b
                        next_h = 5-next_t+(d+e)//2
                        assert next_h == h+b
                        assert 2*s+a+b <= 2*next_s
                        assert (2*s+a+b >= next_h) == (a >= beta)
                        assert next_t >= d
                        if a == delta+w:
                            assert next_t == d
                        total += 1
    return total


if __name__ == "__main__":
    # Packing uses only pi>3 for the bound needed in the text.
    assert Fraction(6**6, factorial(7)) > 9
    print([check(s) for s in range(1, 6)])
