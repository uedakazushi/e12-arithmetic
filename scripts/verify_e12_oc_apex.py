"""Finite checks for the signed rho=0 face. Python standard library only."""
from itertools import product
from collections import Counter


def rotate(word, first, degree):
    i = word.index(first)
    sign = (-1)**(sum(degree[j] for j in word[:i]) * sum(degree[j] for j in word[i:]))
    return word[i:] + word[:i], sign


def check_sectors(max_inputs=7):
    tests = 0
    for n in range(1, max_inputs + 1):
        # Angles in quarter-units, counter-clockwise. gamma is the first gap.
        period = 4 * n
        gamma = 4
        word = tuple(range(n))
        for degree in product(range(2), repeat=n):
            last_first, last_sign = rotate(word, n-1, degree)
            for gap in range(n):
                phi = 4 * gap + 2
                heading = (-gap) % n
                lower, positive = rotate(word, heading, degree)
                other, negative = rotate(last_first, heading, degree)
                negative *= -last_sign
                assert lower == other and positive == -negative
                # phi fixes one gap. These samples exhaust the cyclic orders
                # of x relative to phi, 0, and gamma in the open sectors.
                for x in range(1, period, 2):
                    ph = positive * (x < phi)
                    ph += negative * ((x-gamma) % period < (phi-gamma) % period)
                    dg = int(phi < gamma)
                    if dg:
                        assert lower == word and positive == 1
                    apex = positive * (x < gamma)
                    assert apex == ph + dg, (degree, gap, x)
                    tests += 1
    return tests


def check_convolution(max_power=8):
    # Count the H_k and N legs feeding the two equations with a leading
    # ordinary word, collecting coefficients of H_k N y_i^vee.
    for m in range(max_power + 1):
        terms = Counter()
        for k in range(m + 1):
            i = m - k
            if k > 0:
                terms[k - 1, i] += 1
            if k < m:
                assert i > 0
                terms[k, i - 1] -= 1  # d y_i^wedge = -N y_{i-1}^vee
        assert all(i == 0 for i in terms.values())


def determinant(left, right):
    return left[0] * right[1] - left[1] * right[0]


def check_orientations():
    # Tangent first, inward normal last. epsilon is the common convention.
    for epsilon, s in product([-1, 1], repeat=2):
        orientation = epsilon**2 * s
        assert determinant((orientation, 0), (0, 1)) == s
        inner = (0, -orientation)
        assert determinant(inner, (1, 0)) == s
        assert -inner[1] == s  # theta-psi decreasing in psi
        assert inner[1] == -s  # theta increasing on the w-circle


if __name__ == '__main__':
    tests = check_sectors()
    check_convolution()
    check_orientations()
    print('ok', tests, 'signed vertex cases, convolution through u^8, both normal signs')
