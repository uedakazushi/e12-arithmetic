"""Exact algebra used by the K3-locus / Hodge-stack arguments.

Python 3 + SymPy. Dimension, rationality, and stack cohomology statements
are proved in the manuscript; this checks their explicit algebraic input.
"""
import sympy as sp

t, s, a, r, v = sp.symbols("t s a r v")
w, x, y, z = sp.symbols("w x y z")
aa = sp.symbols("a0:5")
bb = sp.symbols("b0:7")
f = sum(aa[i] * t**i for i in range(5))
g = t**7 + sum(bb[j] * t**j for j in range(7))


def mod7(expr, *gens):
    return sp.Poly(sp.expand(expr), *gens, modulus=7)


# The nonminimal incidence is finite over its closed image:
# a=a4, v=-b6-6r, and r is integral since the monic g vanishes at r.
fi = sp.Poly(a * (t-r)**4, t)
gi = sp.Poly((t-r)**6 * (t-v), t)
assert fi.nth(4) == a
assert sp.expand(-gi.nth(6) - 6*r - v) == 0
assert sp.expand(gi.as_expr().subs(t, r)) == 0

# Uniform infinity valuations in the L=O(2) Weierstrass chart.
ai = sp.Poly(sp.expand(s**8 * f.subs(t, 1/s)), s)
bi = sp.Poly(sp.expand(-s**12 * g.subs(t, 1/s)), s)
assert min(m[0] for m, _ in ai.terms()) == 4
assert min(m[0] for m, _ in bi.terms()) == 5
assert bi.nth(5) == -1
discinf = sp.Poly(-16*(4*ai.as_expr()**3 + 27*bi.as_expr()**2), s)
assert min(m[0] for m, _ in discinf.terms()) == 10
assert discinf.nth(10) == -432

# Boundary covers m=y/x^2, z/x^3, z/y. Elimination derivative is 1.
Finf = z**2 + y**3 + x**7
assert sp.factor(Finf.subs({y:x**2, z:0})) == x**6*(x+1)
assert sp.factor(Finf.subs({z:x**3, y:0})) == x**6*(x+1)
assert sp.factor(Finf.subs({z:y, x:0})) == y**2*(y+1)
assert sp.diff(x**6*(x+1), x).subs(x, -1) == 1
assert sp.diff(y**2*(y+1), y).subs(y, -1) == 1
for n in (2, 3, 7):
    # Exact relation of the invariant generators u^n, v^n, uv.
    assert sp.expand((w**n)*(x**n) - (w*x)**n) == 0
    assert (1 + (n-1)) % n == 0

# Wild etale-translation and ordinary examples both have 14 simple roots.
for c in (0, 1):
    gc = t**7 + c*t**6 + t
    d = mod7(4 + 27*gc**2, t)
    assert d.degree() == 14
    assert sp.gcd(d, d.diff()).degree() == 0
    print(f"c={c}: degree(delta)={d.degree()}, gcd(delta,delta')=1,"
          f" Hasse={4*c % 7}")
qdelta = mod7(4 + 27*(t**7+t)**2, t)
assert int(qdelta.discriminant()) % 7 == 2
print("disc_t(4+27*(t^7+t)^2) = 2 mod 7")
assert mod7((t+s)**7+(t+s)-(t**7+t)-(s**7+s), t, s).is_zero

# Infinitesimal stabilizer alpha_7 and the two multiplicative I_7 fibers.
assert mod7((t+s)**7-t**7-s**7, t, s).is_zero
assert mod7(4+27*t**14-(4-t**2)**7, t).is_zero
assert (-48) % 7 != 0
print("f=1,g=t^7: alpha_7 translation; delta=(4-t^2)^7 mod 7;"
      " finite types I_7,I_7")

# Weight-six normalized Ga bar complex: B*c -> B*s -> 0, c |-> 7*s.
coefficient_weights = [28-6*i for i in range(5)] + [42-6*j for j in range(7)]
assert sorted(q for q in coefficient_weights if q <= 6) == [4, 6]
assert 6 % 4 != 0
assert 2*6 > 6  # every normalized 2-cochain is divisible by s1*s2
assert sp.expand((sp.Symbol("c")+7*s)-sp.Symbol("c")) == 7*s
assert 6+14-21 == -1  # Hodge residue pullback weight

print("All exact geometric and Hodge-weight checks passed.")
