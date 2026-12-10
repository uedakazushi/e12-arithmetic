"""Exact sparse polynomial lattices over Z_(p), used by the finite saturation certificates.

All arithmetic is rational or finite-field arithmetic. Polynomial dictionaries
use exponent tuples. Pivot exchanges preserve the local lattice; one_division
adjoins lifts of the kernel modulo p. Algebra closure is performed in a fully
downward-closed nonnegative degree window. No global stopping claim is inferred."""
from fractions import Fraction as Q

class LatticeArithmetic:

    def __init__(self, variables, prime=7, limit=15):
        self.P = prime
        self.LIMIT = limit
        self.ZERO = (0,) * variables

    def constant(self, a):
        return {self.ZERO: Q(a)} if a else {}

    def variable(self, i):
        m = list(self.ZERO)
        m[i] = 1
        return {tuple(m): Q(1)}

    def add(self, p, q, scalar=Q(1)):
        result = p.copy()
        for m, a in q.items():
            value = result.get(m, 0) + scalar * a
            if value:
                result[m] = value
            elif m in result:
                del result[m]
        return result

    def scale(self, p, scalar):
        return {m: scalar * a for m, a in p.items() if scalar * a}

    def multiply(self, p, q):
        result = {}
        for m, a in p.items():
            for n, b in q.items():
                exponent = tuple((x + y for x, y in zip(m, n)))
                result[exponent] = result.get(exponent, 0) + a * b
        return {m: a for m, a in result.items() if a}

    def power(self, p, n):
        result = self.constant(1)
        for _ in range(n):
            result = self.multiply(result, p)
        return result

    def valuation(self, a):
        assert a
        n, d, result = (a.numerator, a.denominator, 0)
        while n % self.P == 0:
            n //= self.P
            result += 1
        while d % self.P == 0:
            d //= self.P
            result -= 1
        return result

    def residue(self, a):
        assert a.denominator % self.P
        return a.numerator % self.P * pow(a.denominator % self.P, -1, self.P) % self.P

    def insert(self, basis, polynomial):
        """Preserve the Z_(7)-span, using column operations and pivot swaps."""
        p = polynomial.copy()
        while p:
            m = min(p)
            if m not in basis:
                basis[m] = p
                return
            old = basis[m]
            if self.valuation(p[m]) < self.valuation(old[m]):
                basis[m], p = (p, old)
                old = basis[m]
            quotient = p[m] / old[m]
            assert quotient.denominator % self.P
            p = self.add(p, old, -quotient)

    def member(self, basis, polynomial):
        p = polynomial.copy()
        while p:
            m = min(p)
            if m not in basis or self.valuation(p[m]) < self.valuation(basis[m][m]):
                return False
            p = self.add(p, basis[m], -p[m] / basis[m][m])
        return True

    def basis_of(self, polynomials):
        basis = {}
        for p in polynomials:
            self.insert(basis, p)
        return basis

    def one_division(self, polynomials):
        """A basis of M plus lifts of ker(M/7M -> S/7S), divided by seven."""
        echelon, relations = ({}, [])
        for j, p in enumerate(polynomials):
            vector = {m: self.residue(a) for m, a in p.items() if self.residue(a)}
            relation = {j: 1}
            while vector:
                pivot = min(vector)
                if pivot not in echelon:
                    factor = pow(vector[pivot], -1, self.P)
                    vector = {m: a * factor % self.P for m, a in vector.items()}
                    relation = {i: a * factor % self.P for i, a in relation.items()}
                    echelon[pivot] = (vector, relation)
                    break
                old, old_relation = echelon[pivot]
                factor = vector[pivot]
                for data, previous in ((vector, old), (relation, old_relation)):
                    for m, a in previous.items():
                        value = (data.get(m, 0) - factor * a) % self.P
                        if value:
                            data[m] = value
                        elif m in data:
                            del data[m]
            if not vector:
                relations.append(relation)
        result = list(polynomials)
        for relation in relations:
            p = {}
            for j, a in relation.items():
                p = self.add(p, polynomials[j], Q(a))
            assert p
            assert all((self.valuation(a) >= 1 for a in p.values()))
            result.append(self.scale(p, Q(1, self.P)))
        return result

    def algebra_closure(self, candidates):
        """Exact algebra closure in every degree <= LIMIT, in increasing order."""
        components, generators = ({0: [self.constant(1)]}, [])
        for degree in range(1, self.LIMIT + 1):
            basis = {}
            for generator_degree, generator in generators:
                for old in components[degree - generator_degree]:
                    self.insert(basis, self.multiply(generator, old))
            for p in candidates.get(degree, []):
                if not self.member(basis, p):
                    generators.append((degree, p))
                    self.insert(basis, p)
            components[degree] = list(basis.values())
        return components
