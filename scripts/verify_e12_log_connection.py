#!/usr/bin/env python3
"""Exact toric, nilpotent-orbit and horizontal matrix checks for E12.

Use the primitive dual edges to compute the boundary lattice. The tests
take the chain comparison as input. They do not identify a TC Frobenius.
"""
from math import gcd
from sympy import Matrix, diag, eye, zeros
from verify_e12_triangulation import A, P, cross, dot, dual_vertices, edge_data, triangles


def check_rays():
    rays, edges = [A], []
    for end, n, _ in edge_data:
        last = A
        for j in range(1, n+1):
            q = tuple(x + j*((y-x)//n) for x, y in zip(A, end))
            if j < n:
                rays.append(q)
            edges.append((last, q))
            assert set((last, q)) <= set(P)
            assert any({last, q} <= set(face) for face in triangles)
            assert gcd(*cross(last, q)) == 1
            s, t = (w for w in dual_vertices if dot(w, last) == dot(w, q) == -1)
            assert gcd(*(a-b for a, b in zip(s, t))) == 1
            last = q
        assert last == end
    rays.extend(end for end, _, _ in edge_data)
    assert len(rays) == 13 and set(rays) == set(P)
    links = zeros(10, 13)
    for i, x in enumerate(rays[:10]):
        links[i, i] = -2
        for j, y in enumerate(rays):
            if (x, y) in edges or (y, x) in edges:
                links[i, j] = 1
    assert links*Matrix(rays) == zeros(10, 3)
    gram = links[:, :10]
    assert gram.det() == -1 and gram.T == gram
    quotient = gram.inv()*links
    assert quotient[:, :10] == eye(10) and Matrix(rays[10:]) == eye(3)
    assert Matrix(rays).T*quotient.T == zeros(3, 10)
    print("10 adjacent pairs: saturated cones, primitive dual edges; det M=-1")
    return gram, quotient


def check_matrices(gram, quotient):
    # Ordered basis f, M, e, with (e,f)=1.
    pairing = diag(0, gram, 0)
    pairing[0, 11] = pairing[11, 0] = 1

    def nilpotent(a):
        n = zeros(12)
        n[1:11, 0] = a
        n[11, 1:11] = -a.T*gram
        return n

    def shift(a):
        n = nilpotent(a)
        g = eye(12) + n + n*n/2
        assert all(v.is_Integer for v in g)
        assert g.T*pairing*g == pairing
        return g

    rays = quotient.columnspace() + [quotient[:, i] for i in range(10, 13)]
    assert len(rays) == 13
    d = Matrix(range(-4, 6))
    for a in rays:
        n = nilpotent(a)
        assert n.T*pairing == -pairing*n and n**3 == zeros(12)
        assert all(v % 2 == 0 for v in n*n)
        for b in rays:
            assert n*nilpotent(b) == nilpotent(b)*n
            assert shift(a)*shift(b) == shift(a+b)
        for p in (2, 3, 5, 7, 11, 13):
            assert all(v % p == 0 for v in n**p)
            f = shift(d)*diag(p*p, p*eye(10), 1)
            assert n*f == p*f*n
            assert f.T*pairing*f == p*p*pairing
            assert f*diag(p*p, p*eye(10), 1).inv() == shift(d)
    print("13 directions, 169 translation products, 78 p-curvature/Frobenius tests")


if __name__ == "__main__":
    check_matrices(*check_rays())
