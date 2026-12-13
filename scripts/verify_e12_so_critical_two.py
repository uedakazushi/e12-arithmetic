"""Verify the A1=0 formula for g252 by independent integral computations.
Requires sympy. Run python3 verify_e12_so_critical_two.py.
"""
from itertools import product
from collections import Counter
from random import Random

from sympy import Poly, ZZ, symbols


def check():
    x = symbols("x")
    random = Random(20261213)

    def poly(f):
        return Poly(f, x, domain=ZZ)

    def sample(degree):
        return poly(sum(random.randrange(1, 10) * x**j for j in range(degree + 1)))

    tally = Counter()
    for trial in range(6):
        for bits in product(range(2), repeat=4):
            # The reductions of A3 run through all 16 cubics, including
            # the zero polynomial, repeated roots and all degree drops.
            a2, a4 = sample(2) + poly(12 * x**2), sample(4)
            a3 = 2 * sample(3) + poly(sum(t * x**i for i, t in enumerate(bits)))
            a6 = sample(6) + poly(x**7)
            c4 = 16 * (a2**2 - 3 * a4)
            c6 = -64 * a2**3 + 288 * a2 * a4 - 216 * (a3**2 + 4 * a6)
            assert c4.degree() == 4 and c6.degree() == 7
            resultant = c4.resultant(c6)
            assert resultant
            delta = (c4**3 - c6**2).exquo_ground(1728)
            assert delta.degree() == 14
            numerator = (2**36) * (3**18) * delta.discriminant()
            quotient, residue = divmod(numerator, resultant**3)
            assert residue == 0
            H = a3.diff()**2 * (a2 * a4 + a6)
            H += (a2.diff() * a4 + a6.diff())**2 + a4.diff()**2 * a4
            assert H.degree() == 12
            assert quotient % 2 == a3.resultant(H)**2 % 2
            tally[int(quotient % 2)] += 1
    print("A1=0 resultant tests by value of F mod 2:", dict(tally))


if __name__ == "__main__":
    check()
