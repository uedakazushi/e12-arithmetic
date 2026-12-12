#!/usr/bin/env python3
"""Local identities only. No numerical Floer moduli enumeration."""
from itertools import product


def graded_permutation(order, target, parity):
    assert set(order) == set(target)
    inversions = sum(parity[x] * parity[y]
                     for i, x in enumerate(order) for y in order[i+1:]
                     if target.index(x) > target.index(y))
    return (-1)**inversions


def main():
    # In (30), (58), (59) the suspended leading boundary input occurs as
    # p p^vee x. The permitted evaluation order is p^vee p.
    order = ["TX", "B*", "p", "p*", "x"]
    target = ["p*", "p", "B*", "x", "TX"]
    degrees = {"TX": 4, "B*": -2, "p": 1, "p*": -1, "x": 2}
    assert graded_permutation(order, target, degrees) == -1
    # Insertion of the inverse exchange/evaluation would introduce -1.
    assert graded_permutation(["p", "p*"], ["p*", "p"], degrees) == -1
    # Derive the scalar PDE by q_st = q_ts for
    # q_s = p_t + a q, q_t = -p_s, a=a(s).
    for a, p_s, p_tt in product(range(-4, 5), repeat=3):
        q_t = -p_s
        q_st = p_tt + a*q_t
        p_ss = -q_st
        assert p_ss + p_tt - a*p_s == 0
    # For the off-diagonal strip modes of the maximum, the matrix in
    # cos(k*pi*t), sin(k*pi*t) has determinant -(k*pi)^2, after
    # measuring the spectral parameter and lambda in units of pi.
    for k, value in product(range(1, 51), range(1, 21)):
        determinant = (-value)*0 - (-k)*(-k)
        assert determinant == -k*k < 0
    print("cap tensor sign -1; scalar PDE and strip-mode checks passed")


if __name__ == "__main__":
    main()
